# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

GitHub：<https://github.com/ChouYangEn/ntu_easy_llm> · 下載（Releases）：<https://github.com/ChouYangEn/ntu_easy_llm/releases>

## [Unreleased]

## [0.7.0a1] - 2026-12-08

### Changed
- **Package renamed** from `ntu_easy_llm` to **`isd_easy_llm_apikey`**: distribution name `isd-easy-llm-apikey`, import name `isd_easy_llm_apikey`, console script `isd_easy_llm_apikey`. The package now does one job: calling LLMs with API keys (and local servers). It is one of three LLM projects: API keys (this one), subscription logins (`isd_easy_llm_subscription`) and local models (llmop).
- **The old name still works**: `import ntu_easy_llm` (and every `ntu_easy_llm.<sub>`) gives the very same module objects as `isd_easy_llm_apikey` (one adapter registry, one set of exception classes) and emits a `DeprecationWarning`; the `ntu_easy_llm` console script is kept. Planned for removal in 0.8.
- Unchanged on purpose: the data folder `~/.ntu_easy_llm/` (sessions, cache, chats), the source ids (`remote/api_key/llop`, `remote/subscription/{claude,github_copilot,chatgpt}`), the `llop_profile` field and the profile file format. The GitHub repo has **not** been renamed yet; URLs still point at `github.com/ChouYangEn/ntu_easy_llm`.
- **Entry point group renamed** to `isd_easy_llm_apikey.adapters` (`ENTRY_POINT_GROUP`). The old group `ntu_easy_llm.adapters` is still read (`LEGACY_ENTRY_POINT_GROUPS`); when both name the same source, the new group wins.
- The catalog keeps the three `remote/subscription/*` leaves; whether they are usable depends only on whether some package registered an adapter. Without one the reason is "要先安裝 isd_easy_llm_subscription（它會自己登記這個來源）" / "install isd_easy_llm_subscription first (it registers this source itself)".
- The llmop source's install hint (catalog and `adapters/llop.py`) now says to install the llmop SDK wheel by hand; `SourceNode.extra` is `""` for every built-in source. **Transitional**: the llop adapter stays here for now and is meant to move into llmop itself (registered through `isd_easy_llm_apikey.adapters`).

### Removed
- **BREAKING: the extras `llop`, `claude-login`, `copilot`, `chatgpt` and `subscriptions`** (they were direct-URL requirements, which PyPI does not accept) **and the built-in subscription adapters** (`adapters/subscription.py`). Migration:
  - subscription sources: install **isd_easy_llm_subscription** (<https://github.com/ChouYangEn/isd_easy_llm_subscription>, the merge of ClaudeLogin, GithubCopilotLogin and ChatGPTLogin) from its source or its GitHub release wheel. It registers `remote/subscription/{claude,github_copilot,chatgpt}` itself through the entry point group; profiles and source paths do not change.
  - llmop: install the llmop SDK yourself from the llmop GitHub release wheel (`pip install "<wheel URL>[sdk]"`) or a checkout (`pip install -e "<llmop checkout>[sdk]"`).
  - `pip install "ntu_easy_llm[subscriptions]"`-style commands no longer work from 0.7 on. Old releases (≤ 0.6.0a5) and their extras are unchanged.
- Tests that moved with the adapters: `tests/test_subscription_adapters.py` and `tests/test_extras.py` (now in isd_easy_llm_subscription as `tests/test_apikey_bridge.py`). New: `tests/test_compat_shim.py`, `tests/test_decoupling.py`.

### Changed (carried over from Unreleased)
- **GitHub account renamed**: every repo URL, `gh -R` example and release-wheel URL in `pyproject.toml` (extras `llop`, `claude-login`, `copilot`, `chatgpt`, `subscriptions`), README, docs and tests now use the new account name `ChouYangEn`. The old name only works through GitHub's redirect, which stops working if someone registers it. The pinned versions are unchanged (`[llop]` still pins llmop 0.4.0a3). `tests/test_github_owner.py` keeps the old name out of tracked files.
- Docs and the catalog's labels and help text now call the local-model relay project **llmop** (was "LLOP"). Identifiers are unchanged for compatibility: the source id `remote/api_key/llop`, the extra `llop`, the `llop_profile` field and the adapter module `adapters/llop.py`.

## [0.6.0a5] - 2026-12-04

### Changed
- **`[llop]` extra now pins LLOP 0.4.0a3** (the GitHub release wheel by direct URL, as before). 0.4.0a3 adds the SDK's own error codes for a disabled key (`key_disabled`, 403) and a token limit (`tokens_limit_exceeded`, 429), and its messages no longer tell people to run the removed `enroll`. Nothing changes in the ntu_easy_llm profile (`"llop_profile": "<name>"`); the classification added in 0.6.0a4 stays.

## [0.6.0a4] - 2026-12-04

### Changed
- **`[llop]` extra now pins LLOP 0.4.0a1** (the GitHub release wheel by direct URL, as before). LLOP v0.4
  has no user accounts: the service provider creates API keys on its admin page and hands over "API link +
  key". Set up the LLOP profile with `llmop client add-plain`, or `llmop client prepare` → (provider creates
  the key with your public key) → `llmop client add` for encryption. `llmop client enroll` is gone, and keys
  made under old accounts do not carry over — ask the provider for a new one. Nothing changes in the
  ntu_easy_llm profile (`"llop_profile": "<name>"`).

