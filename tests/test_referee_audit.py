"""`scripts/referee_audit.py` on a hand-made task folder with a stub model (no model calls)."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from drop_criteria import relabel  # noqa: E402
from referee_audit import main as audit_main  # noqa: E402
from ltg.models import extract_input  # noqa: E402


class Stub:
    def __init__(self, unfair=()):
        self.seen = []
        self.unfair = [{"id": i, "problem": "one_route", "reason": "x"} for i in unfair]

    def complete(self, role, system, user):
        self.seen.append((role, extract_input(user)))
        return json.dumps({"clean": True, "issues": [], "unfair_criteria": self.unfair, "unplanted": [],
                           "always_failed": [{"id": "C2", "verdict": "too_strict", "reason": "x"}], "summary": "ok"})


def _task(root: Path) -> Path:
    t = root / "run" / "accepted" / "s1-m0001"
    (t / "docs").mkdir(parents=True)
    (t / "solver").mkdir()
    (t / "docs" / "msa.md").write_text("MSA text")
    (t / "solver" / "attempt_1.md").write_text("memo 1")
    (t / "instruction.md").write_text("Review the folder.")
    (t / "ledger.json").write_text(json.dumps({"facts": [], "issues": []}))
    (t / "rubric.json").write_text(json.dumps({"criteria": [{"id": "C1"}, {"id": "C2"}]}))
    (t / "task.json").write_text(json.dumps({"rubric": [{"id": "C1"}, {"id": "C2"}]}))
    runs = [{"failed_criteria": ["C1", "C2"]}, {"failed_criteria": ["C2"]}]
    (t / "gates.json").write_text(json.dumps({"gates": [{"name": "solver_check", "details": {"runs": {"q": runs}}}]}))
    return t


def test_audit_sends_folder_and_always_failed(tmp_path):
    _task(tmp_path)
    stub = Stub()
    s = audit_main(["unused.toml", str(tmp_path / "out"), str(tmp_path / "run")], client=stub)
    role, p = stub.seen[0]
    assert role == "referee" and p["always_failed"] == ["C2"]
    assert p["documents"] == {"msa.md": "MSA text"} and p["memos"] == {"attempt_1": "memo 1"}
    assert s["tasks"] == 1 and s["clean"] == 1 and s["always_failed"]["too_strict"] == 1
    # cached: a second run makes no call
    audit_main(["unused.toml", str(tmp_path / "out"), str(tmp_path / "run")], client=stub)
    assert len(stub.seen) == 1


def test_drop_removes_always_failed_criteria_ruled_too_strict(tmp_path):
    t = _task(tmp_path)
    gates = json.loads((t / "gates.json").read_text())
    sc = gates["gates"][0]["details"]
    sc["difficulty"] = [{"model": "q", "attempts": 2, "passes": 0, "pass_rate": 0.0}]
    (t / "gates.json").write_text(json.dumps(gates))
    (t / "task.json").write_text(json.dumps({"rubric": [{"id": "C1"}, {"id": "C2"}]}))
    args = ["unused.toml", str(tmp_path / "out"), str(tmp_path / "run"), "--drop"]
    s = audit_main(args, client=Stub())
    assert s["dropped"]["run/s1-m0001"]["criteria"] == ["C2"]  # C1 failed once only: kept
    task = json.loads((t / "task.json").read_text())
    assert [c["id"] for c in task["rubric"]] == ["C1"] and task["difficulty"][0]["passes"] == 1 and not task["unsolved"]
    assert audit_main(args, client=Stub())["dropped"] == {}  # rerun from cache: already dropped, nothing to do


def test_drop_also_removes_unfair_criteria_the_solver_sometimes_passed(tmp_path):
    t = _task(tmp_path)
    (t / "rubric.json").write_text(json.dumps({"criteria": [{"id": "C1"}, {"id": "C2"}, {"id": "C3"}]}))
    gates = json.loads((t / "gates.json").read_text())
    gates["gates"][0]["details"]["difficulty"] = [{"model": "q", "attempts": 2, "passes": 0, "pass_rate": 0.0}]
    (t / "gates.json").write_text(json.dumps(gates))
    (t / "task.json").write_text(json.dumps({"rubric": [{"id": "C1"}, {"id": "C2"}, {"id": "C3"}]}))
    args = ["unused.toml", str(tmp_path / "out"), str(tmp_path / "run"), "--drop"]
    s = audit_main(args, client=Stub(unfair=["C1", "C9"]))  # C9 is not in the rubric: ignored
    assert s["dropped"]["run/s1-m0001"]["criteria"] == ["C1", "C2"]
    task = json.loads((t / "task.json").read_text())
    assert [c["id"] for c in task["rubric"]] == ["C3"] and task["difficulty"][0]["passes"] == 2


def test_a_second_drop_remembers_the_first(tmp_path):
    t = _task(tmp_path)
    gates = json.loads((t / "gates.json").read_text())
    gates["gates"][0]["details"]["difficulty"] = [{"model": "q", "attempts": 2, "passes": 0, "pass_rate": 0.0}]
    (t / "gates.json").write_text(json.dumps(gates))
    assert relabel(t, ["C2"], "first")[1][0]["passes"] == 1
    assert relabel(t, ["C1"], "second")[1][0]["passes"] == 2


def test_always_failed_skips_criteria_already_dropped(tmp_path):
    t = _task(tmp_path)
    (t / "rubric.json").write_text(json.dumps({"criteria": [{"id": "C1"}]}))  # C2 dropped after labelling
    stub = Stub()
    audit_main(["unused.toml", str(tmp_path / "out"), str(tmp_path / "run")], client=stub)
    assert stub.seen[0][1]["always_failed"] == []


def test_a_safeguards_refusal_skips_that_task_and_is_cached(tmp_path):
    from ltg.models import ModelError

    class Refuses(Stub):
        def complete(self, role, system, user):
            self.seen.append(role)
            raise ModelError("referee: ResultError: API Error: Opus's safeguards flagged this message")

    _task(tmp_path)
    stub = Refuses()
    args = ["unused.toml", str(tmp_path / "out"), str(tmp_path / "run"), "--drop"]
    s = audit_main(args, client=stub)
    assert s["refused"] == ["run/s1-m0001"] and s["dropped"] == {} and s["clean"] == 0
    audit_main(args, client=stub)
    assert len(stub.seen) == 1  # cached: not asked again


@pytest.mark.parametrize("broken, calls", [(1, 9), (9, 5)])
def test_a_failed_call_does_not_stop_the_other_tasks_but_many_do(tmp_path, broken, calls):
    """2026-12-26: one reply NRP cut off ended a run of 20 tasks after 8."""
    import shutil

    from ltg.models import ModelError

    class Flaky(Stub):
        def complete(self, role, system, user):
            self.n = getattr(self, "n", 0) + 1
            if self.n <= broken:
                raise ModelError("referee: ConnectionError: stream ended before a finish_reason")
            return super().complete(role, system, user)

    t = _task(tmp_path)
    for i in range(2, 10):
        shutil.copytree(t, t.parent / f"s1-m000{i}")
    stub = Flaky(unfair=["C1"])
    rubrics = [p.read_text() for p in sorted(t.parent.glob("*/rubric.json"))]
    with pytest.raises(ModelError):  # still a failure for `ltg batch`, which waits and reruns
        audit_main(["unused.toml", str(tmp_path / "out"), str(tmp_path / "run"), "--drop", "--workers", "1"], client=stub)
    assert stub.n == calls and len(list((tmp_path / "out").rglob("s1-*.json"))) == calls - min(broken, calls)
    assert [p.read_text() for p in sorted(t.parent.glob("*/rubric.json"))] == rubrics  # no drop on part of the verdicts


def test_drop_leaves_a_task_still_waiting_for_labels_untouched(tmp_path):
    """2026-12-22: a label run hit the usage limit, and the referee cut rubric.json before failing on the missing label."""
    t = _task(tmp_path)
    (t / "task.json").write_text(json.dumps({"rubric": [{"id": "C1"}, {"id": "C2"}], "label_pending": True}))
    before = {p: p.read_text() for p in t.rglob("*") if p.is_file()}
    stub = Stub(unfair=["C1"])
    s = audit_main(["unused.toml", str(tmp_path / "out"), str(tmp_path / "run"), "--drop"], client=stub)
    assert s["tasks"] == 0 and stub.seen == []  # no call, so no verdict without memos is cached
    with pytest.raises(SystemExit):
        relabel(t, ["C1"], "by hand")
    assert {p: p.read_text() for p in t.rglob("*") if p.is_file()} == before


def test_original_shows_the_rubric_before_any_drop(tmp_path):
    t = _task(tmp_path)
    (t / "rubric.original.json").write_text((t / "rubric.json").read_text())
    (t / "rubric.json").write_text(json.dumps({"criteria": [{"id": "C1"}]}))
    now, before = Stub(), Stub()
    audit_main(["unused.toml", str(tmp_path / "a"), str(tmp_path / "run")], client=now)
    audit_main(["unused.toml", str(tmp_path / "b"), str(tmp_path / "run"), "--original"], client=before)
    assert [c["id"] for c in now.seen[0][1]["rubric"]] == ["C1"] and now.seen[0][1]["always_failed"] == []
    assert [c["id"] for c in before.seen[0][1]["rubric"]] == ["C1", "C2"] and before.seen[0][1]["always_failed"] == ["C2"]
    with pytest.raises(SystemExit):
        audit_main(["unused.toml", str(tmp_path / "b"), str(tmp_path / "run"), "--original", "--drop"], client=before)
