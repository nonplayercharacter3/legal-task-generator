import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import deepen_tasks  # noqa: E402


class Stub:
    """Gold carries D1 only; the flawed answer omits I1."""
    words = 1000

    def complete(self, role, system, user, **_):
        if role == "rubric_writer":
            return json.dumps({"criteria": [{"text": "states the cap", "source": "F1"}, {"text": "not in gold", "source": "I1"},
                                            {"text": "bad source", "source": "X9"}]})
        if role == "referee":
            return json.dumps({"verdicts": [{"id": "D1", "verdict": "must"}, {"id": "D2", "verdict": "optional"}]})
        if role == "answer_writer":
            return " ".join(["FLAWED" if '"omit_issue"' in user else "GOLD"] * self.words)
        payload = json.loads(user[user.index("{"):user.rindex("}") + 1])
        r = payload["response"].split()[0]
        ok = {"C1": r == "GOLD", "D1": r in ("GOLD", "FLAWED"), "D2": False}
        return json.dumps({"results": [{"id": c["id"], "pass": ok[c["id"]], "reason": "r"} for c in payload["criteria"]]})


def make_task(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "solver").mkdir()
    (tmp_path / "docs" / "a.md").write_text("doc")
    (tmp_path / "solver" / "attempt_1.md").write_text("memo")
    (tmp_path / "instruction.md").write_text("review")
    (tmp_path / "ledger.json").write_text(json.dumps({"issues": [{"id": "I1"}], "facts": [{"id": "F1"}]}))
    rubric = {"criteria": [{"id": "C1", "text": "finds it", "kind": "issue", "source": "I1", "hints": []}]}
    (tmp_path / "rubric.json").write_text(json.dumps(rubric))
    (tmp_path / "answers.json").write_text(json.dumps({"gold": "g", "flawed": "f", "flawed_omits": ["I1"]}))
    return rubric


def test_deepen_stores_nothing_for_a_refused_answer(tmp_path):
    make_task(tmp_path)
    stub = Stub()
    stub.words = 47
    with pytest.raises(ValueError, match="only 47 words"):
        deepen_tasks.deepen(stub, tmp_path)
    assert not list(tmp_path.glob("*deep*"))


def test_deepen_drops_details_gold_fails_and_keeps_task_files(tmp_path):
    rubric = make_task(tmp_path)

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


def test_deepen_drops_a_detail_that_hangs_on_the_omitted_issue(tmp_path):
    make_task(tmp_path)

    class Tied(Stub):
        def complete(self, role, system, user, **kw):
            out = super().complete(role, system, user, **kw)
            if role == "judge" and '"response": "FLAWED' in user:
                out = json.dumps({"results": [{**x, "pass": False} for x in json.loads(out)["results"]]})
            return out

    r = deepen_tasks.deepen(Tied(), tmp_path)
    assert r["ok"] and list(r["details_tied_to_omitted_issue"]) == ["D1"] and r["criteria"] == 1
    assert [c["id"] for c in json.loads((tmp_path / "rubric.deep.json").read_text())["criteria"]] == ["C1"]


def test_deepen_rewrites_an_answer_that_uses_answer_key_words(tmp_path):
    make_task(tmp_path)
    ledger = json.loads((tmp_path / "ledger.json").read_text())
    (tmp_path / "ledger.json").write_text(json.dumps({**ledger, "documents": [{"id": "D1", "distractor": True}]}))

    class Leaky(Stub):
        leaks = 1

        def complete(self, role, system, user, **kw):
            out = super().complete(role, system, user, **kw)
            if role == "answer_writer":
                assert '"distractor"' not in user
                self.leaks -= 1
                return out + (" The NDA is a distractor." if self.leaks >= 0 else " Seed planted in spring.")
            return out

    assert deepen_tasks.deepen(Leaky(), tmp_path)["ok"]
    assert "distractor" not in (tmp_path / "answers.deep.json").read_text()

    for f in tmp_path.glob("*deep*"):
        f.unlink()
    always = Leaky()
    always.leaks = 99
    with pytest.raises(ValueError, match="answer-key words"):
        deepen_tasks.deepen(always, tmp_path)
    assert not list(tmp_path.glob("*deep*"))


def test_deepen_waits_out_a_usage_limit(tmp_path, monkeypatch):
    make_task(tmp_path)
    waits = []
    monkeypatch.setattr(deepen_tasks.time, "sleep", waits.append)
    monkeypatch.setattr(deepen_tasks, "load_config", lambda _: None)

    class Limited(Stub):
        def complete(self, *a, **kw):
            if not waits:
                raise RuntimeError("You've hit your session limit")
            return super().complete(*a, **kw)

    (r,) = deepen_tasks.main(["cfg", str(tmp_path)], client=Limited())
    assert waits == [600, 600, 600] and r["ok"]


def test_deepen_limit_wait_ends_by_the_wall_clock(tmp_path, monkeypatch):
    make_task(tmp_path)
    clock, waits = [0.0], []

    def sleep(s):  # the laptop sleeps two hours inside the first wait
        waits.append(s)
        clock[0] += s + 7200

    monkeypatch.setattr(deepen_tasks.time, "time", lambda: clock[0])
    monkeypatch.setattr(deepen_tasks.time, "sleep", sleep)
    monkeypatch.setattr(deepen_tasks, "load_config", lambda _: None)

    class Limited(Stub):
        def complete(self, *a, **kw):
            if not waits:
                raise RuntimeError("You've hit your session limit")
            return super().complete(*a, **kw)

    (r,) = deepen_tasks.main(["cfg", str(tmp_path)], client=Limited())
    assert waits == [600] and r["ok"]
