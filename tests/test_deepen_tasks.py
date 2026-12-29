import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import deepen_tasks  # noqa: E402


class Stub:
    """Gold carries D1 only; the flawed answer omits I1."""

    def complete(self, role, system, user, **_):
        if role == "rubric_writer":
            return json.dumps({"criteria": [{"text": "states the cap", "source": "F1"}, {"text": "not in gold", "source": "I1"},
                                            {"text": "bad source", "source": "X9"}]})
        if role == "referee":
            return json.dumps({"verdicts": [{"id": "D1", "verdict": "must"}, {"id": "D2", "verdict": "optional"}]})
        if role == "answer_writer":
            return "FLAWED" if '"omit_issue"' in user else "GOLD"
        payload = json.loads(user[user.index("{"):user.rindex("}") + 1])
        r = payload["response"]
        ok = {"C1": r == "GOLD", "D1": r in ("GOLD", "FLAWED"), "D2": False}
        return json.dumps({"results": [{"id": c["id"], "pass": ok[c["id"]], "reason": "r"} for c in payload["criteria"]]})


def test_deepen_drops_details_gold_fails_and_keeps_task_files(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "solver").mkdir()
    (tmp_path / "docs" / "a.md").write_text("doc")
    (tmp_path / "solver" / "attempt_1.md").write_text("memo")
    (tmp_path / "instruction.md").write_text("review")
    (tmp_path / "ledger.json").write_text(json.dumps({"issues": [{"id": "I1"}], "facts": [{"id": "F1"}]}))
    rubric = {"criteria": [{"id": "C1", "text": "finds it", "kind": "issue", "source": "I1", "hints": []}]}
    (tmp_path / "rubric.json").write_text(json.dumps(rubric))
    (tmp_path / "answers.json").write_text(json.dumps({"gold": "g", "flawed": "f", "flawed_omits": ["I1"]}))

    r = deepen_tasks.deepen(Stub(), tmp_path)

    assert r["ok"] and r["criteria"] == 2 and list(r["details_dropped"]) == ["D2"]
    assert r["solver_failed"] == {"attempt_1": ["C1", "D1"]}
    assert json.loads((tmp_path / "rubric.json").read_text()) == rubric
    assert (tmp_path / "instruction.deep.md").read_text().startswith("review\n\nBe complete.")

    for f in ("deep.json", "rubric.deep.json"):
        (tmp_path / f).unlink()
    r = deepen_tasks.deepen(Stub(), tmp_path, referee=Stub())
    assert list(r["referee_dropped"]) == ["D2"] and not r["details_dropped"] and r["criteria"] == 2
    assert [c["id"] for c in json.loads((tmp_path / "rubric.deep.json").read_text())["criteria"]] == ["C1", "D1"]
