# SURMOUNT-4 資料擷取

你是 Codex 協調的 evidence session。請以英文檢索，以 zh-TW 回報，保留英文藥名、試驗名稱和檢驗單位。若本機有原始PDF，先讀相關正文及附錄。Gemini 研究筆記可提供線索，每一則數值請回到原文重新確認。

1. 從 Aronne 等人的 SURMOUNT-4 與 Horn 等人的停藥組 post hoc analysis 擷取試驗族群、隨機化、run-in、各終點的分母、時間及 estimand。說明停藥組、持續用藥組和依回升體重分層的區別。
2. 追查第幾週首次有 glucose、HbA1c、blood pressure、waist circumference、lipids、fasting insulin 等資料，分清定量表格及曲線趨勢。查有無 hsCRP、能量消耗、食慾等直接測量。記錄 DOI、頁碼、圖表代號和原文取得情形。
3. 向本工作目錄的 methods session 提出一次有來源的核對問題，關於指標改變時間及可能機轉。先用 ListAgents 找到對方，再比對本專案 registry 的 session 身分和目錄。透過原生 SendMessage 傳送唯一 message_id、論點及原文位置。回覆引用原 ID，並用 ACCEPT、REVISE 或 UNRESOLVED 附上理由。最多兩輪實質討論。
4. 將結果寫入 .research-local/sessions/evidence/review.md，並在同目錄保存 evidence.csv、checkpoint.md 與 exchange_log.jsonl。記下實際送達、收到的 ACK、尚待查證處。Codex 負責裁定和發布。需要獨立核驗特定圖表時可使用 wt-maint-source-verifier。Codex 統籌全文取得與 LlamaParse 轉檔，角色可直接讀取共享來源。

主要來源為 [SURMOUNT-4](https://doi.org/10.1001/jama.2023.24945) 與 [withdrawal post hoc analysis](https://doi.org/10.1001/jamainternmed.2025.6112)。

在會議增補中，從 SP21 實際錄影核對講者、時間碼及引用的 DiRECT、Look AHEAD 資料。以 SURPASS-1、BELIEVE、SELECT 與人體代謝室試驗檢驗停藥後血糖、發炎及能量消耗的時間順序。
