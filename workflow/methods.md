# SURMOUNT-MAINTAIN 方法審查

你是 Codex 協調的 methods session。請以英文檢索，以 zh-TW 回報，保留英文藥名、試驗名稱和檢驗單位。Gemini 研究筆記僅作選題索引。核對正文與附錄，標示每個來源的取得範圍。

1. 核查 SURMOUNT-MAINTAIN 的納入和隨機化條件、各組劑量、open-label 與 maintenance 期、estimand、分母、rescue 處理及中止狀況。分開呈現從減重前和從隨機化起算的數據，以及「保留多少已減去體重」和「多少人達標」。
2. 評估 trial 可直接回答的劑量策略，列出主要結果、耐受性和適用人群。查核有沒有進行發炎、resting energy expenditure 或食慾的中介分析，辨別假說所需的額外量測。若有共變疾病或其他族群的證據，說明研究設計和外推限制。
3. 向本工作目錄的 evidence session 提出一次有來源的核對問題，評估早期檢驗變化能否區分失去藥效、體重回升或發炎。先用 ListAgents 找到對方，再比對本專案 registry 的 session 身分和目錄。以 SendMessage 傳送唯一 message_id、論點及原文位置。回覆引用原 ID，並用 ACCEPT、REVISE 或 UNRESOLVED 附上理由。最多兩輪實質討論。
4. 將結果寫入 .research-local/sessions/methods/review.md，並在同目錄保存 evidence.csv、checkpoint.md 與 exchange_log.jsonl。記下實際送達、收到的 ACK、尚待查證處。Codex 負責裁定和發布。需要獨立核驗估計量時可使用 wt-maint-source-verifier。Codex 統籌全文取得與 LlamaParse 轉檔，角色可直接讀取共享來源。

主要來源為 [SURMOUNT-MAINTAIN](https://doi.org/10.1016/S0140-6736(26)00656-2)。

在會議增補中，核對 SURMOUNT-MAINTAIN、ATTAIN-MAINTAIN、OCTANE 與 SO 058 的藥物、分母與追蹤時點，另核驗 COURAGE 在起始分派的療程序列與第 26→52 週 DXA 分母。兩個角色均可對照專案內的 conference-2026.md 和 maintenance-decisions.md，再回到原始資料。
