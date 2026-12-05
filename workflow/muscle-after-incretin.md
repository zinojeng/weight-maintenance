# 用 Claude Code Agent Team 交叉審查肌肉與撤藥證據

對應文章為[降量、停藥與肌肉變化](../muscle-after-incretin.zh-TW.md)。Codex 負責研究問題、取得原著、回看 PDF 圖表與最終裁決。Claude Code 負責獨立抽取和相互質疑。各角色保留自己的對話脈絡，外部 reviewer 也能獨立列在專案的 agents 面板。[Agents 與平行工作](https://code.claude.com/docs/en/agents) · [Agent Teams](https://code.claude.com/docs/en/agent-teams) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging)

| Claude Code 角色 | 要交付的判讀 |
|---|---|
| `muscle-maintenance-team`（team lead） | 建立共享任務，讓隊員直接互問，將需 Codex 裁決的疑點連回原始圖表。 |
| `tzp-direct`（隊員） | 從最終 protocol、SAP、會議原圖及 ADA 摘要區別「量了」「公布了」「能估計」。核對救援、掃描時序及分母。 |
| `comparator`（隊員） | 獨立讀 COURAGE、BELIEVE、S-LiTE。每個數字都附上前期及後期處置、比較起點和觀察時長。 |
| `measurement`（隊員） | 檢查 FM:LM、lean soft tissue、FFM、肌力與自評功能有沒有被互換。挑戰一項從影像推論功能的陳述。 |
| `muscle-strength-external`（獨立 session） | 從 T-REx、S-LiTE 原圖表覆核客觀肌力與運動處方的適用範圍。以原生跨 session 訊息向 team lead 提出反例。 |

## 在專案根目錄查看和重跑

查看現有記錄可直接執行以下指令。第一個面板列出協調與外部審查兩個獨立 sessions。要看三位 in-process 隊員的進度，進入 team lead。[官方 Agent Teams 操作](https://code.claude.com/docs/en/agent-teams)

```sh
claude agents --cwd "$PWD"
claude agents --cwd "$PWD" --all --json
claude attach muscle-maintenance-team
```

以下是**重新開一輪**的範例。先確認上輪已完成，以免同名 session 讓收件人不明。從含既有全文的專案根目錄啟動，兩邊使用同一 cwd。原文、草稿與審查記錄留在本機，發布用的討論由 Codex 審核後再送出。Peer 名稱與權責應從一開始寫入各自指令。

```sh
CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 CLAUDE_CODE_SUBAGENT_MODEL=claude-fable-5-2 CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1 \
  claude --bg --name muscle-maintenance-team --model claude-fable-5-2 \
  --permission-mode acceptEdits \
  --settings '{"teammateMode":"in-process","worktree":{"bgIsolation":"none"},"env":{"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS":"1","CLAUDE_CODE_SUBAGENT_MODEL":"claude-fable-5-2","CLAUDE_CODE_SUBAGENT_MODEL_FORCE":"1"}}' \
  -- 'Read workflow/muscle-after-incretin.md. Run a native agent team with named in-process teammates tzp-direct, comparator and measurement. Create and assign shared tasks. Have teammates exchange a source-based challenge and reply directly using SendMessage. Exchange a separate challenge and verdict with external session muscle-strength-external. Write individual reports and the verdicts only under .research-local/muscle-review/team/. Use Read and Grep on the original sources. Codex owns final adjudication.'

claude --bg --name muscle-strength-external --model claude-fable-5-2 \
  --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' \
  -- 'Read workflow/muscle-after-incretin.md. Act as the independent reviewer of T-REx and S-LiTE. Read the full texts and supplements, locate muscle-maintenance-team with ListAgents, and exchange a scientific challenge and verdict via native SendMessage. Save your review under .research-local/muscle-review/team/external-strength.md.'
```

在本次 Claude Code 2.1.337 中，session 啟動時已有原生 team。協調者以具名隊員加入該 team、指派共享任務；這個版本沒有向該 session 提供另建團隊的 TeamCreate 工具。核實執行時看 team roster、各角色的實際模型、雙向訊息和交付內容。單有啟動命令只能證明曾要求該配置。

## 這一輪如何裁決

- **SURMOUNT-MAINTAIN 的分母。** comparator 用 COURAGE 及 EMBRAZE 的反例詢問 tzp-direct，能否從維持期 FM:LM 的變動判定瘦體組織方向。tzp-direct 逐圖回覆，列出總體組成與 VFM 的不同分母、5 mg 對 placebo 的 CI，並指出 protocol 有獨立 lean mass 終點、該會議圖未列出結果。Codex 回讀第 7–10 張原圖，採用比值的絕對變化。[DXA 原圖](https://lillyscience.lilly.com/download/2xVjagXj3I0QmCX9UvFXCx)
- **停藥後真的測過肌力嗎？** 外部 reviewer 與 team lead 依 EMBRAZE Figure 2B、Extended Data Table 2 修正早先「沒有客觀撤藥追蹤」的判斷。這項 phase 2 試驗確實量了兩組停藥八週後的慣用手最大出力和坐站次數；組間分派是先前有無加用 apitegromab，沒有隨機比較停藥與續藥。[EMBRAZE](https://doi.org/10.1038/s41591-026-04440-4)
- **T-REx 的劑量與肌力。** 外部 session 向 team lead 質疑把 40 週阻力訓練結果外推到停藥期的說法。雙方同意試驗的隨機介入為訓練，耐受性調整劑量不能構成降量試驗。Codex 回查 Table 1 的絕對最大負重，以正文和 Extended Data Table 4 的 97.5% 區間呈現共同主要終點，並向讀者指出摘要標成 95%。[T-REx](https://doi.org/10.1038/s41591-026-04752-5)
- **S-LiTE 的功能追蹤。** 第 0 週是飲食減重完、隨機分派的那一天。第 52 週結束研究治療，第 104 週的 Table S8 以隨機日為基準。把 FFM 的正值直接解讀為停藥期間的骨骼肌增量，會同時改變組織和時間的定義。另一篇體適能分析的客觀測試到第 52 週，兩篇需各自定位。[停治追蹤](https://pmc.ncbi.nlm.nih.gov/articles/PMC10965408/) · [體適能次分析](https://pmc.ncbi.nlm.nih.gov/articles/PMC13388483/)
