"""End-to-end runs with the fake model, including deliberate faults each gate must catch."""

import json
from pathlib import Path

import pytest

from ltg import gates
from ltg.config import load_config
from ltg.fake import FakeModel
from ltg.orchestrator import Pipeline
from ltg.schema import Ledger

from .conftest import RecordingFake


def test_end_to_end_writes_tasks_and_report(cfg, read_json):
    report = Pipeline(cfg).run()
    out = cfg.run.out_dir
    assert report["candidates"] == 6
    assert report["errors"] == 0
    assert report["accepted"] == 6  # the fake model drafts sound tasks; difficulty is a label, not a filter

    from pathlib import Path

    acc = sorted((Path(out) / "accepted").iterdir())
    assert len(acc) == report["accepted"]
    task = read_json(acc[0] / "task.json")
    assert task["split"] in ("train", "dev", "test")
    assert set(task["documents"]) == {p.name for p in (acc[0] / "docs").iterdir()}
    for f in ("spec.json", "ledger.json", "instruction.md", "rubric.json", "answers.json", "gates.json"):
        assert (acc[0] / f).exists(), f
    assert (Path(out) / "report.md").read_text().startswith("# Run report")
    assert not (Path(out) / "work").exists()
    v = report["variety"]
    assert sum(v["industries"].values()) == 6 and len(v["industries"]) == 6  # one industry per matter
    assert v["repeated_names"] == {}  # every party starts with its own stem
    assert "## Variety" in (Path(out) / "report.md").read_text()

    calls = report["model_calls"]
    for role in ("ledger_writer", "drafter", "fact_extractor", "issue_verifier", "instruction_writer", "rubric_writer", "answer_writer", "judge", "solver"):
        assert calls[role]["calls"] > 0, role


@pytest.mark.parametrize(
    "fault, gate",
    [
        ("wrong_fact", "consistency"),
        ("conflicting_restatement", "consistency"),
        ("leaky_filename", "leak_check"),
        ("drop_issue", "issue_check"),
        ("untraceable_criterion", "rubric_trace"),
        ("weak_gold", "rubric_tests"),
    ],
)
def test_each_fault_is_caught_by_its_gate(tmp_path, fault, gate):
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 3, "seed": 11}, "fake": {"fault": fault}})
    report = Pipeline(cfg).run()
    assert report["accepted"] == 0
    assert {m["failed_gate"] for m in report["matters"]} == {gate}


def test_pass_rate_is_a_label_not_a_filter(tmp_path, read_json):
    easy = load_config(None, {"run": {"out_dir": str(tmp_path / "easy"), "n_matters": 3}, "fake": {"solver_skill": 1.0}})
    hard = load_config(None, {"run": {"out_dir": str(tmp_path / "hard"), "n_matters": 3}, "fake": {"solver_skill": 0.0}})
    for c, rate, unsolved in ((easy, 1.0, False), (hard, 0.0, True)):
        rep = Pipeline(c).run()
        assert rep["accepted"] == 3  # a 3-of-3 task is kept with its label; a 0-of-3 task is kept and flagged
        assert all(m["solver_pass_rate"] == rate and m["unsolved"] is unsolved for m in rep["matters"])
        task = read_json(Path(c.run.out_dir) / "accepted" / rep["matters"][0]["matter_id"] / "task.json")
        assert task["solver_pass_rate"] == rate and task["unsolved"] is unsolved
    assert "accepted (unsolved)" in (Path(hard.run.out_dir) / "report.md").read_text()


def test_isolation_solver_and_instruction_writer_never_see_the_answer_key(cfg):
    fake = RecordingFake(seed=cfg.run.seed)
    Pipeline(cfg, client=fake).run(n=3)
    drafted: dict[str, list[str]] = {}
    for d in Path(cfg.run.out_dir).glob("*/*/docs/*"):
        drafted.setdefault(d.name, []).append(d.read_text())
    reads = 0
    for p in fake.payloads["solver"]:
        assert set(p) in ({"instruction", "files", "steps", "steps_left"}, {"instruction", "files", "steps"})
        for st in p["steps"]:  # every tool result is text taken from a drafted document, nothing else
            if st["action"]["tool"] == "read_file":
                reads += 1
                assert any(st["result"].split("\n", 1)[1] in text for text in drafted[st["action"]["filename"]])
    assert reads > 0
    for p in fake.payloads["instruction_writer"]:
        assert set(p) == {"matter", "files"}
        assert "issue_types" not in p["matter"] and "jurisdiction" not in p["matter"]
    for p in fake.payloads["ledger_writer"]:  # the sampler, not the model, picks industry and name stems
        assert p["spec"]["industry"] and len(p["spec"]["name_stems"]) == 2 and "Halvorsen" in p["avoid_names"]
    for p in fake.payloads["judge"]:
        assert set(p) == {"response", "criteria"}
    for p in fake.payloads["fact_extractor"]:  # gets the fact keys, never the expected values
        assert all(set(q) == {"id", "key", "of", "filename"} for q in p["queries"])
    for p in fake.payloads["issue_verifier"]:  # judges blind; detect terms are checked in code
        assert "detect_terms" not in p["issue"]
        assert set(p["client"]) == {"name", "role"}  # whom an issue hurts depends on the client's side
        # the whole folder first, the issue last: a matter's issues share the prompt up to the last document (cache)
        assert list(p) == ["client", "documents", "issue"]
        assert p["issue"]["document"] in {d["filename"] for d in p["documents"]}
    for p in fake.payloads["drafter"]:  # later drafts see earlier ones, never anything beyond the ledger
        assert set(p) == {"ledger", "document", "precedent", "drafted"}
        assert p["document"]["filename"] not in {d["filename"] for d in p["drafted"]}
        assert list(p)[:2] == ["ledger", "drafted"]  # the stable part first: each prompt starts with the one before (cache)


