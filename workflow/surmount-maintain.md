# 用兩個 Claude Code sessions 覆核 SURMOUNT-MAINTAIN

這個工作流程對應[試驗專文](../surmount-maintain.zh-TW.md)。Codex 定題、核對出版版圖表並整合結論。兩個 Claude Code sessions 從同一專案根目錄啟動，各自掌握完整問題與不同的證據，透過原生訊息交換質疑。[Claude Code 平行工作](https://code.claude.com/docs/en/agents) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Agent Teams](https://code.claude.com/docs/en/agent-teams)

| Session | 讀什麼與交付什麼 |
|---|---|
| `maintain-design` | 比對設計論文、試驗登錄、最終 protocol、SAP 與 Lancet Table 2。記錄每個終點的分母、族群、起算點、缺失及救援後資料的處理方法。向臨床角色質疑一項「降量成功」的定義。 |
| `maintain-clinical` | 閱讀母試驗 Tables 1–3、Figure 3、Appendix 2 與同試驗延伸報告。獨立檢驗 5 mg 對 placebo、MTD 的詮釋，特別留意未進入隨機期者、救援後暴露及耐受度。向設計角色質疑一個會影響門診決策的分母或假設。 |

## 啟動、查看與接續

在專案根目錄使用 Claude Code。先用 `claude agents --cwd "$PWD" --json --all` 看是否已有本輪角色。若已有對應 session，可用 `claude attach <id>` 接續。新一輪可用獨立目錄保存前次筆記。文獻以期刊原文、設計論文及兩份附錄為起點；原始 PDF 放在本機 `原始PDF/` 時，需另核對檔案標題與頁碼。[母試驗](https://pubmed.ncbi.nlm.nih.gov/42119587/) · [設計論文](https://doi.org/10.1002/oby.70014) · [Protocol 與 SAP](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc1.pdf) · [Appendix 2](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc2.pdf)

```sh
mkdir -p .research-local/maintain-deep/{design,clinical}
claude --bg --name maintain-design --model claude-fable-5-2 --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' -- 'Read workflow/surmount-maintain.md. Perform the design role. Independently audit primary sources, exchange a native challenge and reply with maintain-clinical in this project, and write review.md and exchange.md only under .research-local/maintain-deep/design/.'
claude --bg --name maintain-clinical --model claude-fable-5-2 --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' -- 'Read workflow/surmount-maintain.md. Perform the clinical role. Independently audit primary sources, exchange a native challenge and reply with maintain-design in this project, and write review.md and exchange.md only under .research-local/maintain-deep/clinical/.'
claude agents --cwd "$PWD"
```

兩個角色先用原生 `ListAgents` 確認同專案的對方，再用 `SendMessage` 送出有編號、可用文獻回答的質疑。回覆時引用問題編號，給出「接受／修正／未解」及原始表圖位置。只記錄實際送達與對方已回覆的訊息。若需要複核一張特定原圖，可由母 session 呼叫專案唯讀的 `wt-maint-source-verifier`，再由母 session 審核其結果。優先使用 Fable 5.2，另可在新啟動時明確選擇 Opus 5.5；實際執行模型從 session 紀錄核實。

## Codex 如何裁決分歧

- **兩種分母。** Table 2 的 67.9% 回答平均保留多少，42.4% 回答多少平台者保留至少八成。以病人例子驗算，再把正式組間差及 CI 對回原表。
- **救援與停藥軌跡。** 直接放大 Figure 3B、3E 的實線、虛線與端點標籤。將「收到救援」「達到門檻」「不救援且追蹤一年」分成不同問題。對原 MTD 組，同讀期刊 Methods 與最終 protocol §6.9.1 的表格，實際救援劑量列為未解。
- **耐受度與功能。** 安全性使用實際收到試驗藥者為分母。對 DXA 報告，從原圖再核對總脂肪及內臟脂肪各自的樣本數及起點。稀少的事件與較早救援者的後續結果維持其原有證據限制。
