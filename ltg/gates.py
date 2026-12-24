"""Stage 3: gates that try to break a candidate task. Each returns a GateResult.

Cheap deterministic gates run before model-based ones, and the solver check (the most
expensive) runs last, so a broken task is discarded as early as possible.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from . import prompts
from .decontam import BloomIndex
from .models import ModelClient, call_json, cuts_after, render_input
from .schema import Answers, Ledger, MatterSpec, Rubric, bundling_errors, split_issue_errors, validate_answers, validate_instruction, validate_ledger, validate_rubric
from .solver import Solution, solve
from .stages import Documents, judge, judge_with_reasons


@dataclass
class GateResult:
    name: str
    passed: bool
    details: dict[str, Any] = field(default_factory=dict)


def _norm(s) -> str:
    s = ("" if s is None else str(s)).lower().strip()
    s = re.sub(r"\s+", " ", s)
    return s.strip(" .;,\"'")


_PLAIN = str.maketrans({"\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'", "*": None, "_": None})


def _plain(s) -> str:
    """Normalised text with Markdown emphasis and curly quotes removed: '"**Territory**" means' -> '"territory" means'."""
    return _norm(str(s or "").translate(_PLAIN))


def _stem(w: str) -> str:
    """Crude singular/third-person stem, so "does" matches "do" and "applies" matches "apply"."""
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("es"):
        w = w[:-2]
    elif len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        w = w[:-1]
    return w[:-1] if len(w) > 3 and w.endswith("e") else w


def _stems(s: str) -> str:
    return " ".join(_stem(w) for w in re.findall(r"\w+", s))


def has_term(term: str, text: str) -> bool:
    """`term` is in `text` verbatim (as `_plain` sees it), or its words, up to plural and verb endings, appear in
    order with at most 30 words inserted between two of them: the drafter writes "received the September Notice on
    September 3, 2026" for the term "received on September 3, 2026" (s65-m0002, s502-m0002), or "Sections 11.1 and
    11.2 do not apply to" for "does not apply to" (s92-m0003), or "means, for all purposes of the Agreement as it
    applies to this Order Form, the date of" for "means the date of" (s146-m0001, 13 words), or "delivered the Monthly
    Performance Report ... by email on 3 July 2026" for "delivered on 3 July 2026" (s177-m0001, 21 words). The verifier
    still judges whether the issue is there."""
    t, x = _plain(term), _plain(text)
    if t in x:
        return True
    words = _stems(t).split()
    gap = r" (?:\w+ ){0,30}?"
    return bool(words) and re.search(r"\b" + gap.join(map(re.escape, words)) + r"\b", _stems(x)) is not None


# A name stem that is an ordinary word ("First National Bank") would match almost any text, so such a party is
# matched by its full name instead.
COMMON_STEMS = frozenset(
    "a an the first second third new old american national united general global international world north south east "
    "west northern southern eastern western central pacific atlantic great royal standard capital city state mutual "
    "federal premier universal union metro summit pioneer".split()
)


def parties_absent(text: str, ledger: Ledger, docs: Documents) -> list[dict]:
    """Ledger parties `text` names that no document mentions. A party is named, or mentioned, by its full name or its
    name stem (the first word, as the spec's name_stems rule makes it); since the stem is part of the full name, a
    party is absent exactly when no document holds its stem. A stem in COMMON_STEMS does not count: such a party is
    named and mentioned by its full name only, case and punctuation ignored."""
    folder, named = _words("\n".join(docs.values())), _words(text)
    out = []
    for p in ledger.parties:
        stem = _words(p.name.split(" ")[0])
        if stem.strip() in COMMON_STEMS:
            stem = _words(p.name)
        if stem.strip() and stem in named and stem not in folder:
            out.append({"party": p.id, "name": p.name})
    return out


# ---------------------------------------------------------------- deterministic


def ledger_schema(ledger: Ledger, spec: MatterSpec) -> GateResult:
    errs = validate_ledger(ledger, spec)
    return GateResult("ledger_schema", not errs, {"errors": errs})


def _words(s: str) -> str:
    """Lowercase words separated by single spaces, so "change_of_control.md" matches "change of control"."""
    return " " + " ".join(re.findall(r"[a-z0-9]+", s.lower())) + " "


def _bare(s) -> str:
    """`_words` of the plain text without articles, so "of the voting equity" matches "of voting equity"."""
    return re.sub(r" (?:the|a|an)(?= )", "", _words(_plain(s)))


def _paragraph(text: str, value: str) -> str:
    """Every paragraph of `text` that states `value` (as `_words` sees both), or `value` itself if none does.

    All of them, not the first: "thirty-six (36) months" is the initial term in 13.1 and the renewal term in 13.2, and
    showing the matcher 13.1 alone rejected a sound task (s169-m0001).
    """
    want = _words(_plain(value))
    hits = [p.strip() for p in text.split("\n\n") if want.strip() and want in _words(_plain(p))]
    shown = "\n\n".join(hits)
    # ponytail: over 3,000 characters (a run-on schedule, a value stated all over) the bare value goes instead
    return shown if hits and len(shown) <= 3000 else value


def _names(ledger: Ledger) -> dict[str, str]:
    return {d.filename: f"{d.filename} {d.kind}" for d in ledger.documents}


def _leak_hits(ledger: Ledger, visible: dict[str, str]) -> list[dict]:
    hits = []
    for where, text in visible.items():
        name = _words(where.rsplit(".", 1)[0]) if where != "instruction" else None
        for i in ledger.issues:
            for phrase in [i.label, *[t for t in [*i.detect_terms, *i.detect_terms2] if len(t.split()) > 1]]:
                if phrase != i.label and _words(phrase) == name:
                    continue  # a detect term that is this document's own name ("Dethwick Employment Agreement") hints nothing
                if _words(phrase).strip() and _words(phrase) in _words(text):
                    hits.append({"issue": i.id, "phrase": phrase, "in": where})
    return hits


def leaky_names(ledger: Ledger) -> GateResult:
    """The part of `leak_check` that needs only the ledger: a file name or document kind that names an issue. The
    orchestrator runs it before drafting, since no draft can cure it (s115-m0001 and s137-m0002 were drafted and
    checked in full, about 1.1M Opus input tokens each, before `leak_check` rejected them for their file names)."""
    hits = _leak_hits(ledger, _names(ledger))
    return GateResult("leak_check", not hits, {"hits": hits, "html_comments": [], "empty": False, "before_drafting": True})


def leak_check(instruction: str, ledger: Ledger, docs: Documents, name_files: bool = True, max_words: int = 0) -> GateResult:
    """Nothing the solver sees outside the document text may name an issue or quote its multi-word detect terms.

    That covers the instruction, and the filenames and document kinds, which the ledger writer chose while
    knowing the issues. Documents must not carry HTML comments: drafter notes the solver would read.
    """
    hits = _leak_hits(ledger, {"instruction": instruction, **_names(ledger)})
    comments = sorted(n for n, c in docs.items() if "<!--" in c)
    form = validate_instruction(instruction, ledger, name_files, max_words)  # file names, length (v2 settings only)
    passed = bool(instruction.strip()) and not hits and not comments and not form
    details = {"hits": hits, "html_comments": comments, "empty": not instruction.strip()}
    if form:
        details["instruction_form"] = form
    return GateResult("leak_check", passed, details)


def rubric_trace(rubric: Rubric, ledger: Ledger, answers: Answers, bundling: str = "warn", repair: dict | None = None) -> GateResult:
    """Deterministic trace of rubric and answers to the ledger.

    `bundling` is `gates.check_bundling`: bundled clauses still present reject under "repair" (the writer already had
    its one chance, recorded in `repair` by `stages.write_rubric`), are only listed under `bundled` with "warn", and
    are not checked with "off".
    """
    errs = validate_rubric(rubric, ledger, bundling=False) + validate_answers(answers, ledger)
    bundled = bundling_errors(rubric, ledger) if bundling != "off" else []
    if bundling == "repair":
        errs += bundled
    errs += split_issue_errors(rubric, ledger)  # always: the writer had its one repair in `stages.write_rubric`
    details = {"errors": errs, "n_criteria": len(rubric.criteria), "bundled": bundled, "repair": repair or {"ran": False},
               "single_issue_facts": single_issue_facts(rubric, ledger), "ranking_facts": ranking_facts(rubric, ledger)}  # recorded only
    return GateResult("rubric_trace", not errs, details)


def ranking_facts(rubric: Rubric, ledger: Ledger) -> list[str]:
    """Fact criteria asking for a ranking of three or more items (two or more "then" or ";" in the fact's value). The
    memos cite only the pair an issue uses, so the full order of precedence failed every attempt in s23-m0002 C5,
    s26-m0001 C6 and s20-m0002 C6 (docs/research/unsolved_review_2026-11.md)."""
    facts = {f.id: f for f in ledger.facts}
    return [f"criterion {c.id} asks for the whole ranking in fact {c.source} ({facts[c.source].value!r}); ask for the "
            f"pair an issue uses" for c in rubric.criteria
            if c.kind == "fact" and c.source in facts and len(re.findall(r"\bthen\b|;", facts[c.source].value.lower())) >= 2]


def single_issue_facts(rubric: Rubric, ledger: Ledger) -> list[str]:
    """Fact criteria whose fact only one issue uses. A memo that misses that issue need not state it, so the flawed
    answer fails the criterion and rubric_tests rejects a sound task (s16-m0001 C4, s22-m0001 C7). An issue uses a
    fact when its description, expected finding or `contradicts` names the fact id, states the whole value, or states
    every number in it."""
    # ponytail: word and number matching; a coincidental number in another issue hides a warning, nothing rejects
    def uses(issue, fact) -> bool:
        text = f"{issue.description} {issue.expected_finding} {issue.contradicts or ''}"
        nums = _numbers(fact.value)
        return (re.search(rf"\b{re.escape(fact.id)}\b", text) is not None
                or _words(_plain(fact.value)) in _words(_plain(text)) or bool(nums and nums <= _numbers(text)))

    facts = {f.id: f for f in ledger.facts}
    out = []
    for c in rubric.criteria:
        if c.kind == "fact" and c.source in facts:
            users = [i.id for i in ledger.issues if uses(i, facts[c.source])]
            if len(users) == 1:
                out.append(f"criterion {c.id} asks for fact {c.source}, which only issue {users[0]} uses: a memo that "
                           f"misses {users[0]} need not state it")
    return out


def decontamination(texts: dict[str, str], index: BloomIndex | None, threshold: float) -> GateResult:
    if index is None:
        return GateResult("decontamination", True, {"skipped": "no reference_dirs configured"})
    scores = {name: round(index.containment(t), 3) for name, t in texts.items()}
    flagged = {k: v for k, v in scores.items() if v >= threshold}
    return GateResult("decontamination", not flagged, {"max": max(scores.values(), default=0.0), "flagged": flagged})


# ---------------------------------------------------------------- model-based


def _numbers(s) -> set[str]:
    return set(re.findall(r"\d+(?:\.\d+)?", str(s or "").replace(",", "")))


def _stated_change(ledger_value: str, found, descriptions: list[str]) -> bool:
    """An issue description in the document states the value found there: all of it, or every number it adds to the
    ledger value. s14-m0001's side letter reset a minimum commitment to 100,000 lbs, and its issue said "resets the
    Minimum Annual Commitment to 100,000 pounds", but the ledger writer listed only another fact in `contradicts`."""
    # ponytail: a changed number named by an issue in that document counts; a coincidental number there would pass too
    found_words, added = _words(_plain(found)), _numbers(found) - _numbers(ledger_value)
    return bool(found_words.strip()) and any(
        found_words in _words(_plain(d)) or (added and added <= _numbers(d)) for d in descriptions)


def consistency(client: ModelClient, ledger: Ledger, docs: Documents) -> GateResult:
    """Re-extract every fact from EVERY drafted file, WITHOUT telling the extractor the value.

    A fact's own document must state the ledger value. Any other document may stay silent, but must not
    state a different value unless a planted issue `contradicts` that fact there. Otherwise the drafter
    has planted a conflict the answer key does not know about.

    Values that differ only after normalisation go to a matcher, which compares the two values (it never
    sees the documents): real drafting says "the laws of the State of New York" where the ledger says
    "State of New York", and only a mismatch in meaning should reject the task.
    """
    fname = {d.id: d.filename for d in ledger.documents}
    # Each query names the instrument the fact belongs to: an NDA in the folder has its own "Effective Date", and
    # reading that as the supply agreement's Effective Date rejected a sound task (2026-10-18 pilot).
    owner = {d.id: f"{d.kind} ({d.filename})" for d in ledger.documents}
    planted = {(fid, fname.get(d)) for i in ledger.issues for d in i.docs() for fid in i.contradicted()}
    # An issue whose own description quotes a fact's value, word for word, is about that fact in its document even
    # when the ledger writer left `contradicts` empty (round 9: an escrow agreement that cut the SPA's cap carve-outs).
    # Short values ("30 days") turn up in descriptions by chance, so only values of 5 words or more count.
    planted |= {(f.id, fname.get(i.doc)) for i in ledger.issues for f in ledger.facts
                if f.doc != i.doc and len(_words(_plain(f.value)).split()) >= 5 and _words(_plain(f.value)) in _words(_plain(i.description))}
    payload = {
        "documents": [{"filename": n, "content": c} for n, c in docs.items()],
        "queries": [{"id": f"{f.id}@{n}", "key": f.key, "of": owner[f.doc], "filename": n} for f in ledger.facts for n in docs],
    }
    out = call_json(client, "fact_extractor", prompts.FACT_EXTRACTOR, render_input(payload))
    got = {r["id"]: r.get("value") for r in out.get("facts", []) if "id" in r}
    # One long call misses values (a real run: 1 of 40 came back empty though its document stated it). Ask again,
    # focused, for each fact its own document seemed not to state; still without telling the extractor the value.
    retry = [{"id": f"{f.id}@{fname[f.doc]}", "key": f.key, "of": owner[f.doc], "filename": fname[f.doc]}
             for f in ledger.facts if not _norm(got.get(f"{f.id}@{fname[f.doc]}"))]
    if retry:
        names = sorted({q["filename"] for q in retry})
        again = {"documents": [{"filename": n, "content": docs[n]} for n in names], "queries": retry}
        out = call_json(client, "fact_extractor", prompts.FACT_EXTRACTOR, render_input(again))
        got.update({r["id"]: r.get("value") for r in out.get("facts", []) if "id" in r and _norm(r.get("value"))})
    differ = []
    for f in ledger.facts:
        for n in docs:
            v = got.get(f"{f.id}@{n}")
            if _norm(v) == _norm(f.value):
                continue
            if n == fname[f.doc] and _words(_plain(f.value)).strip() and _words(_plain(f.value)) in _words(_plain(v)):
                continue  # its own document states the value word for word, with drafting around it (a fallback court)
            if n == fname[f.doc] and _words(_plain(v)).strip() and _words(_plain(v)) in _words(_plain(f.value)) \
                    and _words(_plain(f.value)) in _words(_plain(docs[n])):
                continue  # the extractor trimmed it ("exclusive jurisdiction of" dropped, round 7); the text has it all
            # The extractor can drop a qualifier the document states ("exclusively" in a forum clause, 2026-11-02 pilot).
            # ponytail: 4+ words only, so a short value ("45 days") stated for something else in the document cannot pass
            # Articles do not count: "more than 50% of voting equity" is stated by "more than 50% of the voting equity" (s107-m0001).
            if n == fname[f.doc] and len(_words(_plain(f.value)).split()) >= 4 and _bare(f.value) in _bare(docs[n]):
                continue
            if n != fname[f.doc] and (not _norm(v) or (f.id, n) in planted):
                continue  # silent elsewhere, or a deliberate contradiction
            if n != fname[f.doc] and _stated_change(f.value, v, [i.description for i in ledger.issues if fname.get(i.doc) == n]):
                continue  # an issue in this document says it changes the value (a side letter's reset, round 14)
            differ.append({"fact": f.id, "key": f.key, "filename": n, "ledger": f.value, "document": v})
    same: set[int] = set()
    worded = [k for k, d in enumerate(differ) if _norm(d["document"])]  # a missing value needs no matcher
    if worded:
        # Each value with the instrument it comes from: a term sheet cites its own section numbers (round 14, s14-m0002).
        source = {**{f.id: owner[f.doc] for f in ledger.facts}, **{d.filename: f"{d.kind} ({d.filename})" for d in ledger.documents}}
        # In its own document the matcher sees the whole paragraph the extraction came from: the extractor can keep one
        # sentence of a two-sentence value the ledger paraphrases (s98-m0003: precedence, then the Seller Note carve-out).
        own = {f.id: fname[f.doc] for f in ledger.facts}
        shown = {k: _paragraph(docs[differ[k]["filename"]], differ[k]["document"])
                 if differ[k]["filename"] == own[differ[k]["fact"]] else differ[k]["document"] for k in worded}
        pairs = [{"id": str(k), "fact": differ[k]["key"], "ledger": differ[k]["ledger"], "ledger_in": source[differ[k]["fact"]],
                  "document": shown[k], "document_in": source.get(differ[k]["filename"], differ[k]["filename"])} for k in worded]
        reasons: dict[int, list[str]] = {}

        def match(ps):
            out = call_json(client, "fact_matcher", prompts.FACT_MATCHER, render_input({"pairs": ps}))
            rs = [r for r in out.get("results", []) if str(r.get("id", "")).isdigit()]
            for r in rs:
                reasons.setdefault(int(r["id"]), []).append(str(r.get("reason", "")))
            # Outside the fact's own document, a value about a different term (the same section's effective date when
            # the fact is its notice window, s106-m0002) means that document is silent on the fact, not inconsistent.
            return {int(r["id"]) for r in rs if r.get("same") is True
                    or (r.get("other_provision") is True and differ[int(r["id"])]["filename"] != own[differ[int(r["id"])]["fact"]])}

        same = match(pairs)
        # One verdict over many pairs is noisy: in seeds 46 and 49 the matcher called a forum clause and a survival
        # clause different, then the same twice each when asked again. A mismatch rejects only if a focused second look agrees.
        if again := [p for p in pairs if int(p["id"]) not in same]:
            same |= match(again)
        for k in worded:
            if k not in same and k in reasons:
                differ[k]["matcher"] = reasons[k]  # why, in gates.json (seed 46: the grounds were not on disk)
    mismatches = [d for k, d in enumerate(differ) if k not in same]
    return GateResult(
        "consistency",
        not mismatches,
        {"mismatches": mismatches, "reworded": len(same), "checked": len(payload["queries"])},
    )


def issue_check(client: ModelClient, ledger: Ledger, docs: Documents, show_terms: bool = False) -> GateResult:
    """Each planted issue must actually be present and findable where the ledger put it.

    Two checks: the drafter was told to use every detect term verbatim, which code verifies for free
    (ignoring Markdown emphasis and curly quotes); then a verifier that (by default) is not given those terms
    judges whether the problem is really there. It sees the rest of the folder too, since an issue can
    depend on a fact stated elsewhere (a change-of-control clause matters because a letter of intent exists).
    """
    fname = {d.id: d.filename for d in ledger.documents}
    # Whether an issue hurts the client depends on which side the client is on: a narrower indemnity carve-out
    # helps a supplier that gives most of the indemnities (round 5 planted one as a supplier's problem).
    party = {"name": ledger.parties[0].name, "role": ledger.parties[0].role}
    # The checks that cost nothing run for every issue first: if one fails the matter is rejected whatever the
    # verifier says, and each verifier call re-reads the whole folder (about 100k tokens in v5).
    results = []
    for i in ledger.issues:
        missing_terms = [t for t in i.detect_terms if not has_term(t, docs.get(fname[i.doc], ""))]
        if i.doc2:
            missing_terms += [t for t in i.detect_terms2 if not has_term(t, docs.get(fname.get(i.doc2, ""), ""))]
        if missing_terms:
            results.append({"issue": i.id, "present": False, "missing_terms": missing_terms})
    # s9-m0002: issue I1 rested on a sale to a buyer no document names, so a solver could only guess it. T31 found
    # it on 1 of 95 real matters and nowhere else, so it rejects.
    absent = [{"issue": i.id, **p} for i in ledger.issues for p in parties_absent(f"{i.description} {i.expected_finding}", ledger, docs)]
    for i in ledger.issues if not results and not absent else []:
        # Every document in one fixed order, then the issue: the prompts for a matter's issues share everything up to
        # the last document, so each call after the first reads the folder from the prompt cache.
        issue = {"label": i.label, "description": i.description, "document": fname[i.doc], "section": i.section}
        if show_terms:
            issue["detect_terms"] = i.detect_terms
        if i.doc2:
            issue["second_document"] = fname[i.doc2]
            issue["section_of_second_document"] = i.section2
        user = render_input({"client": party, "documents": [{"filename": n, "content": c} for n, c in docs.items()], "issue": issue})
        out = call_json(client, "issue_verifier", prompts.ISSUE_VERIFIER, user, cuts=cuts_after(user, list(docs.values()))[-1:])
        # The reason goes to gates.json too: round 12's s12-m0002 was rejected here and its grounds were not on disk.
        r = {"issue": i.id, "present": bool(out.get("present")), "evidence": out.get("evidence", ""), "reason": out.get("reason", "")}
        if i.doc2 and r["present"]:
            # Blind second look at each half alone: a two-document issue that one document gives away is a one-document issue.
            r["alone"] = {}
            for d in i.docs():
                solo = {"client": party, "document": {"filename": fname[d], "content": docs.get(fname[d], "")},
                        "issue": {"label": i.label, "description": i.description}}
                o = call_json(client, "issue_solo_verifier", prompts.ISSUE_SOLO_VERIFIER, render_input(solo))
                r["alone"][fname[d]] = {"findable": bool(o.get("findable")), "evidence": o.get("evidence", ""), "reason": o.get("reason", "")}
            giveaways = [n for n, a in r["alone"].items() if a["findable"]]
            if giveaways:
                r["present"] = False
                r["reason"] = f"findable from {', '.join(giveaways)} alone, so it does not need two documents"
        results.append(r)
    missing = [r["issue"] for r in results if not r["present"]]
    details = {"missing": missing, "results": results, "absent_parties": absent}
    if len(results) < len(ledger.issues):
        details["not_verified"] = [i.id for i in ledger.issues if i.id not in {r["issue"] for r in results}]
    if absent:
        details["reason"] = "; ".join(f"{a['issue']} needs party {a['party']} ({a['name']}), which no document mentions" for a in absent)
    return GateResult("issue_check", not missing and not absent, details)


def rubric_tests(client: ModelClient, rubric: Rubric, answers: Answers) -> GateResult:
    """A rubric is code, so unit-test it: gold passes all, blank passes none, and the flawed answer fails
    exactly the criteria for the issue it omits (anything else it fails means a criterion is not specific)."""
    gold, gold_why = judge_with_reasons(client, answers.gold, rubric)
    blank = judge(client, "", rubric)
    flawed, flawed_why = judge_with_reasons(client, answers.flawed, rubric)

    gold_fails = [c for c, ok in gold.items() if not ok]
    graded_on_blank = [c.id for c in rubric.criteria if c.kind != "negative"]  # negatives pass on blank by design
    blank_passes = [c for c in graded_on_blank if blank[c]]
    should_fail = [c.id for c in rubric.criteria if c.kind == "issue" and c.source in answers.flawed_omits]
    flawed_wrongly_passes = [c for c in should_fail if flawed[c]]
    flawed_wrongly_fails = [c for c, ok in flawed.items() if not ok and c not in should_fail]

    passed = not gold_fails and not blank_passes and bool(should_fail) and not flawed_wrongly_passes and not flawed_wrongly_fails
    return GateResult(
        "rubric_tests",
        passed,
        {
            "gold_fails": gold_fails,
            "blank_passes": blank_passes,
            "flawed_should_fail": should_fail,
            "flawed_wrongly_passes": flawed_wrongly_passes,
            "flawed_wrongly_fails": flawed_wrongly_fails,
            # The judge's reason for every disagreement: round 13's gold failure (s13-m0001 C8) and round 15's flawed
            # wrong fails (s15-m0003 C8, C9) had none on disk.
            "judge_reasons": {"gold": {c: gold_why[c] for c in gold_fails}, "flawed": {c: flawed_why[c] for c in flawed_wrongly_passes + flawed_wrongly_fails}},
        },
    )


def solver_check(
    client: ModelClient,
    instruction: str,
    docs: Documents,
    rubric: Rubric,
    attempts: int,
    probe_without_documents: bool,
    max_steps: int = 20,
    page_chars: int = 6000,
    roles: tuple[str, ...] = ("solver",),
    progress: Callable[[str], None] = lambda stage: None,
    keep: Path | None = None,
) -> tuple[GateResult, dict[str, list[Solution]]]:
    """Run tool-using solvers that never see the ledger. Returns the gate result and each role's attempts.

    Rejects only a leak: a task solved without opening any document. Each role in `roles` (routed to its own model
    by the config) makes `attempts` attempts; its pass rate is recorded under `difficulty` as a label, never judged
    (decision of 2026-11-04): a task every attempt passes is kept, and one no model passes at all is kept with
    `unsolved: true` so a person can check it is not broken.

    With `keep`, each finished solve is saved there and reused by the next call, so a retry after a timeout in
    attempt 3 does not redo attempts 1 and 2 (2026-12-19: NRP timeouts cost s131 an hour per try).
    """
    def _solve(key: str, d: Documents, role: str) -> Solution:
        f = keep / f"{key}.trace.json" if keep else None
        if f and f.exists():
            return Solution(**json.loads(f.read_text(encoding="utf-8")))
        sol = solve(client, instruction, d, max_steps, page_chars, role)
        if f:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps({"answer": sol.answer, "steps": sol.steps}), encoding="utf-8")
        return sol

    solutions: dict[str, list[Solution]] = {}
    details: dict[str, Any] = {}

    if probe_without_documents:
        progress(f"solver_check {roles[0]} probe without documents")
        probe = _solve("probe", {}, roles[0])
        probe_grades = judge(client, probe.answer, rubric)
        details["probe_without_documents_passed"] = all(probe_grades.values())
        if details["probe_without_documents_passed"]:
            details["reason"] = "solved without opening any document: the instruction leaks the answer"
            return GateResult("solver_check", False, details), {roles[0]: [probe]}

    difficulty, runs = [], {}
    for role in roles:
        model = getattr(client, "model_for", lambda r: "")(role) or role
        runs[model], solutions[role] = [], []
        for k in range(1, attempts + 1):
            progress(f"solver_check {role} attempt {k} of {attempts}")
            sol = _solve(f"{role}_{k}", docs, role)
            grades = judge(client, sol.answer, rubric)
            solutions[role].append(sol)
            runs[model].append(
                {
                    "passed": all(grades.values()),
                    "failed_criteria": [c for c, ok in grades.items() if not ok],
                    "steps": len(sol.steps),
                    "files_opened": sol.files_opened(),
                }
            )
        passes = sum(r["passed"] for r in runs[model])
        difficulty.append({"model": model, "attempts": attempts, "passes": passes, "pass_rate": round(passes / max(attempts, 1), 3)})
    details.update({
        "pass_rate": difficulty[0]["pass_rate"],  # the default solver's, kept for older readers of gates.json
        "unsolved": not any(d["passes"] for d in difficulty),
        "difficulty": difficulty,
        "runs": runs,
    })
    return GateResult("solver_check", True, details), solutions