### Fixed
- `remote/api_key/llop`: LLOP v0.4 error codes are classified by code — 429 `tokens_limit_exceeded` /
  `rate_limit_exceeded` → `rate_limited` (with `retry_after`; a short wait is retried on the same source,
  a long one moves to the next source in a waterfall), 403 `key_disabled` → `auth_invalid` (the message says
  to ask the provider to re-enable the key). Before, a disabled key came out as `bad_request` and never
  triggered a fallback. No new `ErrorKind`.

### Docs
- README, TUTORIAL, the catalog's LLOP profile help and the test lists describe the v0.4 flow
  (`prepare` / `add` / `add-plain`) instead of account enrollment, plus the two new errors in the
  TUTORIAL's error table.
- 新增 `docs/GETTING_STARTED.md`（從 .whl 開始）：給只拿到 `.whl` 檔的人，從下載、建虛擬環境、安裝與 extras、
  不用金鑰也不連網的第一個範例（`local/fake`）、設定檔欄位與 `.env`、常見錯誤，到升級與移除。
- README 開頭加「教學從這裡開始」與 GitHub／Releases 連結；版本標示改成 0.6.0a3；安裝段補上下載位置與 extras 寫法；
  說明舊版 `ask_*` 讀 `.env` 檔、0.6 設定檔讀環境變數的差別。TUTORIAL 加上 GitHub 連結與「已下載 .whl 檔」的安裝寫法。

## [0.6.0a3] - 2026-11-23

