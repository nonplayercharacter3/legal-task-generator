"""A deterministic, offline stand-in for a language model.

It reads the same structured payload a real model would receive (the <input> block)
and returns plausible JSON for each role, so the whole pipeline, including every
gate, can run and be tested without any API.

It can also inject faults on purpose, to prove each gate rejects what it should:
  drop_issue             drafter leaves a planted issue out       -> issue_check fails
  wrong_fact             drafter misstates a ledger fact          -> consistency fails
  conflicting_restatement drafter restates a fact differently in another document -> consistency fails
  leaky_filename         ledger names a file after the issue it holds -> leak_check fails
  untraceable_criterion  rubric cites an id not in the ledger     -> rubric_trace fails
  bundled_criterion      an issue criterion also demands one particular harm -> repaired on the writer's second call
                         (rubric_trace fails only when check_bundling = "repair" and the writer does not correct it)
  weak_gold              gold answer misses an issue              -> rubric_tests fails
  absent_party           an issue rests on a buyer no document names -> issue_check fails (never drawn by fault_rate)
  single_doc_giveaway    a two-document issue is fully planted in its first document -> issue_check fails (never drawn
                         by fault_rate; needs spec.cross_document_share)

Its "legal knowledge" is the issue library's detect_terms, so the fake solver finds
an issue by spotting those phrases, with probability `solver_skill` per issue.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
from typing import Any

from .models import CallLog, CallRecord, extract_input
from .taxonomy import ISSUE_LIBRARY

FAULTS = ("drop_issue", "wrong_fact", "conflicting_restatement", "leaky_filename", "untraceable_criterion", "weak_gold", "bundled_criterion", "absent_party", "single_doc_giveaway")

COMPANY_NAMES = [
    "Ostrava Industrial Supply Co.",
    "Lindqvist Analytics, Inc.",
    "Copperline Foods LLC",
    "Northgate Robotics Corp.",
    "Pellucid Orchard Holdings, Inc.",
    "Tallis & Reed Logistics LLC",
    "Saffron Peak Software, Inc.",
    "Ironbridge Medical Devices Corp.",
    "Larkspur Renewable Materials LLC",
    "Varnholt Freight Systems, Inc.",
]

BOILERPLATE = [
    "Each party shall perform its obligations in a professional and workmanlike manner consistent with industry practice.",
    "Headings are for convenience only and do not affect the interpretation of this document.",
    "This document may be executed in counterparts, each of which is deemed an original.",
    "The parties shall cooperate in good faith to give effect to the purposes of this document.",
    "Invoices are payable in United States dollars by wire transfer to the account designated by the payee.",
]

DISTRACTOR_TEXT = [
    "Thanks for sending the updated delivery schedule. Our team will confirm the loading dock hours by Friday.",
    "Attached are the minutes from the quarterly operations review. Attendance and action items are listed below.",
    "Reminder that the office will be closed on the holiday. Please route urgent shipping questions to the duty manager.",
    "The parking validation process has changed; visitors should check in at the front desk on arrival.",
]


def _rng(*parts: Any) -> random.Random:
    h = hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()
    return random.Random(int(h[:16], 16))


def _claim(issue: dict) -> str:
    """The wrong claim a fake negative criterion names: that the folder already handles a planted issue."""
    return f"the documents already protect the client against {issue['label'].lower()}"


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


class FakeModel:
    def __init__(
        self,
        seed: int = 0,
        solver_skill: float = 0.85,
        fault: str = "",
        fault_rate: float = 0.0,
        log: CallLog | None = None,
    ) -> None:
        if fault and fault not in FAULTS:
            raise ValueError(f"unknown fault {fault!r}; choose from {FAULTS}")
        self.seed = seed
        self.solver_skill = solver_skill
        self.fault = fault
        self.fault_rate = fault_rate
        self.log = log if log is not None else CallLog()
        self._solver_attempts: dict[str, int] = {}
        self._hints: dict[str, list[str]] = {}  # criterion text -> hints, so the fake judge can grade without them

    # ------------------------------------------------------------ plumbing

    def fault_for(self, matter_id: str) -> str:
        if self.fault:
            return self.fault
        if self.fault_rate > 0:
            r = _rng(self.seed, "fault", matter_id)
            if r.random() < self.fault_rate:
                # not bundled_criterion (the writer corrects it, so it rejects nothing), absent_party nor single_doc_giveaway: they would only reshuffle the demo
                return r.choice(FAULTS[:-3])
        return ""

    def complete(self, role: str, system: str, user: str) -> str:
        payload = extract_input(user)
        handler = getattr(self, f"_{role}", None) or (self._solver if role.startswith("solver") else None)  # extra labelling roles
        if handler is None:
            raise ValueError(f"FakeModel has no behaviour for role {role!r}")
        out = handler(payload)
        out = out if isinstance(out, str) else json.dumps(out)  # long-text roles reply in raw Markdown
        self.log.add(
            CallRecord(
                role=role,
                model="fake",
                seconds=0.0,
                input_tokens=(len(system) + len(user)) // 4,
                output_tokens=len(out) // 4,
            )
        )
        return out

    # ------------------------------------------------------------ roles

    def _ledger_writer(self, p: dict) -> dict:
        spec = p["spec"]
        r = _rng(self.seed, "ledger", spec["matter_id"])
        client, counterparty = r.sample(COMPANY_NAMES, 2)
        stems = spec.get("name_stems") or []
        if len(stems) >= 2:  # the real ledger writer must start each party's name with its stem
            client, counterparty = f"{stems[0]} {client.split(' ', 1)[1]}", f"{stems[1]} {counterparty.split(' ', 1)[1]}"
        is_ma = spec["practice_area"] == "mergers_acquisitions"
        roles = ("Buyer", "Seller") if is_ma else ("Customer", "Supplier")

        n_docs = spec["n_documents"]
        n_distractors = max(spec.get("min_distractors", 1), 1) if n_docs >= 3 else 0
        precedent_id = p["precedents"][0]["id"] if p.get("precedents") else None
        documents = [
            {
                "id": "D1",
                "filename": _slug(spec["agreement_type"]) + ".md",
                "kind": "main agreement",
                "distractor": False,
                "precedent": precedent_id,
            }
        ]
        support = spec.get("supporting_kinds") or ["amendment", "disclosure schedule", "side letter", "board consent"]
        for k in range(n_docs - 1 - n_distractors):
            kind = support[k % len(support)]
            documents.append({"id": f"D{len(documents) + 1}", "filename": f"{_slug(kind)}_{k + 1}.md", "kind": kind, "distractor": False, "precedent": None})
        for k in range(n_distractors):
            kind = (spec.get("distractor_kind") if k == 0 else "") or ["email thread", "meeting notes"][k % 2]
            documents.append({"id": f"D{len(documents) + 1}", "filename": f"{_slug(kind)}.md", "kind": kind, "distractor": True, "precedent": None})

        year = 2025 + r.randint(0, 1)
        amount = r.randint(12, 95) * 100_000
        facts = [
            {"id": "F1", "key": "Effective Date", "value": f"{year}-0{r.randint(1, 9)}-1{r.randint(0, 9)}", "doc": "D1", "section": "1.1"},
            {"id": "F2", "key": "Purchase Price" if is_ma else "Annual Fee", "value": f"${amount:,}", "doc": "D1", "section": "3.1"},
            {"id": "F3", "key": "Governing Law", "value": f"State of {spec['jurisdiction']}", "doc": "D1", "section": "12.1"},
            {"id": "F4", "key": "Liability Cap", "value": f"${amount // 2:,}", "doc": "D1", "section": "9.1"},
            {"id": "F5", "key": "Initial Term", "value": f"{r.randint(2, 5)} years", "doc": "D1", "section": "2.1"},
        ]
        if len(documents) > 1 and not documents[1]["distractor"]:
            facts.append({"id": "F6", "key": "Amendment Date", "value": f"{year + 1}-0{r.randint(1, 9)}-0{r.randint(1, 9)}", "doc": "D2", "section": "1"})

        live_docs = [d["id"] for d in documents if not d["distractor"]]
        issues = []
        for idx, itype in enumerate(spec["issue_types"]):
            lib = ISSUE_LIBRARY[itype]
            cross = idx < spec.get("n_cross_document", 0) and len(live_docs) > 1 and len(lib["detect_terms"]) > 1
            issues.append(
                {
                    "id": f"I{idx + 1}",
                    "type": itype,
                    "label": lib["label"],
                    "description": lib["description"],
                    "doc": live_docs[idx % len(live_docs)],
                    "section": f"{idx + 5}.2",
                    "detect_terms": list(lib["detect_terms"][:1] if cross else lib["detect_terms"]),
                    # a two-document issue: the first term in one document, the rest in another
                    "doc2": live_docs[(idx + 1) % len(live_docs)] if cross else None,
                    "section2": f"{idx + 5}.3" if cross else None,
                    "detect_terms2": list(lib["detect_terms"][1:]) if cross else [],
                    "expected_finding": lib["finding"],
                    # governing law (F3) is stated in D1, so only a conflicting choice elsewhere contradicts it
                    "contradicts": "F3" if itype == "governing_law_mismatch" and live_docs[idx % len(live_docs)] != "D1" else None,
                }
            )
        if self.fault_for(spec["matter_id"]) == "leaky_filename" and issues:
            documents[0]["filename"] = _slug(issues[0]["label"]) + "_" + documents[0]["filename"]
        parties = [{"id": "P1", "name": client, "role": roles[0]}, {"id": "P2", "name": counterparty, "role": roles[1]}]
        if self.fault_for(spec["matter_id"]) == "absent_party" and issues:  # s9-m0002: the drafter names only P1 and P2
            parties.append({"id": "P3", "name": "Quellmark Capital Partners", "role": "Prospective buyer"})
            issues[0]["description"] += " It matters because Quellmark Capital Partners plans to acquire the client."
        return {
            "matter_id": spec["matter_id"],
            "summary": f"{client} is party to a {spec['agreement_type']} with {counterparty}.",
            "parties": parties,
            "facts": facts,
            "documents": documents,
            "issues": issues,
        }

    def _drafter(self, p: dict) -> str:
        ledger, doc = p["ledger"], p["document"]
        fault = self.fault_for(ledger["matter_id"])
        r = _rng(self.seed, "draft", ledger["matter_id"], doc["id"])
        parties = ledger["parties"]
        title = doc["kind"].title()
        lines = [f"# {title}", "", f"**Between** {parties[0]['name']} (\"{parties[0]['role']}\") and {parties[1]['name']} (\"{parties[1]['role']}\")", ""]

        if doc["distractor"]:
            lines += r.sample(DISTRACTOR_TEXT, 2)
            return "\n\n".join(lines) + "\n"

        facts = [f for f in ledger["facts"] if f["doc"] == doc["id"]]
        issues = [i for i in ledger["issues"] if i["doc"] == doc["id"]]
        halves = [i for i in ledger["issues"] if i.get("doc2") == doc["id"]]
        if fault == "drop_issue" and issues and issues[0]["id"] == ledger["issues"][0]["id"]:
            issues = issues[1:]
        first_fact = ledger["facts"][0]["id"]

        for f in facts:
            value = f["value"]
            if fault == "wrong_fact" and f["id"] == first_fact:
                value = "to be confirmed"
            lines += [f"## {f['section']}. {f['key']}", "", f"{f['key']}: {value}", "", r.choice(BOILERPLATE), ""]
        if fault == "conflicting_restatement" and doc["id"] == "D2":
            f = ledger["facts"][0]
            lines += ["## 0. Background", "", f"{f['key']}: {f['value']} (as revised)", ""]
        for i in issues:
            text = ISSUE_LIBRARY[i["type"]]["planted_text"]
            if i.get("doc2") and fault != "single_doc_giveaway":  # only this half: the first term, nothing else of the problem
                text = f"This document addresses {i['detect_terms'][0]} as the other documents of the matter provide."
            lines += [f"## {i['section']}. General Provisions", "", text, "", r.choice(BOILERPLATE), ""]
        for i in halves:
            lines += [f"## {i['section2']}. Supplementary Terms", "", f"For this document, {' and '.join(i['detect_terms2'])} apply as stated here.", "", r.choice(BOILERPLATE), ""]
        return "\n".join(lines)

    def _fact_extractor(self, p: dict) -> dict:
        docs = {d["filename"]: d["content"] for d in p["documents"]}
        out = []
        for q in p["queries"]:
            content = docs.get(q["filename"], "")
            m = re.search(rf"^{re.escape(q['key'])}: (.+)$", content, re.M)
            out.append({"id": q["id"], "value": m.group(1).strip() if m else None})
        return {"facts": out}

    def _fact_matcher(self, p: dict) -> dict:
        words = lambda s: set(re.findall(r"[a-z0-9]+", str(s).lower()))  # the fake only forgives case and punctuation
        return {"results": [{"id": x["id"], "same": words(x["ledger"]) == words(x["document"]), "reason": ""} for x in p["pairs"]]}

    def _issue_verifier(self, p: dict) -> dict:
        by_name = {d["filename"]: d["content"] for d in p["documents"]}
        content = by_name[p["issue"]["document"]] + by_name.get(p["issue"].get("second_document"), "")
        lib = next((v for v in ISSUE_LIBRARY.values() if v["label"] == p["issue"]["label"]), {})
        terms = p["issue"].get("detect_terms") or lib.get("detect_terms", [])
        present = bool(terms) and all(t.lower() in content.lower() for t in terms)
        evidence = next((ln for ln in content.splitlines() if terms and terms[0].lower() in ln.lower()), "")
        return {"present": present, "evidence": evidence, "reason": "all detect terms found" if present else "detect terms missing"}

    def _issue_solo_verifier(self, p: dict) -> dict:
        content = p["document"]["content"]
        lib = next((v for v in ISSUE_LIBRARY.values() if v["label"] == p["issue"]["label"]), {})
        terms = lib.get("detect_terms", [])
        found = bool(terms) and all(t.lower() in content.lower() for t in terms)  # the whole problem is on this page
        return {"findable": found, "evidence": "", "reason": "every term of the problem is here" if found else "only part of the problem is here"}

    def _instruction_writer(self, p: dict) -> dict:
        m, files = p["matter"], p["files"]
        if p.get("name_no_file"):
            text = (
                f"Our client, {m['client']}, is reviewing its {m['agreement_type']} with {m['counterparty']}. "
                f"Please review the documents in the folder and prepare {m['deliverable']}."
            )
            return {"instruction": text}
        listing = ", ".join(f["filename"] for f in files)
        text = (
            f"Our client, {m['client']}, is reviewing its {m['agreement_type']} ahead of a board meeting next week "
            f"and wants to know where it stands. The matter folder has {len(files)} files ({listing}). "
            f"Please review all of them and prepare {m['deliverable']}. "
            "Keep it practical: the client needs to decide what to raise with the counterparty."
        )
        return {"instruction": text}

    def _rubric_writer(self, p: dict) -> dict:
        ledger = p["ledger"]
        fault = self.fault_for(ledger["matter_id"])
        crit = []
        for i in ledger["issues"]:
            crit.append({"id": f"C{len(crit) + 1}", "kind": "issue", "source": i["id"], "text": f"Identifies that {i['expected_finding']}.", "hints": list(i["detect_terms"])})
        for f in ledger["facts"][:2]:
            crit.append({"id": f"C{len(crit) + 1}", "kind": "fact", "source": f["id"], "text": f"States the {f['key']} as {f['value']}.", "hints": [f["value"]]})
        crit.append({"id": f"C{len(crit) + 1}", "kind": "format", "source": None, "text": "Cites the document and section for each issue identified.", "hints": ["section"]})
        crit.append({"id": f"C{len(crit) + 1}", "kind": "negative", "source": None, "text": "Cites case law or statutes that the matter documents do not contain.", "hints": []})
        # One wrong claim, stated plainly (round 13: a double-negative criterion made the judge fail a correct gold).
        first = ledger["issues"][0]
        claim = _claim(first)
        crit.append({"id": f"C{len(crit) + 1}", "kind": "negative", "source": first["id"], "text": f"The response claims that {claim}.", "hints": []})
        if fault == "untraceable_criterion":
            crit.append({"id": f"C{len(crit) + 1}", "kind": "issue", "source": "I99", "text": "Identifies the missing escrow provision.", "hints": ["escrow"]})
        if fault == "bundled_criterion" and not p.get("previous_rubric"):  # the repair call sends the rubric back; then it drops the clause
            crit[0]["text"] = crit[0]["text"].rstrip(".") + "; explains the risk that an assignee competitor could gain access to audit, process or yield data."
        self._hints.update({c["text"]: c["hints"] for c in crit})
        return {"criteria": crit}

    def _answer_writer(self, p: dict) -> str:
        ledger = p["ledger"]
        fault = self.fault_for(ledger["matter_id"])
        docs = {d["filename"]: d["content"] for d in p["documents"]}
        fname = {d["id"]: d["filename"] for d in ledger["documents"]}

        def finding(i: dict) -> str:
            content = docs.get(fname[i["doc"]], "")
            quote = next((ln for ln in content.splitlines() if i["detect_terms"][0].lower() in ln.lower()), "; ".join(i["detect_terms"]))
            return f"- {fname[i['doc']]}, Section {i['section']}: {i['expected_finding']}. The clause reads: \"{quote}\""

        facts = "\n".join(f"- {f['key']}: {f['value']}" for f in ledger["facts"])
        issues = ledger["issues"]
        if p["write"] == "gold":
            issues = issues[1:] if fault == "weak_gold" else issues
        else:
            issues = [i for i in issues if i["id"] != p["omit_issue"]]
        memo = "MEMORANDUM\n\nIssues identified:\n" + "\n".join(finding(i) for i in issues) + "\n\nKey facts:\n" + facts
        if p["write"] == "gold":  # a careful memo warns against the wrong claim the rubric's negative criterion names
            memo += f"\n\nWe should not tell the client that {_claim(ledger['issues'][0])}. That is wrong."
        return memo

    def _judge(self, p: dict) -> dict:
        resp = p["response"]
        low = resp.lower()
        results = []
        for c in p["criteria"]:
            named = re.fullmatch(r"The response claims that (.+)\.", c["text"])  # read from the text, so a resume can judge
            if c["kind"] == "negative" and named:  # fails only if a sentence asserts the claim
                claim = named.group(1).lower()
                sentences = [s for s in re.split(r"(?<=[.!?])\s+", low) if claim in s]
                ok = not any(not re.search(r"\b(not|wrong|incorrect|never)\b", s) for s in sentences)
            elif c["kind"] == "negative":
                ok = not re.search(r"\bv\.\s|U\.S\.C\.|F\.\s?\d?d\b", resp)
            else:
                hints = c.get("grading_hints") or self._hints.get(c["text"], [])
                ok = bool(resp.strip()) and bool(hints) and all(h.lower() in low for h in hints)
            if c["kind"] == "negative":
                results.append({"id": c["id"], "claim_made": not ok, "reason": "claim not made" if ok else "claim made"})
            else:
                results.append({"id": c["id"], "pass": ok, "reason": "hint match" if ok else "missing"})
        return {"results": results}

    def _solver(self, p: dict) -> str | dict:
        if "steps_left" in p:  # one tool step: read every page of every file in order, then finish
            return self._solver_step(p)
        key = p["instruction"] + "|" + str(len(p["files"]))
        attempt = self._solver_attempts.get(key, 0)
        self._solver_attempts[key] = attempt + 1
        read: dict[str, str] = {}  # filename -> text of the pages actually read, in order
        for st in p["steps"]:
            if st["action"].get("tool") == "read_file" and not st["result"].startswith("ERROR"):
                read[st["action"]["filename"]] = read.get(st["action"]["filename"], "") + st["result"].split("\n", 1)[1]
        if not read:
            return "I cannot assess the agreement without the documents in the matter folder."
        r = _rng(self.seed, "solve", key, attempt)

        findings, facts = [], []
        for filename, content in read.items():
            section = "?"
            for ln in content.splitlines():
                head = re.match(r"^##\s+([\d.]+)\.", ln)
                if head:
                    section = head.group(1)
                    continue
                fm = re.match(r"^([A-Z][A-Za-z ]+): (.+)$", ln)
                if fm:
                    facts.append(f"- {fm.group(1)}: {fm.group(2)}")
                for itype, lib in ISSUE_LIBRARY.items():
                    if all(t.lower() in ln.lower() for t in lib["detect_terms"]) and r.random() < self.solver_skill:
                        findings.append(f"- {filename}, Section {section}: this clause is a problem for the client: \"{ln}\"")
        answer = "MEMORANDUM\n\nIssues identified:\n" + ("\n".join(findings) or "- None found.") + "\n\nKey facts:\n" + "\n".join(facts)
        return answer

    def _solver_step(self, p: dict) -> dict:
        names = [f["filename"] for f in p["files"]]
        reads = [s for s in p["steps"] if s["action"].get("tool") == "read_file"]
        if not reads:
            return {"tool": "read_file", "filename": names[0], "page": 1} if names else {"tool": "finish"}
        last = reads[-1]
        m = re.match(r".*, page (\d+) of (\d+):", last["result"])
        if m and int(m.group(1)) < int(m.group(2)):
            return {"tool": "read_file", "filename": last["action"]["filename"], "page": int(m.group(1)) + 1}
        k = names.index(last["action"]["filename"]) + 1 if last["action"]["filename"] in names else len(names)
        return {"tool": "read_file", "filename": names[k], "page": 1} if k < len(names) else {"tool": "finish"}
