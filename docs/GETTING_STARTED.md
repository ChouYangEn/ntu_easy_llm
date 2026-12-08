# 從 .whl 開始：安裝、設定、第一次使用

> **GitHub**：<https://github.com/ChouYangEn/ntu_easy_llm>
> **下載（Releases）**：<https://github.com/ChouYangEn/ntu_easy_llm/releases>
> 這份以 **0.6.0a5**（預發布版）為準。別的版本請把下面所有 `0.6.0a5` 換成你拿到的版本號。

> **0.7.0a1 改名**：套件從 `ntu_easy_llm` 改名為 `isd_easy_llm_apikey`（pip 名 `isd-easy-llm-apikey`，指令 `isd_easy_llm_apikey`）；
> 舊的 import 名與指令 `ntu_easy_llm` 還能用，但會出 `DeprecationWarning`。GitHub repo 還沒改名，網址照舊。
> 0.7 還沒有 release wheel：在那之前，release 頁上的 wheel 都是舊名 `ntu_easy_llm-0.6.x`（裝起來是 0.6，指令叫 `ntu_easy_llm`）；
> 要用 0.7 請從原始碼裝（`git clone` 後 `python -m pip install -e ".[yaml]"`）。
> 0.7 拿掉了 `llop`、`claude-login`、`copilot`、`chatgpt`、`subscriptions` 這五個 extras：訂閱登入來源改成另外安裝
> `isd_easy_llm_subscription`（裝了它會自己登記三個 `remote/subscription/*` 來源，設定檔不用改）；llmop 改成自己手動裝 llmop 的 SDK wheel。

這份寫給**手上只有一個 `.whl` 檔、其他什麼都沒有**的人。照順序做完，你會：

1. 把 `isd_easy_llm_apikey` 裝進一個乾淨的 Python 虛擬環境；
2. 不用任何金鑰、不連網，先跑通第一個範例，確認安裝沒問題；
3. 知道設定檔（`profiles.json`）和 `.env` 各放什麼，換成真的模型；
4. 看到錯誤訊息時知道是什麼意思；之後會升級、重裝、移除。

各種來源（LM Studio、Ollama、llmop、訂閱登入、備援）的逐步設定在 [新手設定教學（TUTORIAL.md）](TUTORIAL.md)；
所有 API 的說明在 [README](../README.md)。

---

## 目錄

