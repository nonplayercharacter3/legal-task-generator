"""Model clients.

Every stage talks to a model through `ModelClient.complete(role, system, user)`.
The role name lets the config route different stages to different models
(for example a strong model as the solver and a cheaper one as the drafter).

Three backends:
  * FakeModel (ltg.fake): deterministic, offline, used for tests and demos.
  * OpenAICompatClient: any OpenAI-compatible /chat/completions endpoint
    (vLLM, Ollama, OpenAI, or a provider's OpenAI-compatible endpoint).
  * ClaudeAgentClient: Claude through the Claude Agent SDK, on the logged-in Claude Code account.
"""

from __future__ import annotations

import asyncio
import http.client
import json
import os
import re
import tempfile
import threading
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass, field
from typing import Any, Protocol

INPUT_OPEN, INPUT_CLOSE = "<input>", "</input>"
_THINK = re.compile(r"<think>.*?</think>", re.S)  # reasoning models served without a reasoning parser


class ModelClient(Protocol):
    def complete(self, role: str, system: str, user: str) -> str: ...


@dataclass
class CallRecord:
    role: str
    model: str
    seconds: float
    input_tokens: int | None = None
    output_tokens: int | None = None
    cached_tokens: int | None = None  # the part of input_tokens read from the prompt cache (Claude backend)
    ok: bool = True
    error: str | None = None


@dataclass
class CallLog:
    records: list[CallRecord] = field(default_factory=list)
    path: str | None = None  # set by stream_to: each record is also appended there as its call ends
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False, compare=False)

    def add(self, rec: CallRecord) -> None:
        with self._lock:  # matters run in threads and share one log
            self.records.append(rec)
            if self.path:
                with open(self.path, "a", encoding="utf-8") as f:
                    f.write(json.dumps(asdict(rec)) + "\n")

    def stream_to(self, path: str) -> None:
        """Start `path` empty and append every later call to it, so a killed run keeps its log."""
        with self._lock:
            open(path, "w", encoding="utf-8").close()
            self.path = path

    def by_role(self) -> dict[str, dict[str, int]]:
        out: dict[str, dict[str, int]] = {}
        for r in self.records:
            s = out.setdefault(r.role, {"calls": 0, "input_tokens": 0, "output_tokens": 0, "errors": 0})
            s["calls"] += 1
            s["input_tokens"] += r.input_tokens or 0
            s["output_tokens"] += r.output_tokens or 0
            s["errors"] += 0 if r.ok else 1
        return out


class ModelError(RuntimeError):
    pass


def _server_wait(headers) -> float | None:
    """Seconds a rate-limited server asks us to wait (Retry-After, or NRP's x-ratelimit-reset), capped at 2 minutes."""
    for name in ("Retry-After", "x-ratelimit-reset"):
        value = headers.get(name) if headers else None
        try:
            return min(max(float(value), 1.0), 120.0)
        except (TypeError, ValueError):
            continue
    return None