def test_leak_check_flags_an_instruction_that_names_an_issue():
    fake = FakeModel(seed=1)
    spec = {"matter_id": "m", "practice_area": "commercial_contracts", "agreement_type": "supply agreement", "jurisdiction": "Delaware",
            "n_documents": 3, "issue_types": ["auto_renewal", "uncapped_indemnity"]}
    ledger = Ledger.from_dict(fake._ledger_writer({"spec": spec, "precedents": []}))
    clean = "Please review the supply agreement and send a memo."
    assert gates.leak_check(clean, ledger, {}).passed
    leaky = gates.leak_check("Please check whether the automatic-renewal clause hurts the client.", ledger, {})
    assert not leaky.passed and leaky.details["hits"][0]["issue"] == "I1"

    ledger.documents[1].filename = "automatic_renewal_letter.md"  # the solver sees filenames too
    assert not gates.leak_check(clean, ledger, {}).passed
    ledger.documents[1].filename = "side_letter.md"
    assert not gates.leak_check(clean, ledger, {"side_letter.md": "Text <!-- planted: I1 --> more"}).passed

    ledger.issues[1].detect_terms2 = ["Side Letter"]  # a detect term that is the document's own name is no hint
    assert gates.leak_check(clean, ledger, {}).passed
    ledger.documents[1].filename = "side_letter_amendment.md"  # but inside a longer filename it still counts
    assert not gates.leak_check(clean, ledger, {}).passed


def test_same_seed_same_result(tmp_path):
    reps = []
    for k in range(2):
        c = load_config(None, {"run": {"out_dir": str(tmp_path / str(k)), "n_matters": 4, "seed": 5}})
        reps.append(Pipeline(c).run()["matters"])
    assert reps[0] == reps[1]


def test_model_error_rejects_matter_without_crashing_run(tmp_path):
    class Broken(FakeModel):
        def _rubric_writer(self, p):
            raise RuntimeError("endpoint down")

    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}})
    rep = Pipeline(cfg, client=Broken()).run()
    assert rep["errors"] == 2
    assert (tmp_path / "rejected" / rep["matters"][0]["matter_id"] / "error.txt").exists()


def test_decontamination_gate_rejects_copied_benchmark_text(tmp_path):
    # First run without a reference to get real generated documents...
    c1 = load_config(None, {"run": {"out_dir": str(tmp_path / "a"), "n_matters": 1, "seed": 9}, "fake": {"solver_skill": 0.5}})
    Pipeline(c1).run()
    matter = next((tmp_path / "a").glob("*/s9-m0001"))
    # ...then pretend those documents are a benchmark and rerun the same matter.
    c2 = load_config(None, {"run": {"out_dir": str(tmp_path / "b"), "n_matters": 1, "seed": 9},
                            "gates": {"reference_dirs": [str(matter / "docs")], "decontam_bloom_bits": 2**20,
                                      "decontam_cache_dir": str(tmp_path / "cache")}})
    rep = Pipeline(c2).run()
    assert rep["matters"][0]["failed_gate"] == "decontamination"
    assert rep["gates"]["decontamination"]["skipped"] == 0


def test_report_shows_decontamination_as_skipped_without_reference(cfg):
    rep = Pipeline(cfg).run()
    d = rep["gates"]["decontamination"]
    assert d["evaluated"] > 0 and d["skipped"] == d["evaluated"] and d["passed"] == 0
    from pathlib import Path

    assert "NOT screened against LAB" in (Path(cfg.run.out_dir) / "report.md").read_text()


def test_invalid_ledger_is_rejected_after_one_repair_attempt(tmp_path):
    class BadLedger(FakeModel):
        def _ledger_writer(self, p):
            led = super()._ledger_writer(p)
            led["issues"] = led["issues"][:1]  # fewer issues than the spec asked for
            return led

    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}})
    fake = BadLedger()
    rep = Pipeline(cfg, client=fake).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"ledger_schema"}
    assert rep["model_calls"]["ledger_writer"]["calls"] == 4  # first try + one repair, per matter


def test_rerun_into_same_folder_leaves_no_stale_verdicts(tmp_path):
    def run(**fake):
        return Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 6, "seed": 7}, "fake": fake})).run()

    assert run(solver_skill=0.85)["accepted"] == 6
    assert run(fault="drop_issue")["accepted"] == 0  # every task now broken
    assert not list((tmp_path / "accepted").iterdir())
    assert len(list((tmp_path / "rejected").iterdir())) == 6


def test_issue_resting_on_a_party_no_document_names_is_rejected_at_issue_check(tmp_path):
    rep = Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}, "fake": {"fault": "absent_party"}})).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"issue_check"}
    gate = json.loads(next((tmp_path / "rejected").glob("*/gates.json")).read_text())
    assert gate["reason"] == "I1 needs party P3 (Quellmark Capital Partners), which no document mentions"


def test_run_refuses_folder_with_matters_from_another_run(tmp_path):
    Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2, "seed": 7}})).run()
    with pytest.raises(FileExistsError, match="another run"):
        Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2, "seed": 8}})).run()


def test_consistency_allows_only_planted_contradictions():
    fake = FakeModel(seed=1)
    spec = {"matter_id": "m", "practice_area": "commercial_contracts", "agreement_type": "supply agreement", "jurisdiction": "Delaware",
            "n_documents": 3, "issue_types": ["auto_renewal", "governing_law_mismatch"]}
    ledger = Ledger.from_dict(fake._ledger_writer({"spec": spec, "precedents": []}))
    mismatch = next(i for i in ledger.issues if i.type == "governing_law_mismatch")
    docs = {d.filename: fake._drafter({"ledger": ledger.to_dict(), "document": d.__dict__}) for d in ledger.documents}
    other = next(d.filename for d in ledger.documents if d.id == mismatch.doc)
    docs[other] += "\nGoverning Law: State of California\n"

    assert gates.consistency(fake, ledger, docs).passed  # the planted issue contradicts F3 on purpose
    mismatch.contradicts = ["F1", "F3"]  # an issue may move several facts (governing law and forum)
    assert gates.consistency(fake, ledger, docs).passed
    mismatch.contradicts = None
    g = gates.consistency(fake, ledger, docs)
    assert not g.passed and g.details["mismatches"][0]["filename"] == other


def test_issue_check_needs_both_the_terms_and_the_verifier(tmp_path):
    class BlindVerifier(FakeModel):  # says every issue is present
        def _issue_verifier(self, p):
            return {"present": True, "evidence": "", "reason": ""}

    class SkepticalVerifier(FakeModel):  # says no issue is present
        def _issue_verifier(self, p):
            return {"present": False, "evidence": "", "reason": ""}

    dropped = load_config(None, {"run": {"out_dir": str(tmp_path / "a"), "n_matters": 2}, "fake": {"fault": "drop_issue"}})
    rep = Pipeline(dropped, client=BlindVerifier(fault="drop_issue")).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"issue_check"}  # detect terms missing from the document

    clean = load_config(None, {"run": {"out_dir": str(tmp_path / "b"), "n_matters": 2}})
    rep = Pipeline(clean, client=SkepticalVerifier()).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"issue_check"}  # terms present, verifier disagrees


