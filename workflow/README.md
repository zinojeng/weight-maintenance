# 用 Claude Code 重現交叉審查

本研究由 Codex 定題、檢查原始文獻、裁定差異與整合結論。工作流程為兩個獨立 Claude Code background sessions 準備了角色指令。啟動後，兩個角色分工讀取試驗，再透過原生跨 session 訊息討論有爭議的詮釋。每個 session 均可按需要呼叫專案內的 wt-maint-source-verifier，完成一個有明確範圍的表格或圖形核對。

針對主文的訪視時序、隨機組間比較與人體機轉，另有一組研究角色與啟動指令。[代謝軌跡專題工作流程](metabolic-trajectories.md)

SURMOUNT-MAINTAIN 的終點修訂、救援與 5 mg 臨床解讀另有專題流程。[試驗設計與臨床兩個 sessions](surmount-maintain.md)

肌肉專題使用一個含三位隊員的原生 Agent Team，並另開獨立 session 覆核肌力研究。[協作方式與證據裁決](muscle-after-incretin.md)

## 查看本機登錄狀態

請在該電腦的專案根目錄執行。若 Claude 要求首次工作區信任，需先在本機開啟互動式 Claude Code 並接受原生提示，之後才能登錄 background sessions。第一行開啟即時面板，第二行也能列出已結束的 sessions。

```sh
claude agents --cwd "$PWD"
claude agents --cwd "$PWD" --json --all
```

取得本研究 session ID 後，可用 `claude attach <id>` 回到原來的對話，或用 `claude logs <id>` 查看近期紀錄。sessions 及通訊收據由啟動它們的本機帳號保存，clone 僅提供下次研究所需的分工與指令。

## 新 checkout 的啟動步驟

從專案根目錄執行。需要已登入且支援 background sessions 和 cross-session messaging 的 Claude Code。本工作環境的版本為 2.1.334。首次進入時先執行 `claude` 並自行審閱原生工作區信任對話，之後回到 shell。以 `claude agents --cwd "$PWD" --json --all` 檢查本機登錄紀錄。已有對應 session 時，使用該 session 的 ID 接續。

```sh
mkdir -p .research-local/sessions/evidence .research-local/sessions/methods
claude --bg --name wt-maint-evidence --model claude-fable-5-2 --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' -- 'Read workflow/evidence.md; complete its research and message the methods session belonging to this checkout.'
claude --bg --name wt-maint-methods --model claude-fable-5-2 --permission-mode acceptEdits --settings '{"worktree":{"bgIsolation":"none"}}' -- 'Read workflow/methods.md; complete its research and message the evidence session belonging to this checkout.'
claude agents --cwd "$PWD"
```

兩行啟動指令彼此獨立。若其中一個已啟動，只需處理尚缺的角色。兩者共用 checkout，各自寫入對應的 .research-local/sessions/ 子目錄。若 Claude 回報模型不可用，這項研究也接受 claude-opus-5-5。新啟動的角色與選用的 specialist 需使用一致的模型，並記下實際執行模型。若因信任或權限提示而中止，保留原始回報並從面板檢查已登錄狀態。

## 證據與收據

每個角色交付 review.md、evidence.csv、checkpoint.md、exchange_log.jsonl。研究結果引註 DOI 與精確的圖表位置。證據成立、訊息送達與對方回覆是三件各自可查的事。Codex 依 native SendMessage 回條與收件人引用原 message_id 的 ACK 核對雙向往返，檢查兩份 review 與原文後才採入報告。若收件規則將訊息暫留，進入對應 session 查看原生請求。

此流程採獨立 background sessions，可從 agent view 逐一檢視。若另有需要共享 task list 的大型題目，再另建 Agent Team。[Claude Code 平行作業](https://code.claude.com/docs/en/agents)、[跨 session 訊息](https://code.claude.com/docs/en/cross-session-messaging)、[Agent Teams](https://code.claude.com/docs/en/agent-teams)
