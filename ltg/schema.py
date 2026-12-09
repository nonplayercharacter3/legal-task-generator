"""Data shapes that pass between stages.

Everything is plain JSON on disk, so any stage can be rerun or inspected by hand.
Validation returns a list of human-readable errors; an empty list means valid.
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from typing import Any

from .taxonomy import OVERUSED_NAMES

_SAFE_FILENAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,120}$")


def _pick(cls, d: dict[str, Any]):
    """Build a dataclass from a dict, ignoring extra keys a model may add."""
    names = cls.__dataclass_fields__.keys()
    return cls(**{k: v for k, v in d.items() if k in names})


@dataclass
class MatterSpec:
    matter_id: str
    practice_area: str
    agreement_type: str
    work_type: str
    jurisdiction: str
    deliverable: str
    n_documents: int
    n_issues: int
    issue_types: list[str]
    seed: int
    industry: str = ""
    name_stems: list[str] = field(default_factory=list)  # client's name starts with [0], counterparty's with [1]
    supporting_kinds: list[str] = field(default_factory=list)
    distractor_kind: str = ""
    min_distractors: int = 1
    n_cross_document: int = 0  # issues that need two documents read together (spec.cross_document_share)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MatterSpec":
        return _pick(cls, d)


@dataclass
class Party:
    id: str
    name: str
    role: str


@dataclass
class Fact:
    """A fact that must read the same in every document that states it."""

    id: str
    key: str  # human label, e.g. "Closing Date"
    value: str
    doc: str  # DocumentPlan.id where it is stated
    section: str


@dataclass
class DocumentPlan:
    id: str
    filename: str
    kind: str  # e.g. "main agreement", "amendment", "email"
    distractor: bool = False
    precedent: str | None = None  # id of the precedent it adapts, if any


@dataclass
class Issue:
    """A planted problem. The rubric is written from these, never from the documents."""

    id: str
    type: str  # key into taxonomy.ISSUE_LIBRARY
    label: str
    description: str
    doc: str
    section: str
    detect_terms: list[str]
    expected_finding: str
    contradicts: str | list[str] | None = None  # fact id(s) this issue deliberately states differently in its document
    # A two-document issue: `doc`/`section` hold one half and these the other. Neither document alone shows the problem.
    doc2: str | None = None
    section2: str | None = None
    detect_terms2: list[str] = field(default_factory=list)  # verbatim in doc2, as detect_terms are in doc

    def docs(self) -> list[str]:
        return [self.doc, self.doc2] if self.doc2 else [self.doc]

    def contradicted(self) -> list[str]:
        """The contradicted fact ids as a list: one issue can move several facts (governing law and forum)."""
        c = self.contradicts
        return [] if not c else [c] if isinstance(c, str) else [str(x) for x in c]


@dataclass
class Ledger:
    matter_id: str
    summary: str
    parties: list[Party]
    facts: list[Fact]
    documents: list[DocumentPlan]
    issues: list[Issue]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Ledger":
        return cls(
            matter_id=d["matter_id"],
            summary=d.get("summary", ""),
            parties=[_pick(Party, p) for p in d.get("parties", [])],
            facts=[_pick(Fact, f) for f in d.get("facts", [])],
            documents=[_pick(DocumentPlan, x) for x in d.get("documents", [])],
            issues=[_pick(Issue, i) for i in d.get("issues", [])],
        )

    def doc_by_id(self, doc_id: str) -> DocumentPlan | None:
        return next((d for d in self.documents if d.id == doc_id), None)

    def ids(self) -> set[str]:
        return {x.id for x in [*self.parties, *self.facts, *self.documents, *self.issues]}


CRITERION_KINDS = ("issue", "fact", "format", "negative")
MAX_FACT_WORDS = 20


@dataclass
class Criterion:
    id: str
    text: str
    kind: str  # one of CRITERION_KINDS
    source: str | None = None  # ledger id for "issue" and "fact"; None otherwise
    hints: list[str] = field(default_factory=list)  # grading hints for the judge


@dataclass
class Rubric:
    criteria: list[Criterion]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Rubric":
        return cls(criteria=[_pick(Criterion, c) for c in d.get("criteria", [])])


@dataclass
class Answers:
    gold: str
    flawed: str
    flawed_omits: list[str]  # issue ids the flawed answer deliberately misses

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------- validation


def _dupes(ids: list[str]) -> list[str]:
    seen, out = set(), []
    for i in ids:
        if i in seen:
            out.append(i)
        seen.add(i)
    return out


def validate_ledger(ledger: Ledger, spec: MatterSpec) -> list[str]:
    errs: list[str] = []
    all_ids = [x.id for x in [*ledger.parties, *ledger.facts, *ledger.documents, *ledger.issues]]
    for d in _dupes(all_ids):
        errs.append(f"duplicate id {d}")

    doc_ids = {d.id for d in ledger.documents}
    filenames = [d.filename for d in ledger.documents]
    for f in _dupes(filenames):
        errs.append(f"duplicate filename {f}")
    for f in filenames:
        if not _SAFE_FILENAME.match(f):
            errs.append(f"unsafe filename {f!r} (use letters, digits, '.', '_' and '-')")
    if len(ledger.documents) != spec.n_documents:
        errs.append(f"expected {spec.n_documents} documents, got {len(ledger.documents)}")
    if len(ledger.issues) != spec.n_issues:
        errs.append(f"expected {spec.n_issues} issues, got {len(ledger.issues)}")
    if spec.n_documents >= 3 and sum(d.distractor for d in ledger.documents) < spec.min_distractors:
        errs.append("no distractor document" if spec.min_distractors == 1 else f"fewer than {spec.min_distractors} distractor documents")
    if len(ledger.parties) < 2:
        errs.append("fewer than two parties")
    if not ledger.facts:
        errs.append("no facts")

    for f in ledger.facts:
        if f.doc not in doc_ids:
            errs.append(f"fact {f.id} points to unknown document {f.doc}")
        if not str(f.value).strip():
            errs.append(f"fact {f.id} has an empty value")
        elif len(str(f.value).split()) > MAX_FACT_WORDS:  # a clause, not a value: extraction and matching break
            errs.append(f"fact {f.id} is {len(str(f.value).split())} words; make it one short value (at most {MAX_FACT_WORDS} words) and split compound facts")

    issue_docs = set()
    for i in ledger.issues:
        doc = ledger.doc_by_id(i.doc)
        if doc is None:
            errs.append(f"issue {i.id} points to unknown document {i.doc}")
        elif doc.distractor:
            errs.append(f"issue {i.id} is planted in distractor document {i.doc}")
        if i.type not in spec.issue_types:
            errs.append(f"issue {i.id} has type {i.type!r}, not one requested by the spec")
        if not i.detect_terms:
            errs.append(f"issue {i.id} has no detect_terms")
        if not i.expected_finding.strip():
            errs.append(f"issue {i.id} has no expected_finding")
        for fid in i.contradicted():
            fact = next((f for f in ledger.facts if f.id == fid), None)
            if fact is None:
                errs.append(f"issue {i.id} contradicts unknown fact {fid}")
            elif fact.doc == i.doc:
                errs.append(f"issue {i.id} contradicts {fact.id} inside {fact.doc}, the document that states it; "
                            "a contradiction needs the fact stated in a different document, otherwise leave it out")
        issue_docs.add(i.doc)
        if i.doc2:
            doc2 = ledger.doc_by_id(i.doc2)
            if doc2 is None:
                errs.append(f"issue {i.id} points to unknown second document {i.doc2}")
            elif doc2.distractor:
                errs.append(f"issue {i.id} is planted in distractor document {i.doc2}")
            if i.doc2 == i.doc:
                errs.append(f"issue {i.id} names {i.doc} as both its documents; a two-document issue needs two different ones")
            if not i.section2 or not i.detect_terms2:
                errs.append(f"issue {i.id} needs section2 and detect_terms2 for its second document")
    if sum(1 for i in ledger.issues if i.doc2) < spec.n_cross_document:
        errs.append(f"expected {spec.n_cross_document} issues that need two documents (doc2, section2, detect_terms2), got "
                    f"{sum(1 for i in ledger.issues if i.doc2)}")
    if spec.n_issues >= 2 and len(issue_docs) < 2:
        errs.append("all issues sit in one document; spread them across documents")
    for party, stem in zip(ledger.parties, spec.name_stems):
        if not party.name.lower().startswith(stem.lower()):
            errs.append(f"party {party.id} is named {party.name!r}; the spec requires a name starting with {stem!r}")
    for party in ledger.parties:
        used = [w for w in OVERUSED_NAMES if re.search(rf"\b{w}\b", party.name, re.I)]
        if used:
            errs.append(f"party {party.id} uses the overused name {used[0]!r}; invent a different one")
    return errs


def _words(s: str) -> str:
    return " " + " ".join(re.findall(r"[a-z0-9]+", s.lower())) + " "


_STOP = frozenset(
    "the a an and or of to in that this which with for as by on at from its it is are be been was were not no any all "
    "into under over than then there their them they such so if because when where who whose while also would should "
    "could may might must shall will can does do did has have had having being very only both either neither each per "
    "via about above after before between during through within without against along among around out up down off "
    "recommend recommends explain explains note notes state states conclude concludes advise advises flag flags "
    "response say says risk risks result therefore".split()
)
_CUE = re.compile(r"\b(recommend|explain|note|state|conclud|advis|should|risk|expos|could|would|lets?\b|allow|consequence|harm|must|lock|face|lose)", re.I)
_SPLIT = re.compile(r";|\.\s+(?=[A-Z])|,?\s+(?:and|or)\s+(?=(?:recommend|explain|note|state|conclud|advis|flag)\w*\b)")


def _content(s: str) -> list[str]:
    """Content words, crudely stemmed, so "locks" and "locked" meet "lock"."""
    words = [w for w in re.findall(r"[a-z0-9][a-z0-9./-]*[a-z0-9]|[a-z0-9]", s.lower()) if len(w) >= 3 and w not in _STOP]
    return [re.sub(r"(ies|es|s|ed|ing)$", "", w) if len(w) > 4 else w for w in words]


# The words of what an issue criterion may always ask for (the finding, where it is, why it matters to the client, that a
# fix is recommended). Round 13 lost s13-m0002 and s13-m0003 because "locates the issue in ... Section 3, explains why
# this matters to the client" counted these as harm or remedy words the expected finding does not name.
_ALLOWED = frozenset(_content(
    "locate locates located locating location issue issues explain explains explained explaining why matter matters "
    "mattered important importance client clients recommend recommends recommended recommendation fix fixes fixed "
    "remedy remedies remedied response responses memo memos memorandum section sections identify identifies identified "
    "note notes noted address addresses addressed risk risks"))


def bundled_elements(text: str, vocabulary: set[str]) -> list[str]:
    """Clauses of an issue criterion that demand a harm, remedy or provision the ledger's expected finding does not name.

    An issue criterion may ask for the finding, where it is, that it matters and that a fix is recommended. Round 12
    (s12-m0001) lost a sound task because its criteria also demanded one particular harm ("access to audit/process or
    yield data") and one particular remedy, and the judge enforced them. The first clause (the finding itself) is not
    checked; every later clause that explains or recommends is, and is flagged when most of its content words are
    missing from `vocabulary` (the expected finding plus the ledger's names, document kinds and the issue's section)
    and from `_ALLOWED`, the words of the elements every issue criterion may ask for.
    """
    # ponytail: word overlap, no synonyms; a clause that rewords the finding needs the ledger's own words
    out = []
    for seg in [x.strip() for x in _SPLIT.split(text)[1:] if x and x.strip()]:
        if not _CUE.search(seg):
            continue
        words = _content(seg)
        novel = [w for w in words if w not in vocabulary and w not in _ALLOWED]
        if len(words) >= 4 and 2 * len(novel) > len(words):
            out.append(seg)
    return out


def bundling_errors(rubric: Rubric, ledger: Ledger) -> list[str]:
    """One error per bundled clause (see `bundled_elements`), worded for the rubric writer to act on."""
    shared = " ".join([*(p.name for p in ledger.parties), *(f"{d.kind} {d.filename.rsplit('.', 1)[0]}" for d in ledger.documents)])
    issues = {i.id: set(_content(f"{i.expected_finding} {i.label} {i.section} {shared}")) for i in ledger.issues}
    return [f"criterion {c.id} requires a harm, remedy or provision that issue {c.source}'s expected_finding does not name: "
            f"{clause!r}; ask that the response explains why it matters and recommends a fix"
            for c in rubric.criteria if c.kind == "issue" and c.source in issues
            for clause in bundled_elements(c.text, issues[c.source])]


def split_issue_errors(rubric: Rubric, ledger: Ledger) -> list[str]:
    """One error per ledger issue graded by more than one issue criterion (T44: s29-m0001 had 20 criteria)."""
    n = Counter(c.source for c in rubric.criteria if c.kind == "issue")
    return [f"issue {i.id} has {n[i.id]} issue criteria ({', '.join(c.id for c in rubric.criteria if c.kind == 'issue' and c.source == i.id)}); "
            f"merge them into ONE criterion that asks for the finding, where it is, why it matters and a recommended fix"
            for i in ledger.issues if n[i.id] > 1]


def distractor_negatives(rubric: Rubric, ledger: Ledger) -> list[tuple[str, str]]:
    """(criterion id, document id) for each negative criterion that names a distractor document.

    Such a criterion punishes thoroughness: real documents always hold points a careful reviewer may raise, and the
    ledger cannot say they are wrong (the 2026-10-18 pilot lost two tasks this way)."""
    out = []
    for c in rubric.criteria:
        if c.kind != "negative":
            continue
        for d in ledger.documents:
            names = {_words(d.filename.rsplit(".", 1)[0]), _words(d.kind.split("(")[0])}
            if d.distractor and any(n.strip() and n in _words(c.text) for n in names):
                out.append((c.id, d.id))
    return out


def drop_distractor_negatives(rubric: Rubric, ledger: Ledger) -> tuple[Rubric, list[str]]:
    """The rubric without negative criteria that name a distractor, and the dropped ids (s97-m0001, s102-m0001:
    with 3 to 4 negatives per rubric, one such criterion rejected an otherwise sound matter)."""
    bad = {cid for cid, _ in distractor_negatives(rubric, ledger)}
    return Rubric([c for c in rubric.criteria if c.id not in bad]), sorted(bad)


def validate_rubric(rubric: Rubric, ledger: Ledger, bundling: bool = True) -> list[str]:
    """Every criterion must trace back to the ledger, and every issue must be graded.

    `bundling=False` leaves out `bundling_errors`, which the pipeline handles separately (repair, warn or off)."""
    errs: list[str] = []
    for d in _dupes([c.id for c in rubric.criteria]):
        errs.append(f"duplicate criterion id {d}")
    issue_ids = {i.id for i in ledger.issues}
    fact_ids = {f.id for f in ledger.facts}
    for c in rubric.criteria:
        if not c.text.strip():
            errs.append(f"criterion {c.id} has no text")
        if c.kind not in CRITERION_KINDS:
            errs.append(f"criterion {c.id} has unknown kind {c.kind!r}")
        elif c.kind == "issue" and c.source not in issue_ids:
            errs.append(f"criterion {c.id} cites {c.source!r}, which is not a ledger issue")
        elif c.kind == "fact" and c.source not in fact_ids:
            errs.append(f"criterion {c.id} cites {c.source!r}, which is not a ledger fact")
    for cid, did in distractor_negatives(rubric, ledger):
        errs.append(f"negative criterion {cid} is about distractor {did}; grade only wrong conclusions")
    graded = {c.source for c in rubric.criteria if c.kind == "issue"}
    for missing in sorted(issue_ids - graded):
        errs.append(f"issue {missing} has no criterion")
    return errs + (bundling_errors(rubric, ledger) if bundling else [])


def validate_answers(answers: Answers, ledger: Ledger) -> list[str]:
    errs: list[str] = []
    issue_ids = {i.id for i in ledger.issues}
    if not answers.gold.strip():
        errs.append("empty gold answer")
    if not answers.flawed.strip():
        errs.append("empty flawed answer")
    if not answers.flawed_omits:
        errs.append("flawed answer omits no issue")
    for i in answers.flawed_omits:
        if i not in issue_ids:
            errs.append(f"flawed_omits names unknown issue {i}")
    return errs


def validate_instruction(text: str, ledger: Ledger, name_files: bool = True, max_words: int = 0) -> list[str]:
    errs: list[str] = []
    if max_words and len(text.split()) > max_words:
        errs.append(f"{len(text.split())} words; the limit is {max_words}")
    if not name_files:
        low = text.lower()
        for d in ledger.documents:
            stem = d.filename.rsplit(".", 1)[0].lower()
            if d.filename.lower() in low or (("_" in stem or "-" in stem) and stem in low):
                errs.append(f"names the file {d.filename}; say \"the folder\" instead")
    return errs
