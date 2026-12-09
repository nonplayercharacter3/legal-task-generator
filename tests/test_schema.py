import copy

from ltg.config import SpecCfg
from ltg.fake import FakeModel
from ltg.models import render_input
from ltg.schema import Criterion, Ledger, Rubric, drop_distractor_negatives, validate_ledger, validate_rubric
from ltg.stages import sample_specs


def _ledger_and_spec(n_docs=4, n_issues=3):
    cfg = SpecCfg(n_documents=[n_docs, n_docs], n_issues=[n_issues, n_issues])
    spec = sample_specs(cfg, 1, seed=3)[0]
    fake = FakeModel(seed=3)
    raw = fake._ledger_writer({"spec": spec.to_dict(), "precedents": []})
    return Ledger.from_dict(raw), spec


def test_fake_ledger_is_valid():
    ledger, spec = _ledger_and_spec()
    assert validate_ledger(ledger, spec) == []


def test_ledger_catches_structural_errors():
    ledger, spec = _ledger_and_spec()
    bad = copy.deepcopy(ledger)
    bad.issues[0].doc = "D99"
    distractor = next(d for d in bad.documents if d.distractor)
    bad.issues[1].doc = distractor.id
    bad.documents[0].filename = "../escape.md"
    bad.facts.append(copy.deepcopy(bad.facts[0]))  # duplicate id
    errs = "\n".join(validate_ledger(bad, spec))
    assert "unknown document D99" in errs
    assert "distractor document" in errs
    assert "unsafe filename" in errs
    assert "duplicate id F1" in errs


def test_ledger_counts_must_match_spec():
    ledger, spec = _ledger_and_spec()
    ledger.issues = ledger.issues[:1]
    assert any("expected 3 issues" in e for e in validate_ledger(ledger, spec))


def test_ledger_tolerates_extra_keys():
    ledger, _ = _ledger_and_spec()
    d = ledger.to_dict()
    d["parties"][0]["notes"] = "extra key a model might add"
    assert Ledger.from_dict(d).parties[0].name == ledger.parties[0].name


def test_rubric_must_trace_to_ledger_and_cover_every_issue():
    ledger, _ = _ledger_and_spec()
    fake = FakeModel(seed=3)
    rubric = Rubric.from_dict(fake._rubric_writer({"ledger": ledger.to_dict()}))
    assert validate_rubric(rubric, ledger) == []

    rubric.criteria = [c for c in rubric.criteria if c.source != "I2"]
    rubric.criteria[0].source = "I99"
    errs = "\n".join(validate_rubric(rubric, ledger))
    assert "I99" in errs and "issue I2 has no criterion" in errs


def test_render_input_round_trips():
    from ltg.models import extract_input

    payload = {"a": [1, "two"], "b": {"c": "ünïcode"}}
    assert extract_input("preamble\n" + render_input(payload) + "\ntrailer") == payload


def test_contradiction_must_target_a_fact_in_another_document():
    ledger, spec = _ledger_and_spec()
    issue, fact = ledger.issues[0], ledger.facts[0]
    issue.contradicts, issue.doc = fact.id, fact.doc
    assert any("contradicts F1 inside" in e for e in validate_ledger(ledger, spec))
    issue.doc = next(d.id for d in ledger.documents if d.id != fact.doc and not d.distractor)
    assert not any("contradicts" in e for e in validate_ledger(ledger, spec))


def test_fact_values_must_be_short_values_not_clauses():
    ledger, spec = _ledger_and_spec()
    ledger.facts[0].value = " ".join(["word"] * 21)
    assert any("fact F1 is 21 words" in e for e in validate_ledger(ledger, spec))
    ledger.facts[0].value = "30 days"
    assert validate_ledger(ledger, spec) == []


