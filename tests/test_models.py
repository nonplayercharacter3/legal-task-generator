import json

import pytest

from ltg.models import ModelError, call_json, call_text, parse_json


@pytest.mark.parametrize(
    "text",
    [
        '{"a": 1}',
        'Sure! Here it is:\n```json\n{"a": 1}\n```',
        'Result: {"a": 1} hope that helps',
        '{"a": 1, "s": "brace } inside a string"}',
    ],
)
def test_parse_json_tolerates_wrapping(text):
    assert parse_json(text)["a"] == 1


def test_parse_json_rejects_garbage():
    with pytest.raises(ValueError):
        parse_json("no json here")


class Flaky:
    def __init__(self, outputs):
        self.outputs = list(outputs)
        self.prompts = []

    def complete(self, role, system, user):
        self.prompts.append(user)
        return self.outputs.pop(0)


def test_call_json_retries_once_with_reminder():
    client = Flaky(["oops not json", '{"ok": true}'])
    assert call_json(client, "x", "sys", "user") == {"ok": True}
    assert "ONLY the JSON object" in client.prompts[1]


def test_call_json_gives_up():
    with pytest.raises(ModelError):
        call_json(Flaky(["bad", "still bad"]), "x", "sys", "user")


@pytest.mark.parametrize("raw", ["# Memo\n\nBody with \"quotes\" and {braces}", "```markdown\n# Memo\n\nBody with \"quotes\" and {braces}\n```"])
def test_call_text_returns_raw_markdown(raw):
    assert call_text(Flaky([raw]), "drafter", "sys", "user") == '# Memo\n\nBody with "quotes" and {braces}'


def test_call_text_rejects_empty_output():
    with pytest.raises(ModelError):
        call_text(Flaky(["  "]), "drafter", "sys", "user")


def test_cuts_after_finds_each_text_in_order():
    from ltg.models import cuts_after, render_input

    docs = ['First "quoted"\ndocument', "Second document"]
    user = render_input({"documents": [{"content": d} for d in docs], "write": "gold"})
    cuts = cuts_after(user, docs)
    assert [user[:c].endswith(json.dumps(d)) for c, d in zip(cuts, docs)] == [True, True]
    assert cuts_after(user, ["not there"]) == []


def test_cuts_reach_only_a_client_that_caches():
    from ltg.models import RoleRouter, CallLog

    class Plain:
        def complete(self, role, system, user):
            return "plain"

    class Caching(Plain):
        def complete_cached(self, role, system, user, cuts):
            return f"cached {cuts}"

    assert call_text(Plain(), "drafter", "s", "user text", cuts=[4]) == "plain"
    assert call_text(Caching(), "drafter", "s", "user text", cuts=[4]) == "cached [4]"
    assert call_text(Caching(), "drafter", "s", "user text") == "plain"  # no cuts: the ordinary call
    router = RoleRouter(Caching(), {"solver": Plain()}, CallLog())
    assert call_text(router, "drafter", "s", "user text", cuts=[4]) == "cached [4]"
    assert call_text(router, "solver", "s", "user text", cuts=[4]) == "plain"


def test_claude_client_splits_the_prompt_at_the_cuts(monkeypatch):
    import asyncio, sys, types
    from ltg.models import ClaudeAgentClient

    seen = []

    class Result:
        is_error, usage, result, subtype = False, {"input_tokens": 1, "output_tokens": 1}, "ok", ""

    async def query(prompt, options):
        seen.append(prompt if isinstance(prompt, str) else [m async for m in prompt])
        yield Result()

    fake = types.SimpleNamespace(query=query, ClaudeAgentOptions=lambda **k: k, AssistantMessage=type("A", (), {}),
                                 ResultMessage=Result, TextBlock=type("T", (), {}))
    monkeypatch.setitem(sys.modules, "claude_agent_sdk", fake)
    c = ClaudeAgentClient("opus")
    assert c.complete("judge", "s", "abcdef") == "ok" and seen[-1] == "abcdef"
    assert c.complete_cached("judge", "s", "abcdef", [0, 2, 4, 6]) == "ok"
    blocks = seen[-1][0]["message"]["content"]
    assert "".join(b["text"] for b in blocks) == "abcdef"  # the model sees the same text
    assert [b["text"] for b in blocks] == ["ab", "cd", "ef"]
    assert ["cache_control" in b for b in blocks] == [False, True, False]