### Added
- Extras for the subscription login packages: `claude-login` (ClaudeLogin 0.5.1), `copilot`
  (GithubCopilotLogin 0.2.0), `chatgpt` (ChatGPTLogin 0.2.0) and `subscriptions` (all three). Like
  `[llop]` they pin each package's GitHub release wheel by direct URL, never a bare name. The login
  packages stay separate projects (each keeps its own CLI's MCP / agent features); this library only
  calls their `ask()`.
- `SourceNode.tools` in the catalog (`True` / `False` = chat only / `None` = depends on the server and
  model), included in `to_dict()` / `catalog --json`; `ntu_easy_llm catalog` prints it on every source.
  `catalog.tools_label()` gives the short text. Subscription sources also carry their `extra`.
- `adapters.subscription.EXTRAS` and `TOOLS_UNSUPPORTED_MESSAGE`.

### Changed
- A subscription source called with `tools` now fails (`tools_unsupported`, as before) with a plain
  bilingual sentence: this source is chat only, no tools (MCP); use an API-key or local source for tools.
- The catalog description of the subscription sources adds "chat only, no tools (MCP)".
- The "install first" hint for a missing login package names the `ntu_easy_llm[...]` extra instead of
  only the bare package name.
- README: the source list is a table with a "tools (MCP)" column; install commands for the new extras;
  a note on how the login packages relate to this library.

## [0.6.0a2] - 2026-11-23

### Security
- The `[llop]` extra now pins the LLOP SDK by its GitHub release wheel URL instead of a bare package
  name, so pip can never pick up a same-named package someone registers on PyPI.

## [0.6.0a1] - 2026-11-23

### Added (0.6.0.dev0 — interface freeze; see `docs/design/20261123-v06-architecture.md`)
- `ntu_easy_llm.types`: provider-neutral `Message` and `ImagePart` (repr never
  prints image bytes), `as_message` / `as_messages` (dicts, objects, OpenAI /
  Anthropic content parts), `normalize_finish`; re-exports `Tool`, `ToolCall`,
  `Usage`, `ChatReply` (the same classes as `ntu_easy_llm.agent`).
- `ChatReply.finish` (`"" | "stop" | "length" | "thinking" | "tool_calls"`) and
  `ChatReply.warnings`, both with defaults.
- `ntu_easy_llm.errors`: `ErrorKind`, the generic `classify()` rule set with
  `register_classifier()` for provider rules, `parse_retry_after`,
  `describe_kind` (zh-TW / en), `ConfigError`, `AdapterNotFound`.
- `LLMError` and its subclasses gain `.kind`, `.retry_after`, `.profile_id`
  (class defaults + keyword-only constructor arguments); `LLMHTTPError`
  classifies itself and keeps `.headers`; `agent.chat` now reports timeouts as
  `kind == TIMEOUT` and reads `Retry-After`.
- `ntu_easy_llm.profiles`: `Profile`, `ProfileSet`, `ChainSpec`, `SecretRef`,
  `load()` for dicts, JSON and YAML. Configs may only *reference* keys
  (`api_key_env`, `secret: "<scheme>:<name>"`); a literal key raises
  `ConfigError` without echoing it.
- `ntu_easy_llm.adapters`: the `Adapter` protocol, `Capabilities`, `ModelInfo`,
  `ProbeResult`, a registry with the `ntu_easy_llm.adapters` entry point group,
  and `FakeAdapter` (`local/fake`) — scripted replies and errors of every kind
  for downstream tests.
- `ntu_easy_llm.catalog`: the source tree (`local/*`, `remote/api_key/*`
  incl. `llop`, `remote/subscription/{claude,github_copilot,chatgpt}`) with
  field specs and per-machine availability.
- `ntu_easy_llm.conversation` (optional): `ChatSession`, `SessionStore`,
  `MemorySessionStore`, `JsonlSessionStore`.
- `ntu_easy_llm.waterfall`: fallback-chain types and JSON config format
  (`WaterfallPolicy`, events, `ChatResult`, `PendingFallback`,
  `FallbackRequired`, `WaterfallExhausted`). No config = off. The routing
  itself comes in a later 0.6 pre-release.
- Extra `yaml` (PyYAML); `dev` now includes PyYAML for the tests.

### Added (HTTP adapters; see section 5 of the architecture doc)
- Adapters for `local/lmstudio`, `local/ollama` (native `/api/chat` with
  `num_ctx`, falls back to `/v1`), `local/vllm`, `local/llamacpp`,
  `local/openai_compatible`, `remote/api_key/openai`, `remote/api_key/anthropic`,
  `remote/api_key/gemini` (OpenAI-compatible endpoint) and
  `remote/api_key/openai_compatible`. Standard library only; the catalog now
  shows them as available. `stop`, images (`ImagePart`), `max_tokens`,
  `temperature`, `timeout` and streaming through `on_delta` (SSE / NDJSON).
- `list_models()` (LM Studio and Ollama say which models are loaded) and
  `probe(send=False)` only read; `probe(send=True)` sends one short message.
- Addresses on this machine or the LAN bypass proxies; remote ones use the
  system settings (`options.proxy` overrides).
- Per-provider error rules (`ntu_easy_llm.adapters.classifiers`) for OpenAI,
  Anthropic, Gemini and the local servers, loaded on first `classify`; a
  caller's own `register_classifier` for the same name wins. Wording that is
  not yet verified against the live services is marked in the code and docs.
- Command line: `ntu_easy_llm catalog`, `models`, `probe [--send]` and
  `chat [--stream]` (`--config FILE --profile P`); `--version` unchanged.

### Changed
- `agent.to_openai_messages` / `to_anthropic_messages` send the images of a
  0.6 `Message` (`image_url` data URLs / base64 `image` blocks). Messages
  without images are converted exactly as before.

### Added (0.6 pre-release — waterfall routing, LLOP and subscription sources)
- `ntu_easy_llm.router.Router` (alias `LLM`): several members behind one
  adapter-shaped object. `off` = first member only, errors unchanged; `auto`
  switches on the policy's triggers (quota, invalid key, 429 after
  `retry_429` retries) and reports it in `ChatResult.switched` / `notice` /
  `events`; `ask` raises `FallbackRequired` and `resume(pending, use=...)`
  continues. In-memory cooldowns (`status()`, `reset()`); `trust` never
  switches; `link_changed` is not retried. A `ChatSession` is shared across
  members, gets a `switched` event and the reply. `ProfileSet.router(name)`.
- `remote/api_key/llop` adapter (extra `llop`, the LLOP client SDK, imported
  lazily): `llop_profile` names the SDK profile; `SdkError.kind_hint` maps to
  `ErrorKind`. LLOP is not on PyPI yet — install its SDK from an LLOP release
  wheel or a checkout; without the extra nothing changes.
- `remote/subscription/{claude,github_copilot,chatgpt}` adapters over the
  shared login-package interface (imported lazily): text only, `tools` raise
  `tools_unsupported`, `LoginError.kind` maps to `ErrorKind`. The catalog marks
  them "for your own use only".

### Unchanged
- Every 0.4 / 0.5 public name and signature (`ask*`, `ask_many`, `LLMSession`,
  `LLMAdapter` family, `KeyMaterial`, `agent.chat` / `agent.probe`). Importing
  any 0.6 module still loads no provider SDK.

## [0.5.0] - 2026-11-09