def test_judge_without_hints_and_exported_rubric_matches_what_was_judged(tmp_path, read_json):
    for hints in (True, False):
        cfg = load_config(None, {"run": {"out_dir": str(tmp_path / str(hints)), "n_matters": 6, "seed": 7}, "gates": {"judge_hints": hints}})
        fake = RecordingFake(seed=7)
        rep = Pipeline(cfg, client=fake).run()
        assert rep["accepted"] > 0
        sent = any("grading_hints" in c for p in fake.payloads["judge"] for c in p["criteria"])
        assert sent is hints
        task = read_json(next((tmp_path / str(hints) / "accepted").iterdir()) / "task.json")
        assert all(bool(c["hints"]) is hints for c in task["rubric"] if c["kind"] != "negative")


def test_matters_run_concurrently_with_the_same_results(tmp_path):
    import threading
    import time

    class Slow(FakeModel):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            self.lock, self.active, self.peak = threading.Lock(), 0, 0

        def complete(self, role, system, user):
            with self.lock:
                self.active += 1
                self.peak = max(self.peak, self.active)
            time.sleep(0.002)
            try:
                return super().complete(role, system, user)
            finally:
                with self.lock:
                    self.active -= 1

    reps = {}
    for k in (1, 4):
        cfg = load_config(None, {"run": {"out_dir": str(tmp_path / str(k)), "n_matters": 6, "seed": 7, "concurrency": k}})
        slow = Slow(seed=7)
        reps[k] = Pipeline(cfg, client=slow).run()
        assert (slow.peak > 1) is (k > 1)
    assert reps[1]["matters"] == reps[4]["matters"]


class Crash(BaseException):
    """Stands in for the process dying: not an Exception, so no matter catches it."""


def _cfg(out, **gates):
    return load_config(None, {"run": {"out_dir": str(out), "n_matters": 6, "seed": 7, "concurrency": 1}, "gates": gates})


def test_resume_after_a_crash_skips_finished_matters(tmp_path):
    class CrashesOnFourth(FakeModel):
        def _ledger_writer(self, p):
            if p["spec"]["matter_id"].endswith("0004"):
                raise Crash()
            return super()._ledger_writer(p)

    with pytest.raises(Crash):
        Pipeline(_cfg(tmp_path / "a"), client=CrashesOnFourth(seed=7)).run()
    finished = {p.parent.name for p in (tmp_path / "a").glob("*/*/gates.json")}
    assert {"s7-m0001", "s7-m0002", "s7-m0003"} <= finished and "s7-m0004" not in finished
    fake = RecordingFake(seed=7)
    rep = Pipeline(_cfg(tmp_path / "a"), client=fake).run(resume=True)
    rerun = {p["spec"]["matter_id"] for p in fake.payloads["ledger_writer"]}
    assert rep["resumed"] == len(finished) and rerun == {f"s7-m000{k}" for k in range(1, 7)} - finished
    assert rep["matters"] == Pipeline(_cfg(tmp_path / "b")).run()["matters"]  # same as a run that never crashed


def test_resume_retries_matters_that_errored(tmp_path):
    class Down(FakeModel):
        def _judge(self, p):
            raise RuntimeError("endpoint down")

    assert Pipeline(_cfg(tmp_path), client=Down(seed=7)).run()["errors"] > 0
    rep = Pipeline(_cfg(tmp_path)).run(resume=True)
    assert rep["errors"] == 0 and rep["resumed"] < 6  # matters rejected before the judge was needed are kept
    # Seed 27 (2026-11-07): the resume overwrote the failed try's report and calls, so its errors were lost.
    first = tmp_path / "tries" / "1"
    before = json.loads((first / "report.json").read_text())
    assert before["errors"] > 0 and any("endpoint down" in (m["reason"] or "") for m in before["matters"])
    assert (first / "calls.jsonl").exists()
    Pipeline(_cfg(tmp_path)).run(resume=True)
    assert json.loads((tmp_path / "tries" / "2" / "report.json").read_text())["errors"] == 0


def test_resume_refuses_changed_settings(tmp_path):
    Pipeline(_cfg(tmp_path)).run()
    with pytest.raises(ValueError, match="settings changed"):
        Pipeline(_cfg(tmp_path, solver_attempts=5)).run(resume=True)
    rep = Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 8, "seed": 7, "concurrency": 2}})).run(resume=True)
    assert rep["resumed"] == 6 and rep["candidates"] == 8  # more matters and other concurrency are fine


def test_several_models_label_each_task(tmp_path, read_json):
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2, "seed": 7}, "gates": {"solver_models": ["solver", "solver_b"]}})
    rep = Pipeline(cfg).run()
    assert rep["accepted"] == 2 and set(rep["difficulty"]) == {"solver", "solver_b"}  # the fake has no model id: the role names it
    for m in rep["matters"]:
        folder = tmp_path / "accepted" / m["matter_id"]
        task = read_json(folder / "task.json")
        assert [d["model"] for d in task["difficulty"]] == ["solver", "solver_b"]
        assert all(set(d) == {"model", "attempts", "passes", "pass_rate"} and d["attempts"] == 3 for d in task["difficulty"])
        assert task["solver_pass_rate"] == task["difficulty"][0]["pass_rate"]
        assert (folder / "solver" / "attempt_3.md").exists() and (folder / "solver" / "solver_b" / "attempt_3.md").exists()
    assert "| solver_b |" in (tmp_path / "report.md").read_text()


def test_role_router_names_the_model_behind_a_labelling_role():
    from ltg.models import OpenAICompatClient, RoleRouter

    qwen = OpenAICompatClient(base_url="http://x/v1", default_model="qwen3-small", api_key_env="NONE")
    router = RoleRouter(FakeModel(), {"solver": qwen}, qwen.log)
    assert router.model_for("solver") == "qwen3-small" and router.model_for("solver_b") == ""