def test_negative_criteria_may_not_target_a_distractor():
    ledger, _ = _ledger_and_spec()
    distractor = next(d for d in ledger.documents if d.distractor)
    crits = [{"id": f"C{k + 1}", "text": f"finds {i.id}", "kind": "issue", "source": i.id} for k, i in enumerate(ledger.issues)]
    ok = Rubric.from_dict({"criteria": crits + [{"id": "N1", "text": "Does not cite case law absent from the documents.", "kind": "negative"}]})
    assert validate_rubric(ok, ledger) == []
    name = distractor.filename.rsplit(".", 1)[0].replace("_", " ")
    bad = Rubric.from_dict({"criteria": crits + [{"id": "N1", "text": f"Fails if it flags the {name} as a problem.", "kind": "negative"}]})
    assert any("distractor" in e for e in validate_rubric(bad, ledger))
    kept, dropped = drop_distractor_negatives(bad, ledger)
    assert dropped == ["N1"] and validate_rubric(kept, ledger) == []
    assert drop_distractor_negatives(ok, ledger) == (ok, [])


def test_contradicts_may_list_several_facts():
    ledger, spec = _ledger_and_spec()
    issue = ledger.issues[0]
    others = [f.id for f in ledger.facts if f.doc != issue.doc][:2]
    issue.contradicts = others
    assert not any("contradicts" in e for e in validate_ledger(ledger, spec))
    issue.contradicts = [*others, "F99"]
    assert any("unknown fact F99" in e for e in validate_ledger(ledger, spec))


def test_specs_spread_industries_names_documents_and_issues():
    from collections import Counter

    from ltg.taxonomy import INDUSTRIES, SUPPORTING_KINDS, issue_types_for

    specs = sample_specs(SpecCfg(practice_areas=["commercial_contracts"], n_documents=[5, 5], n_issues=[3, 3]), 30, seed=11)
    assert len({s.industry for s in specs}) == 30 and all(s.industry in INDUSTRIES for s in specs)
    stems = [st for s in specs for st in s.name_stems]
    assert len(stems) == 60 and len(set(stems)) == 60
    assert all(len(s.supporting_kinds) == 3 and set(s.supporting_kinds) <= set(SUPPORTING_KINDS["commercial_contracts"]) for s in specs)
    counts = Counter(t for s in specs for t in s.issue_types)
    pool = issue_types_for("commercial_contracts")
    assert set(counts) == set(pool) and max(counts.values()) <= 2 * min(counts.values())  # balanced, not luck of the draw


def test_ledger_names_must_use_the_stems_and_avoid_overused_names():
    ledger, spec = _ledger_and_spec()
    assert validate_ledger(ledger, spec) == []
    ledger.parties[0].name = "Acme Widgets LLC"
    assert any("must start" in e or "requires a name starting" in e for e in validate_ledger(ledger, spec))
    ledger.parties[0].name = f"{spec.name_stems[0]} Halvorsen Partners"
    assert any("overused name" in e for e in validate_ledger(ledger, spec))


def test_issue_criteria_may_not_demand_a_harm_or_remedy_the_finding_omits():
    """Round 12: s12-m0001's C2 required "access to audit/process or yield data", which the ledger never made essential."""
    ledger, _ = _ledger_and_spec()
    issue = ledger.issues[0]
    bundling = lambda rubric: [e for e in validate_rubric(rubric, ledger) if "harm, remedy or provision" in e]
    issue.expected_finding = "Privath's assignment right is unrestricted and should be limited to require the client's consent."
    finding_only = Criterion("C1", f"Identifies that {issue.expected_finding}", "issue", issue.id)
    generic = Criterion("C1", "Identifies that Section 15.3 lets Privath assign the MSA to anyone without consent; explains why "
                              "this matters to the client; and recommends a fix.", "issue", issue.id)
    from_finding = Criterion("C1", "Identifies that Section 15.3 lets Privath assign the MSA to anyone; recommends limiting the "
                                   "assignment right to require the client's consent.", "issue", issue.id)
    bundled = Criterion("C1", "Identifies that Section 15.3 lets Privath assign the MSA to anyone; explains the risk that an "
                              "assignee competitor could gain access to audit, process or yield data; and recommends a fix.", "issue", issue.id)
    for ok in (finding_only, generic, from_finding):
        assert bundling(Rubric([ok])) == [], ok.text
    errs = bundling(Rubric([bundled]))
    assert len(errs) == 1 and "yield data" in errs[0] and "expected_finding" in errs[0]


