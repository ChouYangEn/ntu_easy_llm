# HumanTestList

要人親手測的項目（真的服務、真的金鑰、別台電腦）。電腦自己能跑的檢查在 `VerifyList.json`。

## 待測

- [ ] 2026-12-08 · 舊名 import 真的只警告不壞 · 拿一段改名前寫的程式（`import ntu_easy_llm`、`from ntu_easy_llm.agent import chat`、`from ntu_easy_llm import load_profiles`），在只裝了 0.7.0a1 的 venv 照跑，再打一次指令 `ntu_easy_llm catalog` · 程式照常跑完，只多一行 `DeprecationWarning`（叫你改用 isd_easy_llm_apikey）；`except ntu_easy_llm.errors.ConfigError` 接得到新名丟出的錯；指令輸出跟 `isd_easy_llm_apikey catalog` 一樣
- [ ] 2026-12-08 · 裝了 isd_easy_llm_subscription 後三個訂閱來源自動出現 · 新 venv 裝 isd_easy_llm_apikey 的 wheel（`python -m build` 產的）＋ isd_easy_llm_subscription 的 wheel → `isd_easy_llm_apikey catalog` · 三個 `remote/subscription/*` 變成可用（找得到官方 CLI 時）、標「工具 ✗ 只能聊天」；設定檔不用改
- [ ] 2026-12-08 · 沒裝 isd_easy_llm_subscription 時的提示 · 只裝 isd_easy_llm_apikey → `isd_easy_llm_apikey catalog` 與 `catalog --locale en` · 三個訂閱來源寫「要先安裝 isd_easy_llm_subscription（它會自己登記這個來源）」／「install isd_easy_llm_subscription first (it registers this source itself)」，其他來源不受影響
- [ ] 2026-12-08 · llmop 手動裝 SDK 的流程 · 新 venv 裝 isd_easy_llm_apikey → `catalog` 看到 llmop 寫「要先安裝 llmop 的 SDK…」→ 照 README 從 llmop 的 GitHub release 裝 SDK wheel（`pip install "<wheel 網址>[sdk]"`）→ 再 `catalog` · llmop 變成可用；README 的步驟照抄就能做完

HTTP adapter（2026-11-23 加入）只用假的伺服器測過。下面每一項先寫一份設定檔（金鑰用 `api_key_env` 指到環境變數），再跑命令列。
看到的錯誤字串跟架構文件第 5.4 節標【推測】的不一樣時，把實際的內文記下來（遮掉金鑰）交回來改規則。

- [ ] 2026-11-23 · LM Studio · 有模型的電腦開 LM Studio 伺服器 → `isd_easy_llm_apikey models --config X --profile <lmstudio>` → `probe` → `probe --send` → `chat --stream "你好"` · 列表有 `[loaded]`／`[not loaded]`；`probe` 不會讓 LM Studio 載入模型；`chat` 有回覆、邊收邊印
- [ ] 2026-11-23 · LM Studio 超過 context · 用很小的 context 載入模型，送一段很長的文字 · 錯誤是 `[context_too_long]`
- [ ] 2026-11-23 · Ollama · `models`（已載入的標 `[loaded]`）→ `chat`（設 `options.context_size`）→ 帶工具的模型與不支援工具的模型各試一次（用 Python 呼叫 `chat(..., tools=[...])`）· 不支援工具的回 `tools_unsupported`；沒拉過的模型回 `model_not_found`
- [ ] 2026-11-23 · vLLM／llama.cpp（有的話）· `probe --send`、`chat --stream`；沒開工具旗標時帶工具呼叫 · 回 `tools_unsupported`
- [ ] 2026-11-23 · OpenAI／Anthropic／Gemini 真金鑰 · 各跑 `probe`、`probe --send`、`chat --stream` · 都通；Gemini 的 `models` 列出的 id 沒有 `models/` 前綴
- [ ] 2026-11-23 · 錯誤分類 · 故意給錯的金鑰（三家各一次）；有機會遇到額度用完或 429 時記下內文 · 錯金鑰是 `auth_invalid`；額度用完是 `quota_exhausted`、一般 429 是 `rate_limited`
- [ ] 2026-11-23 · proxy · 在開著系統 proxy 或 VPN 軟體的電腦上，對同一台或區網的 LM Studio／Ollama 跑 `probe` · 照樣連得到（本機與區網不走 proxy）

- [ ] 2026-11-23 · llmop 來源（`remote/api_key/llop`）接真的 llmop 伺服器 · 跟 llmop 服務提供者拿到 API 連結＋key（v0.4 沒有帳號；加密的話先 `llmop client prepare` 把公鑰交給他）→ 手動裝 llmop 的 SDK（0.7 起沒有 `[llop]` extra：`pip install "<llmop GitHub release 的 wheel 網址>[sdk]"`）→ `llmop client add-plain …`（或 `add …`）建好設定檔 → 用 `{"source": "remote/api_key/llop", "llop_profile": "<設定檔名>", "model": "any"}` 跑 `list_models()`、`probe(send=True)`、`chat()` · 列得出模型、probe ok、chat 回得出字；把連結改成錯的時得到 `kind == link_changed`
- [ ] 2026-11-23（2026-12-08 改寫）· 三個訂閱來源（claude／github_copilot／chatgpt）接這台已登入的官方 CLI · 在新的 venv 裝 isd_easy_llm_apikey（0.7 起沒有 `[subscriptions]` 等 extras）再裝 isd_easy_llm_subscription（從它的原始碼或 release wheel） → `isd_easy_llm_apikey catalog` 三個訂閱來源變成可用、標「工具 ✗ 只能聊天」 → 各建一個 `remote/subscription/<名稱>` profile → `probe()`、`probe(send=True)`、`chat([{"role": "user", "content": "一句話介紹台北"}])` · 回得出字；登出後呼叫得到 `kind == auth_invalid`；帶 `tools=[...]` 呼叫得到 `kind == tools_unsupported`、訊息是「這個來源只能聊天，不支援工具（MCP）…」
- [ ] 2026-11-23 · 備援路由接真的來源 · 設一條 `mode: auto` 的 chain（第一個成員故意用失效的金鑰環境變數，第二個用能通的來源）→ `ps.router("<chain>").chat(...)` · 回覆來自第二個成員，`notice` 寫「已改用 …（原因：金鑰失效）」
- [ ] 2026-11-23 · 新手教學能照著走完 · 找一台新電腦，照 docs/TUTORIAL.md 從頭走一遍（至少本地 LM Studio 與一種遠端來源；有 llmop 的話用手動裝的 0.4.0a3 SDK 連 0.4 伺服器）· 每一步「會看到什麼」都對得上；範本整份複製就能用；對不上的記下實際畫面（遮掉金鑰）交回改教學
- [ ] 2026-12-02 · 新手只拿 .whl 照 docs/GETTING_STARTED.md 走完 · 找一個沒碰過這個套件的人、一台乾淨的電腦（Windows 與 macOS／Linux 各一次更好），只給他 Releases 頁的連結，請他照 GETTING_STARTED 第 1–6 節：下載 `.whl` → 建 venv → `pip install` 檔案（再試一次加 `[yaml]`）→ `isd_easy_llm_apikey -V`、`catalog` → 第 6 節的 `local/fake` 範例（命令列與 `hello.py`）；有金鑰的話再做第 7 節；最後照第 11 節移除 · 每一步的指令照抄就能跑、畫面跟文件寫的一樣；第 6 節不需要金鑰也不連網就印出回答；卡住或看不懂的地方記下來（遮掉金鑰）交回改文件

## 測過了