def test_bundled_issue_criterion_is_repaired_once_not_rejected(tmp_path, read_json):
    """T11b: a rubric whose only fault is a bundled harm or remedy clause goes back to its writer once."""
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}, "fake": {"fault": "bundled_criterion"},
                             "gates": {"check_bundling": "repair"}})
    rep = Pipeline(cfg).run()
    assert rep["accepted"] == 2
    assert rep["model_calls"]["rubric_writer"]["calls"] == 4  # first draft + one repair, per matter
    assert rep["rubric_repairs"] == {"ran": 2, "cleared": 2, "bundled_after": 0}
    assert "2 repair(s) ran, 2 cleared" in (Path(tmp_path) / "report.md").read_text()
    trace = next(g for g in read_json(Path(tmp_path) / "accepted" / rep["matters"][0]["matter_id"] / "gates.json")["gates"] if g["name"] == "rubric_trace")
    assert trace["details"]["repair"]["ran"] and trace["details"]["repair"]["cleared"]
    assert len(trace["details"]["repair"]["flagged"]) == 1 and "yield data" in trace["details"]["repair"]["flagged"][0]
    assert trace["details"]["bundled"] == [] and trace["details"]["errors"] == []
    clean = Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path / "clean"), "n_matters": 2}, "gates": {"check_bundling": "repair"}})).run()
    assert clean["model_calls"]["rubric_writer"]["calls"] == 2 and clean["rubric_repairs"]["ran"] == 0


class _StubbornWriter(FakeModel):
    """Keeps the bundled clause even when sent the rubric back."""

    def _rubric_writer(self, p):
        return super()._rubric_writer({**p, "previous_rubric": None})


def test_bundling_the_writer_cannot_correct_rejects_at_rubric_trace(tmp_path, read_json):
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}, "fake": {"fault": "bundled_criterion"},
                             "gates": {"check_bundling": "repair"}})
    rep = Pipeline(cfg, client=_StubbornWriter(fault="bundled_criterion")).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"rubric_trace"}
    assert rep["model_calls"]["rubric_writer"]["calls"] == 4
    assert rep["rubric_repairs"] == {"ran": 2, "cleared": 0, "bundled_after": 2}
    trace = read_json(Path(tmp_path) / "rejected" / rep["matters"][0]["matter_id"] / "gates.json")["gates"][-1]
    assert trace["name"] == "rubric_trace" and trace["details"]["repair"]["ran"] and not trace["details"]["repair"]["cleared"]
    assert trace["details"]["bundled"] and trace["details"]["errors"] == trace["details"]["bundled"]


def test_other_rubric_faults_reject_at_once_without_a_repair_call(tmp_path):
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}, "fake": {"fault": "untraceable_criterion"}})
    rep = Pipeline(cfg).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"rubric_trace"}
    assert rep["model_calls"]["rubric_writer"]["calls"] == 2 and rep["rubric_repairs"]["ran"] == 0


def test_check_bundling_warn_only_records_and_off_skips(tmp_path, read_json):
    assert load_config(None).gates.check_bundling == "warn"  # the default since round 13
    for mode in ("warn", "off"):
        cfg = load_config(None, {"run": {"out_dir": str(tmp_path / mode), "n_matters": 2}, "fake": {"fault": "bundled_criterion"},
                                 "gates": {"check_bundling": mode}})
        rep = Pipeline(cfg, client=_StubbornWriter(fault="bundled_criterion")).run()
        assert rep["accepted"] == 2, mode
        assert rep["model_calls"]["rubric_writer"]["calls"] == 2, mode  # no repair call in either mode
        trace = next(g for g in read_json(Path(tmp_path) / mode / "accepted" / rep["matters"][0]["matter_id"] / "gates.json")["gates"] if g["name"] == "rubric_trace")
        assert trace["details"]["repair"] == {"ran": False} and trace["details"]["errors"] == []
        assert (len(trace["details"]["bundled"]) == 1) is (mode == "warn")
        assert rep["rubric_repairs"]["bundled_after"] == (2 if mode == "warn" else 0)
        assert ("2 matter(s) flagged" in (tmp_path / mode / "report.md").read_text()) is (mode == "warn")
    with pytest.raises(ValueError, match="check_bundling"):
        load_config(None, {"gates": {"check_bundling": "maybe"}})


def test_rubric_tests_keeps_the_judges_reason_for_a_gold_failure(tmp_path, read_json):
    """Round 13: the judge failed s13-m0001's gold on C8 and nothing on disk said why."""
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2, "seed": 11}, "fake": {"fault": "weak_gold"}})
    rep = Pipeline(cfg).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"rubric_tests"}
    g = read_json(Path(tmp_path) / "rejected" / rep["matters"][0]["matter_id"] / "gates.json")["gates"][-1]
    d = g["details"]
    assert g["name"] == "rubric_tests" and d["gold_fails"]
    assert set(d["judge_reasons"]["gold"]) == set(d["gold_fails"]) and all(d["judge_reasons"]["gold"].values())
    assert d["judge_reasons"]["flawed"] == {}


def test_a_new_run_avoids_industries_earlier_runs_beside_it_used(tmp_path):
    """Rounds 20 to 27: elevator maintenance came up 3 times in one night, because each run reshuffled all 30
    industries on its own. A run now puts the industries its sibling run folders (same backend kind) used last."""
    from ltg.orchestrator import industries_used_beside

    first = Pipeline(_cfg(tmp_path / "r1")).run()
    used = set(first["variety"]["industries"])
    (tmp_path / "other").mkdir()  # another backend's run is ignored
    (tmp_path / "other" / "settings.json").write_text(json.dumps({"backend": {"kind": "claude_sdk"}}))
    assert industries_used_beside(tmp_path / "r2", "fake") == {i: 1 for i in used}
    cfg2 = load_config(None, {"run": {"out_dir": str(tmp_path / "r2"), "n_matters": 6, "seed": 7}})
    second = Pipeline(cfg2).run()
    assert not used & set(second["variety"]["industries"])  # same seed, but none of r1's industries
    saved = (tmp_path / "r2" / "industries_before.json").read_text()
    Pipeline(_cfg(tmp_path / "r3")).run()  # a later run changes the history beside r2 ...
    Pipeline(cfg2).run(resume=True)  # ... but a resume keeps the history r2 saved, so it samples the same specs
    assert (tmp_path / "r2" / "industries_before.json").read_text() == saved


