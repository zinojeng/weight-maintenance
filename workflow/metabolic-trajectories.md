# 代謝軌跡主文的 Claude Code 交叉審查

Codex 負責定題、覆核原始圖表與合併主文。兩個獨立的 Claude Code background sessions 各自審查同一版文章，然後用原生跨 session 訊息交換質疑。研究員需要第二雙眼睛看某一張圖表時，可呼叫專案內的 `wt-maint-source-verifier`。每個角色擁有自己的輸出目錄。[主文](../metabolic-trajectories.zh-TW.md) · [Claude 平行工作方式](https://code.claude.com/docs/en/agents) · [跨 session 訊息](https://code.claude.com/docs/en/cross-session-messaging)

| Session | 要獨立回答的問題 | 請對方挑戰的推論 |
|---|---|---|
| `metabolic-timing` | 撤藥日是第幾週？下一個實際圖點在哪裡？分母、單位、組間估計與最終體重分層能否核實？ | 指出一個可能被誤讀成生理先後的量測時間差，或一個隨機比較與事後分析所得答案不同的例子。 |
| `metabolic-mechanisms` | 人體量到的是血糖、insulin secretion、insulin sensitivity、循環 CRP，還是能量消耗？哪項資料直接測到所提的機轉？ | 提出一個同樣符合資料的解釋、一個反例，以及一項能區分兩種解釋的測量。確認兩篇文章是否來自同一 cohort。 |

## 從專案根目錄啟動

先用 `claude agents --cwd "$PWD" --json --all` 核對這兩個名稱與工作目錄。已有本輪 session 時，以其 ID 接續。新一輪保留所審的 `main` 版本，另存前一輪的筆記。下列指令用於首次啟動；原始文獻依本專案索引存於本機 `原始PDF/`。[全文索引](../sources.md)

```sh
git fetch origin main
mkdir -p .research-local/metabolic-review/{timing,mechanisms}
git show origin/main:metabolic-trajectories.zh-TW.md > .research-local/metabolic-review/article.md
git rev-parse origin/main > .research-local/metabolic-review/revision.txt

claude --bg --name metabolic-timing --model claude-fable-5-2 --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' -- 'Read workflow/metabolic-trajectories.md and .research-local/metabolic-review/article.md. Perform the timing review. Exchange a challenge and a sourced reply with metabolic-mechanisms. Write only in .research-local/metabolic-review/timing/.'
claude --bg --name metabolic-mechanisms --model claude-fable-5-2 --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' -- 'Read workflow/metabolic-trajectories.md and .research-local/metabolic-review/article.md. Perform the mechanisms review. Exchange a challenge and a sourced reply with metabolic-timing. Write only in .research-local/metabolic-review/mechanisms/.'
claude agents --cwd "$PWD"
```

優先使用 Claude Fable 5.2。服務明確回報無法使用該模型時，可用使用者已指定的 Claude Opus 5.5，並記錄實際執行模型。要重用專案 specialist 時也要核對其模型設定。這項工作採獨立 sessions，方便各自保留文獻脈絡；需要共用任務清單的專案另可採用 [Claude Agent Teams](https://code.claude.com/docs/en/agent-teams)。

## 如何交換與裁定

1. 各自以英文查原始研究，以繁體中文撰寫結果。每個論點附 DOI 或原文網址、表圖、受試者、比較組、起算點、單位與限制。圖上只能讀方向時，保留方向即可。
2. 用原生 `ListAgents` 找到同目錄、指定名稱的對方，再用 `SendMessage` 向該 session ID 送出一個可被推翻的主張，附自訂訊息編號與來源。收到問題後引用對方編號，回覆接受、修正或仍有疑問的理由。最多兩輪實質討論。
3. 每個角色在自己的目錄寫 `review.md` 與 `exchange.md`。分別記錄工具確認送達、實際收到的回覆與未解分歧。Codex 讀取兩份報告，回查原文，再裁定哪些句子可以寫入主文。審查完成可用 `claude agents --cwd "$PWD" --json --all` 尋回已登錄的 session。

## 本輪交叉審查改動了哪些判讀？

| 雙方質疑 | Codex 回查後採用的判讀 |
|---|---|
| 少復胖組的年末 HbA1c 升幅能否當作撤除直接藥效的代價？ | 四組在試驗第 52 週均已上升，到第 88 週升幅都縮小。分組又使用一年後的體重結果。因此保留曲線的轉折，撤除藥效的獨立貢獻列為未解。[Figure 3](https://doi.org/10.1001/jamainternmed.2025.6112) |
| Pulse 或 HDL-C 能否辨認唯一機轉？ | 續用組的 pulse 也下降、HDL-C 也上升。以隨機續藥組作對照，能看出治療策略改變的幅度；個別機轉仍需另外量測。[Supplement 2 eTables 3、7](https://doi.org/10.1001/jama.2023.24945) |
| 每週 5 mg 的結果介於原劑量與停藥之間，能否拆解原因？ | 隨機分派支持三種策略的比較。藥效與體重變化的中介分析還需要個人層級的重複量測與額外假設。[SURMOUNT-MAINTAIN Table S4](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc2.pdf) |