1. [你需要準備什麼](#1-你需要準備什麼)
2. [取得 .whl 檔](#2-取得-whl-檔)
3. [建立虛擬環境](#3-建立虛擬環境)
4. [安裝](#4-安裝)
5. [確認裝好了](#5-確認裝好了)
6. [第一個範例：不用金鑰、不連網](#6-第一個範例不用金鑰不連網)
7. [換成真的模型](#7-換成真的模型)
8. [設定檔欄位速查](#8-設定檔欄位速查)
9. [.env 放什麼](#9-env-放什麼)
10. [常見錯誤與排解](#10-常見錯誤與排解)
11. [升級、重裝、移除](#11-升級重裝移除)
12. [接下來](#12-接下來)

---

## 1. 你需要準備什麼

| 項目 | 說明 |
|---|---|
| Python **3.11 或更新** | 打 `python --version` 檢查（macOS／Linux 可能要打 `python3 --version`）。太舊時 pip 會拒絕安裝，見[第 10 節](#10-常見錯誤與排解)。 |
| pip | Python 內建。下面一律寫 `python -m pip`，確保用的是同一個 Python。 |
| 網路 | 安裝時 pip 會從 PyPI 下載相依套件（`openai`、`google-genai`、`anthropic`、`cryptography`、`python-dotenv`）；選裝的 `[llop]`、訂閱登入 extras 會從 GitHub 下載。 |
| 作業系統 | 純 Python 套件（檔名結尾 `py3-none-any`），Windows、macOS、Linux 都能裝。下面的指令兩種都列。 |

還沒有 Python：到 <https://www.python.org/downloads/> 下載。Windows 安裝畫面第一頁**一定要勾「Add python.exe to PATH」**，裝好後關掉終端機重開一個。

---

## 2. 取得 .whl 檔

1. 打開 Releases 頁：<https://github.com/ChouYangEn/ntu_easy_llm/releases>
2. 找到你要的版本（例如 **ntu_easy_llm 0.6.0a5**，改名前的舊名），展開 **Assets**。
3. 下載 `ntu_easy_llm-0.6.0a5-py3-none-any.whl`（`.tar.gz` 是原始碼包，一般人不用）。
4. **不要改檔名**。pip 靠檔名認版本，改了會出現 `is not a valid wheel filename`。

有裝 GitHub CLI（`gh`）的話，也可以用指令下載：

```bash
gh release download ntu_easy_llm-0.6.0a5 -R ChouYangEn/ntu_easy_llm -p "*.whl"
```

> 也可以不先下載，直接把 Release 上的網址交給 pip，寫法見[第 4 節](#4-安裝)最後。

---

## 3. 建立虛擬環境

**虛擬環境（venv）**＝一個獨立的 Python 小房間，裝在裡面的套件不會影響電腦上的其他程式；不要了直接刪資料夾就好。強烈建議使用。

先開一個資料夾，把下載的 `.whl` 放進去，在那個資料夾裡打開終端機。

**Windows（PowerShell）**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS／Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

成功後，提示字最前面會多一個 `(.venv)`。**以後每次開新的終端機，都要先回到這個資料夾、再啟用一次。**

> Windows 出現紅字「因為這個系統上已停用指令碼執行」：先打 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`（只對這個視窗有效），再啟用一次。

---

## 4. 安裝

在 `.whl` 所在的資料夾、已啟用虛擬環境的終端機裡：

**Windows（PowerShell）**

```powershell
python -m pip install .\ntu_easy_llm-0.6.0a5-py3-none-any.whl
```

**macOS／Linux**

```bash
python -m pip install ./ntu_easy_llm-0.6.0a5-py3-none-any.whl
```

`.whl` 不在目前資料夾的話，把 `.\` 換成完整路徑。最後一行出現 `Successfully installed ... ntu-easy-llm-0.6.0a5` 就裝好了。

### 選裝的功能（extras）

在檔名後面加 `[...]`，**整串用雙引號包起來**（PowerShell 和 zsh 都需要）：

```powershell
python -m pip install ".\ntu_easy_llm-0.6.0a5-py3-none-any.whl[yaml]"
```

好幾個用逗號隔開，例如 `"...whl[yaml,llop]"`。

| extras | 什麼時候要 | 會多裝什麼 |
|---|---|---|
| （不寫） | 只用本地伺服器（LM Studio、Ollama…）或 API 金鑰（OpenAI、Anthropic、Gemini） | — |
| `yaml` | 設定檔想寫成 `.yaml` | PyYAML |
| `llop` | 用 llmop 來源（`remote/api_key/llop`）。**0.7 已移除**：改成自己裝 llmop 的 SDK wheel | llmop 的 client SDK（從它的 GitHub Release 下載） |
| `claude-login`／`copilot`／`chatgpt` | 用訂閱登入來源（只能聊天、沒有工具）。**0.7 已移除**：改裝 `isd_easy_llm_subscription` | 對應的登入套件（從各自的 GitHub Release 下載） |
| `subscriptions` | 三種訂閱登入都要。**0.7 已移除**：改裝 `isd_easy_llm_subscription` | 上面三個登入套件 |
| `dev` | 要跑這個專案自己的測試 | pytest、black、PyYAML |

> `llop` 與訂閱登入的套件不在 PyPI 上，extras 用 GitHub Release 的網址釘住版本。**不要自己 `pip install` 同名套件**（PyPI 上同名的可能是別人的）。訂閱登入另外要在這台電腦裝好並登入官方 CLI，見 [TUTORIAL 步驟 10](TUTORIAL.md#步驟-10訂閱確認官方工具找得到)。

### 不先下載、直接從網址裝

```bash
python -m pip install "ntu_easy_llm[yaml] @ https://github.com/ChouYangEn/ntu_easy_llm/releases/download/ntu_easy_llm-0.6.0a5/ntu_easy_llm-0.6.0a5-py3-none-any.whl"
```

不要 extras 就把 `[yaml]` 拿掉。

### 名字的小提醒

| 用在哪 | 寫法 |
|---|---|
| pip（安裝、移除、`pip show`） | `isd-easy-llm-apikey`（寫 `isd_easy_llm_apikey` pip 也認得） |
| Python 的 `import` | `isd_easy_llm_apikey` |
| 命令列指令 | `isd_easy_llm_apikey`（也可以 `python -m isd_easy_llm_apikey.cli`） |

0.6.0a5 是預發布版（`a` = alpha）。直接指定 `.whl` 檔安裝時不用加 `--pre`。

---

## 5. 確認裝好了

```bash
isd_easy_llm_apikey -V
```

印出 `0.6.0a5` 就對了。在 Python 裡確認：

```bash
python -c "import isd_easy_llm_apikey; print(isd_easy_llm_apikey.__version__)"
```

再看看這台電腦能用哪些來源（不連網、不花錢）：

```bash
isd_easy_llm_apikey catalog
```

會印出一棵樹，每行一個來源，後面寫 `[可用]` 或 `[不可用: 原因]`，最後是能不能用工具（MCP）。節錄：

```text
local  本地（這台或區網的伺服器）
  local/ollama  Ollama  [可用]  [工具：看伺服器與模型]
  local/lmstudio  LM Studio  [可用]  [工具：看伺服器與模型]
remote  遠端服務
  remote/api_key  API 金鑰
    remote/api_key/openai  OpenAI  [可用]  [工具 ✓]
    remote/api_key/llop  llmop（本地模型發布服務）  [不可用: 要先安裝 llmop 的 SDK（從 llmop 的 GitHub release 手動安裝 wheel）]  [工具：看伺服器與模型]
```

`[可用]` 只代表「這台裝了需要的東西」，不代表伺服器開著或金鑰正確。想看英文：`isd_easy_llm_apikey catalog --locale en`。

---

## 6. 第一個範例：不用金鑰、不連網

套件內建一個**練習用的假來源** `local/fake`：不連網、不花錢，照你寫好的文字回答。拿它確認「設定檔 → 指令 → Python」整條路都通，之後換成真的來源只要改設定檔。
（`local/fake` 是給測試與練習用的，不會出現在 `catalog` 裡。）

在同一個資料夾建 `profiles.json`（Windows 可以打 `notepad profiles.json`），內容整份貼上、存檔：

```json
{
  "version": 1,
  "default": "demo",
  "profiles": {
    "demo": {
      "source": "local/fake",
      "model": "demo-model",
      "options": {"default": "你好！我是練習用的假模型，安裝成功了。"}
    }
  }
}
```

**用命令列問一句：**

```bash
isd_easy_llm_apikey chat --config profiles.json "你好"
```

```text
你好！我是練習用的假模型，安裝成功了。
```

沒寫 `--profile` 時用設定檔裡的 `default`。也可以試 `isd_easy_llm_apikey probe --config profiles.json`（印 `ok (0.00s); 1 model(s) listed`）和 `isd_easy_llm_apikey models --config profiles.json`（印 `demo-model`）。

**用 Python 問一句：** 建 `hello.py`：

```python
from isd_easy_llm_apikey import load_profiles

ps = load_profiles("profiles.json")        # 讀設定檔（.json；裝了 [yaml] 也可以讀 .yaml）
print(ps.names())                          # 設定檔裡的 profile 名字
llm = ps.adapter("demo")                   # 拿到一個可以聊天的物件
reply = llm.chat([{"role": "user", "content": "你好"}])
print(reply.text)                          # 回答的文字
print(reply.finish, reply.usage)           # 為什麼停、用了多少 token
```

```bash
python hello.py
```

```text
['demo']
你好！我是練習用的假模型，安裝成功了。
stop Usage(input_tokens=4, output_tokens=4)
```

每一種來源拿到的物件都有同樣四個方法：`chat()`、`probe()`、`list_models()`、`capabilities()`。所以下一節換成真的來源時，**程式不用改**，只改設定檔。

---

## 7. 換成真的模型

### 7.1 API 金鑰（以 OpenAI 為例）

1. 在 `profiles.json` 的 `profiles` 裡加一組（注意前一組結尾要補逗號）：

   ```json
   "openai": {
     "source": "remote/api_key/openai",
     "api_key_env": "MY_OPENAI_KEY",
     "model": "gpt-4.1-mini"
   }
   ```

   設定檔**只寫金鑰放在哪個環境變數**（`api_key_env`），**不寫金鑰本身**。把金鑰寫進設定檔，程式會直接拒絕讀取。

2. 把金鑰放進環境變數（`sk-xxxx` 換成你自己的金鑰，只對目前這個終端機視窗有效）：

   ```powershell
   # Windows（PowerShell）
   $env:MY_OPENAI_KEY = "sk-xxxx"
   ```

   ```bash
   # macOS／Linux
   export MY_OPENAI_KEY="sk-xxxx"
   ```

3. 確認連得上，再問一句：

   ```bash
   isd_easy_llm_apikey probe --config profiles.json --profile openai
   isd_easy_llm_apikey chat  --config profiles.json --profile openai "用一句話介紹你自己"
   ```

   `probe` 只列模型、確認金鑰能用，不花 token；`probe --send` 和 `chat` 會真的送出、會用掉一點額度。`chat` 加 `--stream` 可以邊收邊印。

Anthropic、Gemini 一樣，`source` 換成 `remote/api_key/anthropic`、`remote/api_key/gemini`，`model` 換成那家的模型名稱。
公司閘道或其他 OpenAI 相容服務用 `remote/api_key/openai_compatible`，另外**一定要**寫 `base_url`。

### 7.2 不想每次打金鑰：放進 `.env`

在同一個資料夾建 `.env`：

```env
MY_OPENAI_KEY=sk-xxxx
```

`load_profiles` 讀的是**環境變數**，不會自己去讀 `.env`。在你的程式最前面加兩行，把 `.env` 載入成環境變數（`python-dotenv` 已經跟著裝好了）：

```python
from dotenv import load_dotenv
load_dotenv()                                   # 讀目前資料夾（或上層）的 .env

from isd_easy_llm_apikey import load_profiles
llm = load_profiles("profiles.json").adapter("openai")
print(llm.chat([{"role": "user", "content": "你好"}]).text)
```

> `isd_easy_llm_apikey` 命令列**不讀 `.env`**；用命令列時請照 7.1 第 2 步設環境變數。

### 7.3 其他來源

| 來源 | 設定檔的 `source` | 在哪裡看怎麼設 |
|---|---|---|
| LM Studio、Ollama、vLLM、llama.cpp | `local/lmstudio`、`local/ollama`、`local/vllm`、`local/llamacpp` | [TUTORIAL 步驟 6、7](TUTORIAL.md#步驟-6寫設定檔) |
| llmop | `remote/api_key/llop` | [TUTORIAL 步驟 9](TUTORIAL.md#步驟-9llmop確認-llmop-設定檔在) |
| 訂閱登入（Claude、GitHub Copilot、ChatGPT） | `remote/subscription/claude` 等 | [TUTORIAL 步驟 10](TUTORIAL.md#步驟-10訂閱確認官方工具找得到)；**只能聊天、沒有工具**，使用前先看 [使用聲明](../README.md#訂閱登入來源的使用聲明) |
| 好幾個來源排成備援 | `chains` | [TUTORIAL 步驟 12](TUTORIAL.md#步驟-12設定備援可選)、[README 備援路由](../README.md#備援路由waterfallllmop-與訂閱來源06-預發布) |

---

## 8. 設定檔欄位速查

設定檔可以是 `.json`，或裝了 `[yaml]` 之後的 `.yaml`／`.yml`（欄位完全一樣）。

**最上層**

| 欄位 | 必填 | 說明 |
|---|---|---|
| `version` | 建議寫 | 目前只能是 `1` |
| `profiles` | 是 | 「名字 → 一組設定」。名字用英數字、`_`、`.`、`-`，最多 64 字 |
| `default` | 否 | 沒指定 `--profile` 時用哪一組（要是 `profiles` 或 `chains` 裡有的名字） |
| `chains` | 否 | 備援鏈，見 [TUTORIAL 步驟 12](TUTORIAL.md#步驟-12設定備援可選) |

**每一組 profile**

| 欄位 | 說明 |
|---|---|
| `source` | **必填**。來源路徑，`isd_easy_llm_apikey catalog` 每行最前面那串，例如 `local/ollama`、`remote/api_key/openai` |
| `model` | 模型名稱。本地伺服器可以先用 `isd_easy_llm_apikey models` 查 |
| `base_url` 或 `base_url_env` | 伺服器網址（本地伺服器、相容服務）；`base_url_env` 是「從這個環境變數讀網址」。網址裡不可以夾帶帳密或金鑰 |
| `api_key_env` 或 `secret` | 金鑰在哪裡：`api_key_env: "環境變數名"`；或 `secret: "env:環境變數名"`。其他寫法（例如 `vault:main`）要在程式裡傳 `resolve_secret=` 自己解析 |
| `options` | 來源專用的設定，例如 `{"context_size": 8192}`、`{"tools": true}`。直接寫在 profile 裡的其他欄位（例如 `llop_profile`）也會併進來 |
| `label` | 顯示用的名字 |
| `_` 開頭的欄位 | 當作註解，忽略 |

**絕對不能寫進設定檔的**：`api_key`、`token`、`password` 這類欄位，或任何長得像金鑰的值（例如 `sk-` 開頭的一長串）。寫了會得到 `config error`，訊息只會指出是哪個欄位，不會印出值。

---

## 9. .env 放什麼

這個套件有**兩組 API**，讀金鑰的方式不同：

| 你用的是 | 金鑰從哪裡來 | `.env` 寫法 |
|---|---|---|
| **0.6 設定檔**（`load_profiles`、`isd_easy_llm_apikey` 命令列） | 環境變數（名字你自己取，寫在 `api_key_env`） | `MY_OPENAI_KEY=sk-xxxx`，並在程式裡 `load_dotenv()`（見 [7.2](#72-不想每次打金鑰放進-env)） |
| **舊版簡單函式**（`ask_chatgpt`、`ask_gemini`、`ask_anthropic`、`ask_many`、`LLMSession`） | 直接讀 `.env` **檔案**，名字固定 | 見下方 |

舊版簡單函式的 `.env`（名字固定是小寫的 `chatgpt`、`gemini`、`anthropic`，值都是假的範例）：

```env
chatgpt=sk-xxxx
gemini=AIza-xxxx
anthropic=sk-ant-xxxx
```

- 從**目前資料夾往上層一路找**最近的 `.env`。
- 這組函式讀的是 `.env` **檔案本身**，只設環境變數沒有用。
- 想存加密過的金鑰（AES／RSA），見 [README 範例 9](../README.md#範例-9--加密金鑰keymaterial)。

最小範例（會呼叫 OpenAI、**會花錢**，要先有真的金鑰）：

```python
from isd_easy_llm_apikey import ask_chatgpt

print(ask_chatgpt("用一句話介紹 Python"))
```

更多舊版函式（多輪對話、非同步、批次、快取）見 [README 代碼範例](../README.md#代碼範例)。新寫的程式建議用 0.6 設定檔那一組。

**`.env` 一定要放進 `.gitignore`，永遠不要 commit、不要貼到聊天或截圖。**

---

## 10. 常見錯誤與排解

### 安裝時

| 看到 | 原因 | 怎麼辦 |
|---|---|---|
| `ERROR: Package 'isd-easy-llm-apikey' requires a different Python: 3.x.x not in '>=3.11'` | Python 太舊 | 裝 3.11 以上，用新的 Python 重建虛擬環境（[第 3 節](#3-建立虛擬環境)） |
| `ERROR: xxx.whl is not a valid wheel filename.` | `.whl` 被改過檔名（例如瀏覽器加了 `(1)`） | 改回 `ntu_easy_llm-0.6.0a5-py3-none-any.whl` |
| `WARNING: Requirement '...whl' looks like a filename, but the file does not exist` | 終端機不在 `.whl` 所在的資料夾，或檔名打錯 | `cd` 到那個資料夾，或寫完整路徑 |
| `Could not find a version that satisfies the requirement openai>=2.0.0`（或其他相依套件） | 連不到 PyPI（沒網路、公司 proxy） | 確認網路；公司網路請照公司規定設定 pip 的 proxy |
| 裝 `[llop]`、訂閱 extras 時連 `github.com` 失敗（0.6） | 這些 extras 從 GitHub Release 下載 | 確認連得到 GitHub；用不到就不要加那個 extras（0.7 已沒有這些 extras） |
| PowerShell 對 `[`、`]` 或 `@` 報錯 | 沒加引號 | 整串用雙引號包起來 |
| `isd-easy-llm-apikey is already installed with the same version as the provided wheel.` | 已經裝了同一版 | 不用做事；真的要重裝見[第 11 節](#11-升級重裝移除) |

### 執行時

| 看到 | 原因 | 怎麼辦 |
|---|---|---|
| `isd_easy_llm_apikey` 無法辨識／`command not found` | 虛擬環境沒啟用 | 啟用（[第 3 節](#3-建立虛擬環境)），或改打 `python -m isd_easy_llm_apikey.cli` |
| `ModuleNotFoundError: No module named 'isd_easy_llm_apikey'` | 執行程式的不是裝了套件的那個 Python（例如編輯器選了別的直譯器） | 啟用虛擬環境再跑；編輯器裡把直譯器選成 `.venv` 裡的 Python |
| `config error: cannot read config file profiles.json: No such file or directory` | 不在設定檔所在的資料夾 | `cd` 過去，或 `--config` 寫完整路徑 |
| `config error: config is not valid JSON: ...` | 設定檔少了逗號、引號或括號 | 重新整份貼一次範本；JSON 每一組之間要逗號，最後一組後面不能有 |
| `config error: YAML configs need PyYAML: pip install PyYAML (the isd_easy_llm_apikey[yaml] extra)` | 用 `.yaml` 設定檔但沒裝 `[yaml]` | `python -m pip install ".\ntu_easy_llm-0.6.0a5-py3-none-any.whl[yaml]"`，或改用 `.json` |
| `config error: no profile named 'xxx'` | `--profile` 的名字設定檔裡沒有 | 打設定檔裡真的有的名字（`ps.names()` 可以列出來） |
| `config error: profiles.xxx.api_key: a config may not contain the key itself — ...` | 把金鑰寫進設定檔 | 刪掉，改寫 `"api_key_env": "環境變數名"` |
| `config error: ...: this value looks like a key; ...` | 某個值長得像金鑰（例如網址裡夾了 key） | 金鑰一律放環境變數 |
| `error [auth_invalid]: profile xxx: environment variable MY_OPENAI_KEY is not set` | 環境變數沒設（或設在別的視窗） | 照 [7.1](#71-api-金鑰以-openai-為例) 在同一個視窗設；Python 裡用 `load_dotenv()` |
| `catalog` 顯示 `[不可用: 要先安裝 ...]` | 那個來源需要的東西沒裝 | 0.6：照方括號裡的 extras 名字重裝；0.7：訂閱來源裝 `isd_easy_llm_subscription`，llmop 裝 llmop 的 SDK wheel |
| `FileNotFoundError: Cannot find '.env'.`（舊版函式） | 目前資料夾和上層都沒有 `.env` | 在專案資料夾建 `.env`（[第 9 節](#9-env-放什麼)） |
| `RuntimeError: 'chatgpt' not found in env file: ...`（舊版函式） | `.env` 裡沒有這個名字 | 名字要剛好是 `chatgpt`／`gemini`／`anthropic` |

### 呼叫模型失敗（`error [種類]: ...`）

失敗一律是 `LLMError`，`kind` 說明是哪一種；命令列印成 `error [種類]: 說明`，結束碼 1（設定問題是 2）。

| 種類 | 意思 | 怎麼辦 |
|---|---|---|
| `auth_invalid` | 金鑰錯、過期、被撤銷，或沒設 | 檢查金鑰與環境變數 |
| `quota_exhausted` | 額度／點數用完 | 到供應商後台加額度，或設定備援 |
| `rate_limited` | 一下子送太多 | 等一下再試（`retry_after` 是伺服器要你等的秒數） |
| `model_not_found` | 模型名稱不對 | 用 `isd_easy_llm_apikey models` 查正確名稱 |
| `context_too_long` | 問題太長，超過模型能吃的長度 | 縮短內容，或換 context 更大的模型 |
| `connection` | 連不到伺服器 | 本地伺服器有沒有開、`base_url` 的埠號對不對、網路通不通 |
| `tools_unsupported` | 這個來源或模型不能用工具 | 訂閱來源只能聊天；要工具改用 API 金鑰或本地來源 |

完整的種類清單在 `isd_easy_llm_apikey.errors.ErrorKind`，各家差異見 [架構文件第 5 節](design/20261123-v06-architecture.md)。

---

## 11. 升級、重裝、移除

**升級**：到 [Releases](https://github.com/ChouYangEn/ntu_easy_llm/releases) 下載新版的 `.whl`，在**同一個虛擬環境**裡：

```powershell
python -m pip install --upgrade .\isd_easy_llm_apikey-<新版本>-py3-none-any.whl
```

原本有用 extras 的，記得照樣加上（例如 `".\isd_easy_llm_apikey-<新版本>-py3-none-any.whl[yaml]"`）。裝完用 `isd_easy_llm_apikey -V` 確認版本，改了什麼看 [CHANGELOG](../CHANGELOG.md)。

**換回舊版**：一樣用 `python -m pip install .\isd_easy_llm_apikey-<舊版本>-py3-none-any.whl`，pip 會換掉目前的版本。

**同一版重裝**（例如檔案壞了）：

```powershell
python -m pip install --force-reinstall --no-deps .\ntu_easy_llm-0.6.0a5-py3-none-any.whl
```

`--no-deps` 只重裝這個套件，不動 `openai` 等相依套件。

**移除**：

```bash
python -m pip uninstall isd-easy-llm-apikey
```

這只會移除 `isd-easy-llm-apikey` 本身，跟著裝進來的相依套件（`openai`、`anthropic`、`google-genai`、`cryptography`、`python-dotenv`，以及 extras 帶的 `PyYAML` 等）會留著。
要清得一乾二淨，最簡單是**直接刪掉整個 `.venv` 資料夾**（先打 `deactivate` 離開虛擬環境）。你自己的 `profiles.json`、`.env` 不受影響。

舊版函式存過的對話與快取在使用者家目錄的 `.ntu_easy_llm` 資料夾（`sessions/`、`cache/`），移除套件不會刪；不要了可以自己刪。

---

## 12. 接下來

- [新手設定教學（TUTORIAL.md）](TUTORIAL.md)：LM Studio、Ollama、llmop、訂閱登入、備援，一步一步。
- [README](../README.md)：所有 API、Agent API（工具呼叫）、備援路由、舊版函式的完整範例。
- [CHANGELOG](../CHANGELOG.md)：每一版改了什麼。
- [架構文件](design/20261123-v06-architecture.md)：設定檔格式、各家來源的差異與限制。
- 問題回報：<https://github.com/ChouYangEn/ntu_easy_llm/issues>
- 原始碼與所有版本：<https://github.com/ChouYangEn/ntu_easy_llm> · <https://github.com/ChouYangEn/ntu_easy_llm/releases>