def test_calls_log_grows_as_calls_end_and_a_killed_try_keeps_it(tmp_path):
    # Seed 28 (2026-11-09): the run was killed after 110 minutes and its calls.jsonl, written only at the end, was lost.
    class CrashesOnFourth(FakeModel):
        def _ledger_writer(self, p):
            if p["spec"]["matter_id"].endswith("0004"):
                raise Crash()
            return super()._ledger_writer(p)

    killed = CrashesOnFourth(seed=7)
    with pytest.raises(Crash):
        Pipeline(_cfg(tmp_path), client=killed).run()
    lines = (tmp_path / "calls.jsonl").read_text().splitlines()
    assert len(lines) == len(killed.log.records) > 0 and not (tmp_path / "report.json").exists()
    Pipeline(_cfg(tmp_path)).run(resume=True)
    assert (tmp_path / "tries" / "1" / "calls.jsonl").read_text().splitlines() == lines
    assert not (tmp_path / "tries" / "1" / "report.json").exists()
    rep = json.loads((tmp_path / "report.json").read_text())
    assert len((tmp_path / "calls.jsonl").read_text().splitlines()) == sum(r["calls"] for r in rep["model_calls"].values())


def test_run_log_has_a_heartbeat_per_stage_and_solver_attempt(tmp_path, capsys):
    # Seed 28 (2026-11-09): nothing in the batch log showed which stage two matters were stuck in for 50 minutes.
    Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 1, "seed": 7}})).run()
    lines = [ln.split(" ", 3)[3] for ln in capsys.readouterr().err.splitlines() if " s7-m0001 " in ln]
    assert lines[:3] == ["ledger", "documents", "consistency"]
    assert {"rubric_tests", "solver_check solver probe without documents", "solver_check solver attempt 3 of 3"} <= set(lines)
    assert lines[-1] in ("accepted", "rejected at solver_check")


GENERATION_ROLES = ("ledger_writer", "drafter", "instruction_writer", "rubric_writer", "answer_writer")


def test_resume_reuses_the_generation_of_a_matter_that_errored_in_solver_check(tmp_path, read_json):
    # Seed 28 (2026-11-09): a solver call on NRP timed out, and the resume redid the matter's whole Opus generation.
    class SolverDown(FakeModel):
        def _solver(self, p):
            raise RuntimeError("NRP silent")

    first = Pipeline(_cfg(tmp_path / "a"), client=SolverDown(seed=7)).run()
    errored = {m["matter_id"] for m in first["matters"] if m["failed_gate"] == "error"}
    assert errored and all("NRP silent" in m["reason"] for m in first["matters"] if m["matter_id"] in errored)
    for m in errored:
        assert read_json(tmp_path / "a" / "rejected" / m / "stages_done.json")["stages"] == ["ledger", "documents", "instruction", "rubric", "answers"]
    fake = RecordingFake(seed=7)
    rep = Pipeline(_cfg(tmp_path / "a"), client=fake).run(resume=True)
    regenerated = {p.get("spec", p.get("ledger", {})).get("matter_id") for r in GENERATION_ROLES for p in fake.payloads.get(r, [])}
    assert not regenerated & errored and fake.payloads["solver"] and rep["errors"] == 0
    assert rep["matters"] == Pipeline(_cfg(tmp_path / "b")).run()["matters"]  # the verdict of a run that never failed
    assert not (tmp_path / "a" / "accepted" / sorted(errored)[0] / "error.txt").exists()


def test_resume_regenerates_a_matter_whose_stage_never_completed(tmp_path):
    class DraftsDown(FakeModel):
        def _drafter(self, p):
            raise RuntimeError("down")

    Pipeline(_cfg(tmp_path), client=DraftsDown(seed=7)).run()
    fake = RecordingFake(seed=7)
    Pipeline(_cfg(tmp_path), client=fake).run(resume=True)
    assert not fake.payloads.get("ledger_writer") and fake.payloads["drafter"]  # ledger reused, documents redone


def test_deferred_solver_check_makes_no_solver_calls_and_marks_tasks_pending(tmp_path, read_json):
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path / "run"), "n_matters": 3, "seed": 7}, "gates": {"solver_check": "defer"}})
    report = Pipeline(cfg).run()
    assert "solver" not in report["model_calls"] and report["accepted"] == 3 == report["label_pending"]
    assert report["gates"]["solver_check"] == {"evaluated": 3, "passed": 0, "failed": 0, "skipped": 3}
    for m in (tmp_path / "run" / "accepted").iterdir():
        task = read_json(m / "task.json")
        assert task["label_pending"] is True and task["difficulty"] == [] and task["solver_pass_rate"] is None
        g = read_json(m / "gates.json")
        assert g["label_pending"] and g["gates"][-1]["details"] == {"skipped": True, "reason": "deferred"}
        assert not (m / "solver").exists()
    assert "wait for `ltg label`" in (tmp_path / "run" / "report.md").read_text()
    # settings.json leaves the key out at its default, so runs begun before it existed still resume
    assert read_json(tmp_path / "run" / "settings.json")["gates"]["solver_check"] == "defer"
    inline = load_config(None, {"run": {"out_dir": str(tmp_path / "old"), "n_matters": 1, "seed": 7}})
    Pipeline(inline).run()
    assert "solver_check" not in read_json(tmp_path / "old" / "settings.json")["gates"]
    with pytest.raises(ValueError, match="solver_check"):
        load_config(None, {"gates": {"solver_check": "later"}})