class OpenAICompatClient:
    """Minimal OpenAI-compatible chat client with no third-party dependencies."""

    def __init__(
        self,
        base_url: str,
        default_model: str,
        api_key_env: str | None = None,
        models: dict[str, str] | None = None,
        temperature: float = 0.7,
        max_tokens: int = 8000,
        timeout: float = 600,
        max_retries: int = 3,
        timeout_retries: int = 1,
        extra_body: dict[str, Any] | None = None,
        stream: bool = False,
        max_seconds: float = 3600,
        log: CallLog | None = None,
    ) -> None:
        self.url = base_url.rstrip("/") + "/chat/completions"
        self.default_model = default_model
        self.models = models or {}
        self.api_key = os.environ.get(api_key_env, "") if api_key_env else ""
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout
        self.max_retries = max_retries
        self.timeout_retries = timeout_retries  # a read timeout is retried at most this often, within max_retries
        self.extra_body = extra_body or {}  # server-specific fields, e.g. reasoning_effort on NRP
        # Streaming: `timeout` bounds the silence between chunks, so a slow but working server is not cut off;
        # max_seconds bounds the whole call (checked as each chunk arrives).
        self.stream = stream
        self.max_seconds = max_seconds
        self.log = log if log is not None else CallLog()

    def model_for(self, role: str) -> str:
        return self.models.get(role, self.default_model)

    def complete(self, role: str, system: str, user: str) -> str:
        model = self.model_for(role)
        body = json.dumps(
            {
                "model": model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                "temperature": self.temperature,
                "max_tokens": self.max_tokens,
                **({"stream": True, "stream_options": {"include_usage": True}} if self.stream else {}),
                **self.extra_body,
            }
        ).encode()
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        last_err, timeouts = "", 0
        for attempt in range(self.max_retries + 1):
            t0 = time.time()
            try:
                req = urllib.request.Request(self.url, data=body, headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    content, finish, usage = self._read(resp, t0)
                self.log.add(
                    CallRecord(
                        role=role,
                        model=model,
                        seconds=round(time.time() - t0, 2),
                        input_tokens=usage.get("prompt_tokens"),
                        output_tokens=usage.get("completion_tokens"),
                    )
                )
                if finish == "length":  # a cut-off document must not pass as complete
                    raise ModelError(f"{role}: output truncated at max_tokens={self.max_tokens}")
                return _THINK.sub("", content).strip()
            except urllib.error.HTTPError as e:
                text = e.read()[:300]
                last_err = f"HTTP {e.code}: {text!r}"
                # NRP's gateway now and then answers a good key with a bare 403 (round 10); a real refusal has a body
                retryable = e.code == 429 or e.code >= 500 or (e.code == 403 and not text.strip())
                wait = _server_wait(e.headers) if e.code == 429 else None
            except (OSError, http.client.HTTPException, KeyError, json.JSONDecodeError) as e:
                # OSError covers timeouts, refused and dropped connections (ConnectionResetError, RemoteDisconnected)
                last_err = f"{type(e).__name__}: {e}"
                retryable, wait = not isinstance(e, KeyError), None
                # A server that went silent until the timeout (round 28: a qwen3-small memo on NRP) mostly stays
                # silent, and each retry costs a whole `timeout`; rate limits, 5xx and dropped connections do not.
                # A reply cut after longer than that costs as much (2026-12-24: NRP cut memos at 1,200 s, 3 in a row).
                late = time.time() - t0 > self.timeout
                if late or isinstance(e, TimeoutError) or isinstance(getattr(e, "reason", None), TimeoutError):
                    timeouts += 1
                    retryable = timeouts <= self.timeout_retries
            self.log.add(CallRecord(role=role, model=model, seconds=round(time.time() - t0, 2), ok=False, error=last_err))
            if not retryable or attempt == self.max_retries:
                break
            time.sleep(wait if wait is not None else min(2**attempt * 2, 30))
        raise ModelError(f"{role}: {last_err}")

    def _read(self, resp, t0: float) -> tuple[str, str | None, dict]:
        """The reply's text, finish_reason and usage, from one JSON body or from a server-sent event stream."""
        if not (self.stream and "text/event-stream" in (resp.headers.get("Content-Type") or "")):
            data = json.loads(resp.read())
            choice = data["choices"][0]
            return choice["message"]["content"] or "", choice.get("finish_reason"), data.get("usage") or {}
        parts, finish, usage = [], None, {}
        for line in resp:  # each line waits at most `timeout` (the socket timeout), however long the whole reply
            if time.time() - t0 > self.max_seconds:  # a TimeoutError, so it counts against timeout_retries
                raise TimeoutError(f"reply still streaming after max_seconds={self.max_seconds}")
            line = line.strip()
            if not line.startswith(b"data:"):
                continue  # blank separators and ": keep-alive" comments
            payload = line[5:].strip()
            if payload == b"[DONE]":
                break
            event = json.loads(payload)
            if "error" in event:
                raise ConnectionError(f"error event in stream: {str(event['error'])[:300]}")
            usage = event.get("usage") or usage  # the last event when include_usage is honoured
            for choice in event.get("choices") or []:
                parts.append((choice.get("delta") or {}).get("content") or "")
                finish = choice.get("finish_reason") or finish
        if finish is None:  # the connection closed mid-reply
            raise ConnectionError("stream ended before a finish_reason")
        return "".join(parts), finish, usage


class RoleRouter:
    """Sends each role to its own client (e.g. the solver to a local open model), every other role to the default.
    All clients share one call log, so the report still counts every call."""

    def __init__(self, default: ModelClient, routes: dict[str, ModelClient], log: CallLog) -> None:
        self.default, self.routes, self.log = default, routes, log

    def complete(self, role: str, system: str, user: str) -> str:
        return self.routes.get(role, self.default).complete(role, system, user)

    def complete_cached(self, role: str, system: str, user: str, cuts: list[int]) -> str:
        return _complete(self.routes.get(role, self.default), role, system, user, cuts)

    def model_for(self, role: str) -> str:
        m = getattr(self.routes.get(role, self.default), "model_for", None)
        return m(role) if m else ""


class ClaudeAgentClient:
    """Claude through the Claude Agent SDK (`pip install claude-agent-sdk`), using the logged-in Claude Code account.

    Each call is one plain completion. No built-in tools, no settings, skills, memory or MCP servers from this
    machine, and an empty working directory: a role sees only the system prompt and payload its stage gives it,
    and the solver cannot open the run folder where the answer keys live.
    """

    def __init__(
        self, default_model: str, models: dict[str, str] | None = None, log: CallLog | None = None, max_seconds: float = 3600
    ) -> None:
        try:
            import claude_agent_sdk
        except ImportError as e:
            raise ModelError("backend.kind = 'claude_sdk' needs the Agent SDK: pip install claude-agent-sdk") from e
        self.sdk = claude_agent_sdk
        self.default_model = default_model
        self.models = models or {}
        self.log = log if log is not None else CallLog()
        # Ceiling on one call. Round 66 (2026-11-26): with the network gone, SDK calls hung 5 and 12 hours before failing.
        self.max_seconds = max_seconds
        self.cwd = tempfile.mkdtemp(prefix="ltg-claude-")  # empty on purpose

    def model_for(self, role: str) -> str:
        return self.models.get(role, self.default_model)

    def complete(self, role: str, system: str, user: str) -> str:
        return self.complete_cached(role, system, user, [])

    def complete_cached(self, role: str, system: str, user: str, cuts: list[int]) -> str:
        """As `complete`, with `user` sent as several text blocks split at `cuts` and a cache breakpoint on the last
        one before the final cut: a later call whose prompt starts with the same text up to any cut reads that part
        from the prompt cache (measured 2026-12-23: 58.8k of 59.2k tokens read on the second call). The model sees
        the same text either way."""
        sdk, model = self.sdk, self.model_for(role)
        prompt: Any = user
        parts = [user[a:b] for a, b in zip([0, *cuts], [*cuts, len(user)]) if a < b]
        if len(parts) > 1:
            blocks = [{"type": "text", "text": t} for t in parts]
            # 1h, as Claude Code's own breakpoints: a shorter ttl after a longer one is refused
            blocks[-2]["cache_control"] = {"type": "ephemeral", "ttl": "1h"}

            async def prompt_stream():
                yield {"type": "user", "message": {"role": "user", "content": blocks}, "parent_tool_use_id": None, "session_id": "ltg"}

            prompt = prompt_stream()
        options = sdk.ClaudeAgentOptions(
            system_prompt=system,  # a string replaces Claude Code's own system prompt
            model=model,
            tools=[],
            setting_sources=[],
            strict_mcp_config=True,
            max_turns=1,
            cwd=self.cwd,
        )

        async def run():
            texts, stop, result = [], None, None
            async for m in sdk.query(prompt=prompt, options=options):
                if isinstance(m, sdk.AssistantMessage):
                    texts += [b.text for b in m.content if isinstance(b, sdk.TextBlock)]
                    stop = m.stop_reason or stop
                elif isinstance(m, sdk.ResultMessage):
                    result = m
            return "".join(texts), stop, result

        t0 = time.time()
        try:
            # one event loop per call, so threads can share the client
            text, stop, result = asyncio.run(asyncio.wait_for(run(), self.max_seconds))
            if result is None or result.is_error:
                raise ModelError(f"{role}: Claude returned an error ({getattr(result, 'subtype', 'no result')})")
            if stop == "max_tokens":  # a cut-off document must not pass as complete
                raise ModelError(f"{role}: output truncated at the model's output limit")
        except Exception as e:
            self.log.add(CallRecord(role=role, model=model, seconds=round(time.time() - t0, 2), ok=False, error=str(e)[:300]))
            raise e if isinstance(e, ModelError) else ModelError(f"{role}: {type(e).__name__}: {e}") from e
        usage = result.usage or {}
        self.log.add(
            CallRecord(
                role=role,
                model=model,
                seconds=round(time.time() - t0, 2),
                input_tokens=sum(usage.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")),
                output_tokens=usage.get("output_tokens"),
                cached_tokens=usage.get("cache_read_input_tokens"),
            )
        )
        return _THINK.sub("", result.result or text).strip()


# ---------------------------------------------------------------- helpers


def render_input(payload: dict[str, Any]) -> str:
    """Wrap a stage's structured input so prompts and the fake model see the same thing."""
    return f"{INPUT_OPEN}\n{json.dumps(payload, indent=2, ensure_ascii=False)}\n{INPUT_CLOSE}"


def extract_input(user: str) -> dict[str, Any]:
    start = user.index(INPUT_OPEN) + len(INPUT_OPEN)
    end = user.index(INPUT_CLOSE, start)
    return json.loads(user[start:end])


_FENCE = re.compile(r"```(?:json)?\s*(.*?)```", re.S)


def parse_json(text: str) -> Any:
    """Parse a JSON object from model output, tolerating code fences and stray prose."""
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    m = _FENCE.search(text)
    if m:
        try:
            return json.loads(m.group(1))
        except json.JSONDecodeError:
            pass
    start = text.find("{")
    if start == -1:
        raise ValueError("no JSON object in model output")
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(text[start : i + 1])
    raise ValueError("unbalanced JSON object in model output")


_WHOLE_FENCE = re.compile(r"^```[\w-]*\n(.*)\n```$", re.S)


def cuts_after(user: str, texts: list[str]) -> list[int]:
    """Offsets in a rendered input just after each of `texts` (payload string values, in the order they appear):
    where sibling calls that share the text up to there may split the prompt for the cache."""
    cuts, pos = [], 0
    for t in texts:
        enc = json.dumps(t, ensure_ascii=False)
        i = user.find(enc, pos)
        if i < 0:
            break
        pos = i + len(enc)
        cuts.append(pos)
    return cuts


def _complete(client: ModelClient, role: str, system: str, user: str, cuts: list[int] | None) -> str:
    cached = getattr(client, "complete_cached", None) if cuts else None
    return cached(role, system, user, cuts) if cached else client.complete(role, system, user)


def call_text(client: ModelClient, role: str, system: str, user: str, cuts: list[int] | None = None) -> str:
    """Call a model for long free text (a document or memo). Raw text, not a JSON string, so escaping can't break."""
    out = _complete(client, role, system, user, cuts).strip()
    m = _WHOLE_FENCE.match(out)
    out = (m.group(1) if m else out).strip()
    if not out:
        raise ModelError(f"{role}: empty output")
    return out


def call_json(client: ModelClient, role: str, system: str, user: str, retries: int = 1, cuts: list[int] | None = None) -> dict[str, Any]:
    """Call a model and parse a JSON object, retrying once with a reminder on bad output."""
    prompt = user
    last = ""
    for _ in range(retries + 1):
        out = _complete(client, role, system, prompt, cuts)
        try:
            obj = parse_json(out)
            if isinstance(obj, dict):
                return obj
            last = "output was JSON but not an object"
        except (ValueError, json.JSONDecodeError) as e:
            last = str(e)
        prompt = user + "\n\nYour previous reply was not a valid JSON object. Reply with ONLY the JSON object."
    raise ModelError(f"{role}: could not parse JSON ({last})")