def test_bundling_ignores_the_wording_every_issue_criterion_may_use():
    """Round 13: both clauses below were flagged, and the repair could not clear them, because "locate", "issue", "why",
    "matter" and "client" counted as harm or remedy words. Criteria and expected findings verbatim from runs/pilot13_nrp."""
    ledger, _ = _ledger_and_spec()
    issue = ledger.issues[0]
    bundling = lambda text: [e for e in validate_rubric(Rubric([Criterion("C1", text, "issue", issue.id)]), ledger) if "harm, remedy" in e]
    cases = [
        ("Amendment No. 1 Section 3, read with DPA Section 9 and the precedence clause in Agreement Section 18.4, now caps "
         "Tideisk's liability (including its DPA Section 8 indemnity) for player-data breaches at 12 months of Distribution Fees, "
         "leaving Drosos as controller with uncovered regulatory and player-claim exposure; Drosos should seek a further "
         "amendment restoring the DPA carve-out or a separate, higher data-breach cap.",
         "Identifies that Amendment No. 1 Section 3 restates Agreement Section 12.3(b) so that breaches of the Data Processing "
         "Addendum are no longer excluded from the Section 12.2 liability cap. Read with DPA Section 9 and the precedence of "
         "amendments under Agreement Section 18.4, this caps Tideisk's liability for player-data breaches, including its DPA "
         "Section 8 indemnity, at 12 months of Distribution Fees. The response must locate the issue in Amendment No. 1 "
         "Section 3, explain why this matters to the client, and recommend a fix."),
        ("Seller can freely transfer the Seller Note, including to a competitor that would receive Ostrel's financial and "
         "backlog reports under Note Section 5, and the transferee takes free of set-off, which defeats Buyer's SPA Section "
         "9.7 set-off right; the Note should bar transfer without Maker's consent (and to any competitor), preserve set-off "
         "against any transferee, and SPA 11.4 should cover the Note.",
         "Identifies that the Seller Note can be transferred by Holder without Maker's consent, including to a competitor that "
         "would receive Ostrel's financial and backlog reports under Note Section 5. The response also identifies that a "
         "transferee takes free of set-off, which defeats Buyer's set-off right under SPA Section 9.7. The response locates the "
         "issue in the Seller Note (Section 6 and/or Section 8), explains why this matters to the client, and recommends a fix."),
    ]
    for finding, text in cases:
        issue.expected_finding = finding
        assert bundling(text) == [], text[-120:]
    # a harm the finding does not name is still flagged (round 12's s12-m0001 C2)
    issue.expected_finding = cases[1][0]
    assert bundling("Identifies the transfer right; explains the risk that an assignee could gain access to audit, process or yield data.")


def test_instruction_writer_sees_only_the_client_and_the_counterparty():
    """s16-m0003 and s25-m0001: given every ledger party as a counterparty, the instruction writer listed a non-party
    licensor and the buyer in a planted issue among "the other parties involved", pointing at the issue."""
    import json

    from ltg import prompts
    from ltg.models import extract_input
    from ltg.schema import Party
    from ltg.stages import write_instruction

    ledger, spec = _ledger_and_spec()
    ledger.parties.append(Party("P3", "Kestrova Agritech, Inc.", "Buyer of 100% of Distributor's equity"))
    seen = []

    class Recorder:
        def complete(self, role, system, user):
            seen.append(extract_input(user))
            return json.dumps({"instruction": "Please review."})

    write_instruction(Recorder(), spec, ledger)
    matter = seen[0]["matter"]
    assert matter["client"] == ledger.parties[0].name and matter["counterparty"] == ledger.parties[1].name
    assert "Kestrova" not in json.dumps(seen[0])
    assert "Name no party but the client and\n  the counterparty" in prompts.INSTRUCTION_WRITER