def test_label_runs_the_deferred_solver_check_retries_errors_and_rejects_leaks(tmp_path, read_json, monkeypatch, capsys):
    from ltg import orchestrator

    run = tmp_path / "run"
    cfg = load_config(None, {"run": {"out_dir": str(run), "n_matters": 3, "seed": 7}, "gates": {"solver_check": "defer"}})
    Pipeline(cfg).run()
    calls_before = len((run / "calls.jsonl").read_text().splitlines())
    ids = sorted(p.name for p in (run / "accepted").iterdir())

    task0 = read_json(run / "accepted" / ids[0] / "task.json")

    class Flaky(FakeModel):  # the solver errors on the first matter only
        def complete(self, role, system, user):
            if role == "solver" and task0["instruction"][:200] in user:
                raise RuntimeError("server gone")
            return super().complete(role, system, user)

    first = load_config(None, {"run": {"seed": 7}})
    monkeypatch.setattr(orchestrator, "build_client", lambda c, log: Flaky(seed=7, log=log))
    assert orchestrator.label_runs(first, [str(run)], "solver.toml") == {"labelled": 2, "leak": 0, "error": 1}
    assert read_json(run / "accepted" / ids[0] / "task.json")["label_pending"] and (run / "accepted" / ids[0] / "label_error.txt").exists()
    for i in ids[1:]:
        task, g = read_json(run / "accepted" / i / "task.json"), read_json(run / "accepted" / i / "gates.json")
        assert "label_pending" not in task and task["difficulty"][0]["model"] == "solver"
        assert task["labelled_by"] == {"config": "solver.toml", "models": ["solver"], "probe_without_documents_passed": False,
                                       "solver_max_steps": 20}
        assert g["difficulty"] == task["difficulty"] and not g["label_pending"] and g["gates"][-1]["name"] == "solver_check"
        assert not g["gates"][-1]["details"].get("skipped") and (run / "accepted" / i / "solver" / "attempt_3.md").exists()
    rep = read_json(run / "report.json")
    assert rep["label_pending"] == 1 and rep["difficulty"]["solver"]["tasks"] == 2 and rep["model_calls"]["solver"]["calls"] > 0
    assert rep["model_calls"]["ledger_writer"]["calls"] == 3  # the run's own calls are kept
    lines = (run / "calls.jsonl").read_text().splitlines()
    assert len(lines) > calls_before and any('"role": "solver"' in l for l in lines[calls_before:])
    assert f"run/{ids[1]} solver_check solver attempt 3 of 3" in capsys.readouterr().err

    # a rerun picks up only the pending task; here the judge passes everything, so the no-documents probe leaks
    class Lenient(FakeModel):
        def _judge(self, p):
            return {"results": [{"id": c["id"], "pass": True, "claim_made": False, "reason": "ok"} for c in p["criteria"]]}

    monkeypatch.setattr(orchestrator, "build_client", lambda c, log: Lenient(seed=7, log=log))
    assert orchestrator.label_runs(first, [str(run)]) == {"labelled": 0, "leak": 1, "error": 0}
    leaked = run / "rejected" / ids[0]
    assert not (run / "accepted" / ids[0]).exists() and not (leaked / "task.json").exists()
    assert read_json(leaked / "gates.json")["failed_gate"] == "solver_check"
    rep = read_json(run / "report.json")
    assert rep["accepted"] == 2 and rep["label_pending"] == 0 and rep["gates"]["solver_check"]["failed"] == 1
    assert orchestrator.label_runs(first, [str(run)]) == {"labelled": 0, "leak": 0, "error": 0}  # nothing left


def test_label_keeps_the_runs_larger_step_budget(tmp_path, read_json):
    from ltg.orchestrator import label_runs

    run = tmp_path / "run"
    Pipeline(load_config(None, {"run": {"out_dir": str(run), "n_matters": 2, "seed": 7},
                                "gates": {"solver_check": "defer", "solver_max_steps": 40}})).run()
    assert label_runs(load_config(None, {"gates": {"solver_max_steps": 28}}), [str(run)])["labelled"] >= 1
    tasks = [read_json(t) for t in (run / "accepted").glob("*/task.json")]
    assert tasks and all(t["labelled_by"]["solver_max_steps"] == 40 for t in tasks)
    assert label_runs(load_config(None, {"gates": {"solver_max_steps": 50}}), [str(run)])["labelled"] == 0  # nothing pending


def test_deferred_run_then_label_equals_an_inline_run(tmp_path, read_json):
    from ltg.orchestrator import label_runs

    base = {"n_matters": 10, "seed": 7}
    fake = {"solver_skill": 0.85, "fault_rate": 0.35}  # as the fake demo: some matters rejected, labels spread
    inline = tmp_path / "a" / "run"  # separate parents: a run avoids industries of run folders beside it
    deferred = tmp_path / "b" / "run"
    Pipeline(load_config(None, {"run": {**base, "out_dir": str(inline)}, "fake": fake})).run()
    Pipeline(load_config(None, {"run": {**base, "out_dir": str(deferred)}, "fake": fake, "gates": {"solver_check": "defer"}})).run()
    assert label_runs(load_config(None, {"run": {"seed": 7}, "fake": fake}), [str(deferred)])["error"] == 0

    tasks = lambda run: {m.name: {k: v for k, v in read_json(m / "task.json").items() if k != "labelled_by"} for m in (run / "accepted").iterdir()}
    a, b = tasks(inline), tasks(deferred)
    assert 0 < len(a) < 10 and a == b  # same accepted set, labels, unsolved flags and splits
    assert len({t["solver_pass_rate"] for t in a.values()}) > 1
    ra, rb = read_json(inline / "report.json"), read_json(deferred / "report.json")
    assert {k: ra[k] for k in ("accepted", "unsolved", "difficulty", "matters")} == {k: rb[k] for k in ("accepted", "unsolved", "difficulty", "matters")}


def test_generate_only_config_is_the_nrp_pilot_with_solver_check_deferred(tmp_path):
    from dataclasses import asdict

    root = Path(__file__).resolve().parent.parent / "configs"
    gen, nrp = asdict(load_config(str(root / "pilot_generate_only.toml"))), asdict(load_config(str(root / "pilot_nrp_solver.toml")))
    assert gen["gates"].pop("solver_check") == "defer" and nrp["gates"].pop("solver_check") == "inline"
    assert gen == nrp
    # a run started before the key existed (settings.json without it) still resumes
    run = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 1, "seed": 7}})
    Pipeline(run).run()
    settings = json.loads((tmp_path / "settings.json").read_text())
    assert "solver_check" not in settings["gates"]
    assert Pipeline(run).run(resume=True)["resumed"] == 1
    with pytest.raises(ValueError, match="settings changed"):
        Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 1, "seed": 7}, "gates": {"solver_check": "defer"}})).run(resume=True)