### Added
- **Agent API** — new module `ntu_easy_llm.agent` (also reachable lazily as
  `ntu_easy_llm.agent`): `chat(provider, model, messages, tools=None, *,
  api_key, base_url, max_tokens, temperature, timeout, session, extra_headers,
  extra_body) -> ChatReply` with `ChatReply(text, tool_calls=[ToolCall(id,
  name, arguments: dict)], usage=Usage(input_tokens, output_tokens), raw,
  stop_reason)`, plus `probe(...) -> str | None` for "test the settings" buttons.
- Providers for the agent API: `openai`, `anthropic` (native tool use),
  `gemini` (OpenAI-compatible endpoint) and **`openai_compatible`** taking any
  `base_url` (company gateways, Ollama, LM Studio, vLLM).
- Typed errors `LLMHTTPError` (`.status`, `.body`), `LLMConnectionError`,
  `LLMResponseError`; message converters `to_openai_messages` /
  `to_anthropic_messages`.
- Offline tests `tests/test_agent.py` (fake HTTP session, no network).

### Unchanged
- Every existing public function, class and signature (`ask*`, `ask_many`,
  `LLMSession`, adapters, key management) is byte-for-byte the same.

## [0.4.3] - 2026-06-29

(Heading added in 0.5.0: these entries sat under "Unreleased" but shipped in
the `ntu_easy_llm-0.4.3` release.)

### Added
- `ask_many()` — batch helper that runs many prompts with **bounded
  concurrency** (`max_concurrent`), per-prompt retry with exponential backoff,
  optional throttle and progress callback, and returns answers in input order.
- `ResponseCache` — a thread-safe, JSON-backed `key -> answer` cache. Pass it to
  `ask_chatgpt` / `ask_gemini` / `ask_anthropic` / `ask_many` (`cache=`) to skip
  questions already answered on a previous run. Keys are auto-hashed from
  `(provider, model, prompt, web_search)` or supplied explicitly (`cache_key` /
  `cache_keys`) for a semantic question→answer mapping.
- Deployment smoke test (`tests/smoke_test.py`) covering every public API,
  with an offline tier (no keys / no network) and a `--live` tier; full run
  results recorded in `TEST_LOG.md`.
- Offline pytest suite (`tests/test_public_api.py`) + pytest config.
- `LICENSE` (MIT) and a `py.typed` marker so the package ships as a typed
  library (consumers' type checkers now pick up the bundled type hints).

### Removed
- Stale planning docs `CODE_REVIEW.md`, `tmp_CHANGELOG.md`, and
  `DevPlanBook.md` (outdated; `CODE_REVIEW.md` was also factually wrong about
  the OpenAI Responses API).

## [0.3.0]

### Added
- Web search mode (`web_search=True`) for ChatGPT (Responses API `web_search`
  tool) and Gemini (Google Search grounding).
- Non-blocking async calls: `ask_chatgpt_async` / `ask_gemini_async` /
  `ask_anthropic_async` and `LLMSession.ask_async`, with `end_callback` and
  `on_error` hooks.
- Multi-turn `LLMSession` with disk persistence (`save` / `resume`) and
  `compress_history` for token control.
- Unified `ask()` dispatcher that takes an explicit API key.
- `KeyMaterial` with named constructors (`.plain` / `.aes` / `.rsa`) and lazy,
  first-touch `resolve()`; `aes_encrypt` / `rsa_encrypt` helpers.
- Response-parsing helpers: `parse_openai_response`, `parse_openai_completion`,
  `parse_gemini_response`, `parse_anthropic_response`.

### Changed
- Provider calls now send a full message list (multi-turn aware); ChatGPT uses
  the OpenAI Responses API (`responses.create`).
- `import ntu_easy_llm` is lightweight via PEP 562 lazy loading — provider SDKs
  load only on first use.
- Standardized Gemini on the `google-genai` SDK.

### Note
- 0.2.0–0.2.1 were internal iterations and were consolidated into 0.3.0 rather
  than released separately.

## [0.1.3] - 2026-03-02

### Fixed
- ChatGPT API call handling and message formatting.
- Import paths switched to relative imports for correct pip-installed usage.

### Changed
- README examples use `from ntu_easy_llm import ...`.
- Dependency management consolidated into `pyproject.toml` (removed
  `requirements.txt`).

## [0.1.2] - 2026-02-15

### Added
- AES / RSA encryption strategies for API-key storage.
- Smart `.env` discovery that walks up the directory tree.
- CLI with a `--version` flag.
- Adapter pattern: `ChatGPTAdapter` / `GeminiAdapter` / `AnthropicAdapter`.
- Per-provider model listing helpers.

## [0.1.1] - 2026-01-20

### Added
- Initial release: unified wrapper for ChatGPT, Gemini, and Anthropic.
- Single-shot `ask_*` functions and `Literal` model-name type hints.

## [0.1.0]

- Initial project scaffold.
