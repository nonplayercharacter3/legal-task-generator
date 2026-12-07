"""Run configuration, loaded from TOML. Every field has a default, so an empty file works."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field, fields, replace
from typing import Any

from .models import CallLog, ClaudeAgentClient, ModelClient, OpenAICompatClient, RoleRouter


@dataclass
class RunCfg:
    n_matters: int = 5
    seed: int = 7
    out_dir: str = "runs/demo"
    concurrency: int = 4  # matters in flight at once; each matter's own calls stay in order


@dataclass
class BackendCfg:
    kind: str = "fake"  # "fake" | "openai_compat" | "claude_sdk"
    base_url: str = "http://localhost:8000/v1"
    api_key_env: str = "LTG_API_KEY"
    default_model: str = ""
    models: dict[str, str] = field(default_factory=dict)  # per-role model overrides on this backend
    # Per-role backends, e.g. Opus writing through the SDK while an open model on a vLLM or NRP endpoint solves:
    #   [backend.roles.solver]  kind = "openai_compat", base_url = "...", model = "...", api_key_env = "..."
    roles: dict[str, dict[str, Any]] = field(default_factory=dict)
    temperature: float = 0.7
    max_tokens: int = 8000
    timeout: float = 600
    max_retries: int = 3  # HTTP backends: retries after rate limits, server errors and dropped connections
    timeout_retries: int = 1  # HTTP backends: of those, retries after a read timeout (each costs a whole `timeout`)
    extra_body: dict[str, Any] = field(default_factory=dict)  # openai_compat: added to each request, e.g. reasoning_effort
    stream: bool = False  # openai_compat: stream the reply, so `timeout` is the longest silence between chunks
    max_seconds: float = 3600  # ceiling on one call: claude_sdk always, openai_compat with stream (however steadily it streams)


@dataclass
class FakeCfg:
    solver_skill: float = 0.85
    fault: str = ""
    fault_rate: float = 0.0


@dataclass
class SpecCfg:
    practice_areas: list[str] = field(default_factory=lambda: ["commercial_contracts", "mergers_acquisitions"])
    jurisdictions: list[str] = field(default_factory=lambda: ["Delaware", "New York"])
    work_types: list[str] = field(default_factory=lambda: ["issue_spotting_memo"])
    n_documents: list[int] = field(default_factory=lambda: [3, 5])  # inclusive range
    n_issues: list[int] = field(default_factory=lambda: [3, 5])
    min_distractors: int = 1  # distractor documents per matter (when it has 3 or more documents)
    cross_document_share: float = 0.0  # share of issues (rounded up) that need two documents read together
    # Word ranges the drafter is asked for: the main agreement (the first document) and every other document.
    # Empty: the drafter prompt's own "realistic length" (v1 and v2 folders ran a median 15,750 words; LAB 33k+).
    main_words: list[int] = field(default_factory=list)
    support_words: list[int] = field(default_factory=list)
    # [lo, hi] negative criteria the rubric writer is asked for; empty: the prompt's own 1 to 2. v4 asks for more, to
    # grow the checklist toward LAB's with items that punish only a wrong conclusion.
    negative_criteria: list[int] = field(default_factory=list)
    # false: format criteria never require an addressee. In LAB's harness Qwen often addressed the memo to the client,
    # and "addressed to the supervising partner" was all 11 of v4's failed format criteria there (v5).
    format_addressee: bool = True


@dataclass
class InstructionCfg:
    name_files: bool = True  # false: the instruction says "the folder", never a file name
    max_words: int = 0  # 0 = no limit


@dataclass
class GatesCfg:
    solver_attempts: int = 3
    # Roles that label difficulty, each making solver_attempts attempts; the first is the default solver. Route each
    # to its own model with [backend.roles.<name>] or [backend.models]; a task's difficulty is stored per model.
    solver_models: list[str] = field(default_factory=lambda: ["solver"])
    solver_max_steps: int = 20  # tool calls per attempt before the solver must write its answer
    solver_page_chars: int = 6000  # read_file page size (~1,000 words)
    probe_without_documents: bool = True
    # "inline" runs solver_check in `ltg run`; "defer" skips it there (no solver calls) and accepts a task that passed
    # every other gate with `label_pending: true`, for `ltg label` to label later, when the solver model is available.
    solver_check: str = "inline"
    judge_hints: bool = True  # send rubric hints to the judge (and export them); off to measure leniency
    verifier_sees_terms: bool = False  # terms are checked verbatim in code; the verifier judges blind
    # Issue criteria that demand a harm or remedy the expected finding does not name: "warn" records them in gates.json
    # and the report and never rejects (default since round 13, which lost 2 of 3 sound tasks to false flags);
    # "repair" sends the rubric back to its writer once and rejects at rubric_trace only if that fails; "off" skips.
    check_bundling: str = "warn"
    decontam_ngram: int = 8
    decontam_threshold: float = 0.5
    decontam_bloom_bits: int = 2**27
    reference_dirs: list[str] = field(default_factory=list)
    decontam_cache_dir: str = "runs/.decontam_cache"  # saved reference index, reused while the files are unchanged
    decontam_group_depth: int = 0  # >0: wording shared by 2+ benchmark tasks is not a match (3 for LAB's layout)

    def __post_init__(self) -> None:
        if self.check_bundling not in ("repair", "warn", "off"):
            raise ValueError(f"gates.check_bundling must be \"repair\", \"warn\" or \"off\", not {self.check_bundling!r}")
        if self.solver_check not in ("inline", "defer"):
            raise ValueError(f"gates.solver_check must be \"inline\" or \"defer\", not {self.solver_check!r}")


@dataclass
class SplitsCfg:
    ratios: dict[str, float] = field(default_factory=lambda: {"train": 0.8, "dev": 0.1, "test": 0.1})
    salt: str = "ltg-v0"


@dataclass
class SourcesCfg:
    precedent_dirs: list[str] = field(default_factory=list)  # empty = bundled synthetic samples
    precedents_per_matter: int = 1
    precedent_chars: int = 6000


@dataclass
class Config:
    run: RunCfg = field(default_factory=RunCfg)
    backend: BackendCfg = field(default_factory=BackendCfg)
    fake: FakeCfg = field(default_factory=FakeCfg)
    spec: SpecCfg = field(default_factory=SpecCfg)
    instruction: InstructionCfg = field(default_factory=InstructionCfg)
    gates: GatesCfg = field(default_factory=GatesCfg)
    splits: SplitsCfg = field(default_factory=SplitsCfg)
    sources: SourcesCfg = field(default_factory=SourcesCfg)


def _fill(cls, data: dict[str, Any]):
    known = {f.name for f in fields(cls)}
    unknown = set(data) - known
    if unknown:
        raise ValueError(f"unknown {cls.__name__} keys: {sorted(unknown)}")
    return cls(**data)


def load_config(path: str | None = None, overrides: dict[str, dict[str, Any]] | None = None) -> Config:
    raw: dict[str, Any] = {}
    if path:
        with open(path, "rb") as f:
            raw = tomllib.load(f)
    for section, values in (overrides or {}).items():
        raw.setdefault(section, {}).update(values)
    cfg = Config()
    for f in fields(Config):
        if f.name in raw:
            setattr(cfg, f.name, _fill(type(getattr(cfg, f.name)), raw.pop(f.name)))
    if raw:
        raise ValueError(f"unknown config sections: {sorted(raw)}")
    return cfg


ROLE_BACKEND_KEYS = {"kind", "base_url", "api_key_env", "model", "temperature", "max_tokens", "timeout", "max_retries", "timeout_retries", "extra_body", "stream", "max_seconds"}


def build_client(cfg: Config, log: CallLog) -> ModelClient:
    default = _one_client(cfg, cfg.backend, log)
    if not cfg.backend.roles:
        return default
    routes = {}
    for role, over in cfg.backend.roles.items():
        unknown = set(over) - ROLE_BACKEND_KEYS
        if unknown:
            raise ValueError(f"backend.roles.{role}: unknown keys {sorted(unknown)}")
        fields_ = {k: v for k, v in over.items() if k != "model"}
        b = replace(cfg.backend, roles={}, models={}, **fields_, default_model=over.get("model", ""))
        routes[role] = _one_client(cfg, b, log)
    return RoleRouter(default, routes, log)


def _one_client(cfg: Config, b: BackendCfg, log: CallLog) -> ModelClient:
    if b.kind == "fake":
        from .fake import FakeModel

        return FakeModel(seed=cfg.run.seed, solver_skill=cfg.fake.solver_skill, fault=cfg.fake.fault, fault_rate=cfg.fake.fault_rate, log=log)
    if b.kind == "openai_compat":
        if not b.default_model:
            raise ValueError("backend.default_model is required for openai_compat")
        return OpenAICompatClient(
            base_url=b.base_url,
            default_model=b.default_model,
            api_key_env=b.api_key_env,
            models=b.models,
            temperature=b.temperature,
            max_tokens=b.max_tokens,
            timeout=b.timeout,
            max_retries=b.max_retries,
            timeout_retries=b.timeout_retries,
            extra_body=b.extra_body,
            stream=b.stream,
            max_seconds=b.max_seconds,
            log=log,
        )
    if b.kind == "claude_sdk":
        if not b.default_model:
            raise ValueError("backend.default_model is required for claude_sdk, e.g. \"sonnet\"")
        return ClaudeAgentClient(default_model=b.default_model, models=b.models, log=log, max_seconds=b.max_seconds)
    raise ValueError(f"unknown backend kind {b.kind!r}")