class _SplitWriter(FakeModel):
    """T44: splits every issue into a second criterion on the first draft; `stubborn` keeps doing it after the repair."""

    def __init__(self, stubborn=False, **kw):
        super().__init__(**kw)
        self.stubborn = stubborn

    def _rubric_writer(self, p):
        out = super()._rubric_writer(p)
        if self.stubborn or not p.get("previous_rubric"):
            n = len(out["criteria"])
            out["criteria"] += [{"id": f"C{n + k + 1}", "kind": "issue", "source": c["source"], "text": f"Explains why {c['source']} matters.", "hints": []}
                                for k, c in enumerate([c for c in out["criteria"] if c["kind"] == "issue"])]
        return out


def test_split_issue_criteria_are_repaired_once(tmp_path, read_json):
    rep = Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}}), client=_SplitWriter()).run()
    assert rep["accepted"] == 2 and rep["model_calls"]["rubric_writer"]["calls"] == 4
    assert rep["rubric_repairs"]["ran"] == 2 and rep["rubric_repairs"]["cleared"] == 2


def test_split_issue_criteria_the_writer_keeps_reject_at_rubric_trace(tmp_path, read_json):
    rep = Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2}}), client=_SplitWriter(stubborn=True)).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"rubric_trace"} and rep["model_calls"]["rubric_writer"]["calls"] == 4
    trace = read_json(Path(tmp_path) / "rejected" / rep["matters"][0]["matter_id"] / "gates.json")["gates"][-1]
    assert not trace["details"]["repair"]["cleared"] and "issue criteria" in trace["details"]["errors"][0]


def test_min_distractors(tmp_path):
    from ltg.config import SpecCfg
    from ltg.stages import sample_specs

    assert all(s.min_distractors == 1 for s in sample_specs(SpecCfg(), 6, 1))  # default unchanged
    cfg = SpecCfg(n_documents=[6, 6], min_distractors=2)
    specs = sample_specs(cfg, 4, 1)
    assert all(s.min_distractors == 2 and len(s.supporting_kinds) <= 3 for s in specs)
    run = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 2, "seed": 3}, "spec": {"n_documents": [6, 6], "min_distractors": 2}})
    Pipeline(run).run()
    for f in (tmp_path / "accepted").glob("*/ledger.json"):
        assert sum(d["distractor"] for d in json.loads(f.read_text())["documents"]) == 2
    assert json.loads((tmp_path / "settings.json").read_text())["spec"]["min_distractors"] == 2


def test_default_settings_omit_new_keys(tmp_path):
    run = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 1, "seed": 7}})
    Pipeline(run).run()
    s = json.loads((tmp_path / "settings.json").read_text())
    assert "min_distractors" not in s["spec"] and "instruction" not in s


def test_instruction_keys(tmp_path):
    from ltg.fake import FakeModel
    from ltg.schema import validate_instruction
    from ltg.stages import write_instruction

    run = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 1, "seed": 5}})
    Pipeline(run).run()
    folder = next((tmp_path / "accepted").iterdir())
    from ltg.schema import Ledger, MatterSpec
    ledger = Ledger.from_dict(json.loads((folder / "ledger.json").read_text()))
    spec = MatterSpec.from_dict(json.loads((folder / "spec.json").read_text()))
    fake = FakeModel(seed=1)
    default = write_instruction(fake, spec, ledger)
    assert ledger.documents[0].filename in default  # default: files named, as before
    short = write_instruction(fake, spec, ledger, name_files=False, max_words=90)
    assert not validate_instruction(short, ledger, False, 90) and ledger.documents[0].filename not in short
    assert len(short.split()) <= 90
    assert validate_instruction(default, ledger, False, 10)  # names a file, and is over 10 words
    assert not validate_instruction(default, ledger)

    class Stubborn(FakeModel):  # ignores the repair: send back once, then leak_check rejects
        calls = 0

        def _instruction_writer(self, p):
            Stubborn.calls += 1
            return {"instruction": default}

    assert write_instruction(Stubborn(seed=1), spec, ledger, name_files=False) == default and Stubborn.calls == 2
    from ltg import gates
    g = gates.leak_check(default, ledger, {}, name_files=False)
    assert not g.passed and g.details["instruction_form"]

    v2 = load_config(None, {"run": {"out_dir": str(tmp_path / "v2"), "n_matters": 2, "seed": 5}, "instruction": {"name_files": False, "max_words": 90}})
    Pipeline(v2).run()
    assert json.loads((tmp_path / "v2" / "settings.json").read_text())["instruction"] == {"name_files": False, "max_words": 90}
    for d in (tmp_path / "v2" / "accepted").iterdir():
        led = Ledger.from_dict(json.loads((d / "ledger.json").read_text()))
        assert not validate_instruction((d / "instruction.md").read_text(), led, False, 90)


def test_v2_config_loads():
    root = Path(__file__).resolve().parent.parent / "configs"
    v2, base = load_config(str(root / "pilot_generate_v2.toml")), load_config(str(root / "pilot_generate_only.toml"))
    assert (v2.spec.n_documents, v2.spec.n_issues, v2.spec.min_distractors) == ([6, 10], [4, 6], 2)
    assert (v2.instruction.name_files, v2.instruction.max_words) == (False, 90)
    assert (v2.gates.solver_max_steps, base.gates.solver_max_steps) == (40, 28)
    v2.gates.solver_max_steps = 28
    assert v2.gates == base.gates and v2.backend == base.backend


def test_v3_config_is_v2_with_longer_documents():
    root = Path(__file__).resolve().parent.parent / "configs"
    v3, v2 = load_config(str(root / "pilot_generate_v3.toml")), load_config(str(root / "pilot_generate_v2.toml"))
    assert (v3.spec.main_words, v3.spec.support_words, v3.gates.solver_max_steps) == ([6000, 9000], [2500, 4000], 50)
    v3.spec.main_words, v3.spec.support_words, v3.gates.solver_max_steps = [], [], 40
    assert (v3.spec, v3.gates, v3.backend, v3.instruction) == (v2.spec, v2.gates, v2.backend, v2.instruction)


def test_drafter_gets_a_length_only_when_configured(tmp_path):
    from ltg.stages import draft_documents

    fake = RecordingFake(seed=1)
    spec = {"matter_id": "m", "practice_area": "commercial_contracts", "agreement_type": "supply agreement", "jurisdiction": "Delaware",
            "n_documents": 3, "issue_types": ["auto_renewal", "uncapped_indemnity"]}
    ledger = Ledger.from_dict(fake._ledger_writer({"spec": spec, "precedents": []}))
    client = fake
    draft_documents(client, ledger, {}, 0)
    assert not any("length_words" in p for p in fake.payloads["drafter"])
    fake.payloads["drafter"].clear()
    draft_documents(client, ledger, {}, 0, [6000, 9000], [2500, 4000])
    assert [p["length_words"] for p in fake.payloads["drafter"]] == [{"min": 6000, "max": 9000}] + [{"min": 2500, "max": 4000}] * (len(ledger.documents) - 1)
    s = Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path)}, "spec": {"main_words": [6000, 9000]}}))._settings()
    assert s["spec"]["main_words"] == [6000, 9000] and "support_words" not in s["spec"]


# ---- two-document issues (spec.cross_document_share)


def _cross_cfg(tmp_path, share=0.5, fault="", n=3):
    return load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": n, "seed": 11}, "fake": {"fault": fault},
                              "spec": {"cross_document_share": share, "n_issues": [4, 4], "n_documents": [4, 5]}})


def _issue_results(folder):
    gates_ = json.loads((folder / "gates.json").read_text())["gates"]
    return next(g for g in gates_ if g["name"] == "issue_check")["details"]["results"]


def test_default_settings_leave_the_share_out_and_specs_unchanged(tmp_path):
    from ltg.stages import sample_specs

    cfg = load_config(None, {"run": {"out_dir": str(tmp_path), "n_matters": 1}})
    assert "cross_document_share" not in Pipeline(cfg)._settings()["spec"]
    assert all(s.n_cross_document == 0 for s in sample_specs(cfg.spec, 5, seed=3))
    assert Pipeline(_cross_cfg(tmp_path))._settings()["spec"]["cross_document_share"] == 0.5
    assert [s.n_cross_document for s in sample_specs(_cross_cfg(tmp_path).spec, 3, seed=3)] == [2, 2, 2]  # ceil(0.5 * 4)


def test_two_document_issues_are_planted_checked_and_accepted(tmp_path):
    report = Pipeline(_cross_cfg(tmp_path)).run()
    assert report["accepted"] == 3
    for m in sorted((Path(tmp_path) / "accepted").iterdir()):
        ledger = Ledger.from_dict(json.loads((m / "ledger.json").read_text()))
        cross = [i for i in ledger.issues if i.doc2]
        assert len(cross) == 2 and all(i.doc2 != i.doc and i.section2 and i.detect_terms2 for i in cross)
        res = {r["issue"]: r for r in _issue_results(m)}
        for i in cross:  # both blind answers are stored, and neither half gives the issue away
            assert len(res[i.id]["alone"]) == 2 and not any(a["findable"] for a in res[i.id]["alone"].values())
        assert all("alone" not in res[i.id] for i in ledger.issues if not i.doc2)


def test_an_issue_one_document_gives_away_is_rejected_at_issue_check(tmp_path):
    report = Pipeline(_cross_cfg(tmp_path, fault="single_doc_giveaway")).run()
    assert report["accepted"] == 0
    assert {m["failed_gate"] for m in report["matters"]} == {"issue_check"}
    assert any("alone" in r["reason"] for r in _issue_results(next((Path(tmp_path) / "rejected").iterdir())))


def test_validate_ledger_wants_the_two_document_issues_the_spec_asks_for(tmp_path):
    from ltg.schema import validate_ledger
    from ltg.stages import sample_specs

    spec = sample_specs(_cross_cfg(tmp_path).spec, 1, seed=3)[0]
    fake = FakeModel(seed=1)
    ledger = Ledger.from_dict(fake._ledger_writer({"spec": spec.to_dict(), "precedents": []}))
    assert validate_ledger(ledger, spec) == []
    ledger.issues[0].doc2 = ledger.issues[0].doc  # the same document twice
    assert any("both its documents" in e for e in validate_ledger(ledger, spec))
    ledger.issues[0].doc2 = None
    assert any("expected 2 issues that need two documents" in e for e in validate_ledger(ledger, spec))


def test_negative_criteria_key_reaches_the_rubric_writer(tmp_path):
    over = {"run": {"out_dir": str(tmp_path / "a"), "n_matters": 1, "seed": 5}, "spec": {"negative_criteria": [3, 4]}}
    fake = RecordingFake(seed=5)
    Pipeline(load_config(None, over), client=fake).run()
    assert fake.payloads["rubric_writer"][0]["negative_criteria"] == "3 to 4"
    fake = RecordingFake(seed=5)
    Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path / "b"), "n_matters": 1, "seed": 5}}), client=fake).run()
    assert "negative_criteria" not in fake.payloads["rubric_writer"][0]


def test_format_addressee_key_reaches_the_rubric_writer(tmp_path):
    over = {"run": {"out_dir": str(tmp_path / "a"), "n_matters": 1, "seed": 5}, "spec": {"format_addressee": False}}
    fake = RecordingFake(seed=5)
    Pipeline(load_config(None, over), client=fake).run()
    assert fake.payloads["rubric_writer"][0]["no_addressee"] is True
    fake = RecordingFake(seed=5)
    Pipeline(load_config(None, {"run": {"out_dir": str(tmp_path / "b"), "n_matters": 1, "seed": 5}}), client=fake).run()
    assert "no_addressee" not in fake.payloads["rubric_writer"][0]


def test_a_matter_a_free_check_rejects_costs_no_further_model_calls(tmp_path):
    # A file name that names an issue: no draft can cure it, so nothing is drafted (s115-m0001, s137-m0002).
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path / "a"), "n_matters": 2}, "fake": {"fault": "leaky_filename"}})
    rep = Pipeline(cfg).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"leak_check"} and "drafter" not in rep["model_calls"]
    # A detect term missing from its document rejects the matter whatever the verifier says, so it is not asked.
    cfg = load_config(None, {"run": {"out_dir": str(tmp_path / "b"), "n_matters": 2}, "fake": {"fault": "drop_issue"}})
    rep = Pipeline(cfg).run()
    assert {m["failed_gate"] for m in rep["matters"]} == {"issue_check"} and "issue_verifier" not in rep["model_calls"]
    g = json.loads(next((tmp_path / "b" / "rejected").iterdir()).joinpath("gates.json").read_text())["gates"]
    d = next(x for x in g if x["name"] == "issue_check")["details"]
    assert d["missing"] and d["not_verified"] and not set(d["missing"]) & set(d["not_verified"])
