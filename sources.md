# 全文、附錄與研究方法

本次查核截至 2026 年 12 月 3 日。問題聚焦於曾接受 tirzepatide 且進入體重維持期的成人，直接比較續用、降至每週 5 mg 與撤藥。依臨床問題補查其他 incretin 治療的停藥追蹤、食慾與能量代謝實驗及兩項 2026 年 11 月觀察研究。本次為針對性文獻回顧。

## 本機全文索引

研究電腦的「原始PDF」資料夾中，下表每個檔名主幹均對應同名 PDF 與 LlamaParse Markdown。公開讀者可循右欄開啟原文與附錄。圖表摘錄依原文圖號定位；PDF 閱讀器的頁碼可能包含封面。

| 本機檔名主幹 | 來源、版本與查核位置 |
|---|---|
| `SURMOUNT-4` | Aronne 等，JAMA，2023 年 12 月線上、2024 年 1 月刊印。期刊版全文。Table 2 是第 36→88 週體重與腰圍的隨機比較。PMID 38078870，NCT04660643。[原文](https://jamanetwork.com/journals/jama/fullarticle/2812936) |
| `SURMOUNT-4-supplement` | 同文 Supplement 2。eTable 2 為導入期，eTable 3 為 efficacy estimand，eTable 7 為心率等安全性量測，eFigure 8 為血壓軌跡。[原文附加資料](https://jamanetwork.com/journals/jama/fullarticle/2812936#supplemental-tab) |
| `SURMOUNT-4-posthoc-PMC-print` | Horn 等，JAMA Internal Medicine，2025 年 11 月 24 日線上、2026 年 2 月卷期。以 PMC 全文與原圖製作本機列印版。Tables 1–2、Figures 1–3，PMID 41284285。[全文與圖表](https://pmc.ncbi.nlm.nih.gov/articles/PMC12645400/) |
| `SURMOUNT-4-posthoc-supplement` | 同文 Supplement 2。eTable 1 列實測與填補人數，eTable 2 分列以 fasting insulin 和 C-peptide 計算的 HOMA2，eFigure 5 為血脂訪視。[原始附錄](https://pmc-oa-opendata.s3.amazonaws.com/PMC12645400.1/jamainternmed-e256112-s002.pdf) |
| `SURMOUNT-MAINTAIN` | Horn 等，The Lancet，2026 年 5 月 12 日線上。期刊版全文。Figures 1–3、Tables 2–3。PMID 42119587，NCT06047548。[期刊 DOI](https://doi.org/10.1016/S0140-6736%2826%2900656-2) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/42119587/) |
| `MAINTAIN-appendix2` | 原始 Supplementary appendix 2。pp. 8–9、Table S3/S4、Figures S3/S9/S10/S11。另核閱的完整方案及統計分析計畫在本機研究底稿中。[Appendix 2](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc2.pdf) · [Appendix 1](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc1.pdf) |
| `SURMOUNT-4-exit-interviews` | Carmichael 等，The Patient，2025。母試驗受試者的質性研究。Table 3 可區分「有提及食慾者」與全部訪談者。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985590/) |
| `MAINTAIN-appetite-OW` | Stanford 等，ObesityWeek 2026，Oral-055。原作者簡報，slides 5–8，預先指定的探索性食慾量表，救援後採末次觀察值填補。此為會議資料。[簡報](https://lillyscience.lilly.com/download/4JQ5sWKlDXlg42xda6QGMO) |
| `MAINTAIN-DXA-OW`、`MAINTAIN-clinical-factors-OW` | ObesityWeek 2026 的原作者會議資料。分別為預先指定 DXA 子研究與維持成功相關因子的事後分析。[DXA](https://lillyscience.lilly.com/download/2xVjagXj3I0QmCX9UvFXCx) · [維持相關因子](https://lillyscience.lilly.com/download/5mUNhGpEatnvSFxyf1JPXW) |
| `STEP1-extension`、`STEP1-supplement` | Wilding 等，Diabetes, Obesity and Metabolism，2022。主文 Table 2、Figure 2C；附錄 Table S1 原檔為 DOCX，另製 PDF 後解析。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9542252/) · [Table S1 原檔](https://pmc-oa-opendata.s3.amazonaws.com/PMC9542252.1/DOM-24-1553-s002.docx) |
| `S-LiTE-exercise-followup` | Jensen 等，eClinicalMedicine，2024。Liraglutide 與監督式運動試驗的停治後追蹤。追蹤流失和不同藥物限制外推。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10965408/) |
| `GLP1-review` | Moiz 等，eClinicalMedicine，2026，PMID 42256676。即提問所附 PII S2589-5370(26)00240-3。Figure 3 提出長期照護構想。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13240724/) |
| `Ceriello-Italy` | Ceriello 等，The Lancet Regional Health – Europe，2026。全文 Methods、Results 及 limitations。研究以連續兩次以上就診未再開 GLP-1 RA 定義停藥，停藥前人時歸於暴露期。[期刊 DOI](https://doi.org/10.1016/j.lanepe.2026.101881) |
| `Gasoyan-Cleveland-publisher-text-print`、`Cleveland-supplement`、`Cleveland-IFSO-slides` | Gasoyan 等，eClinicalMedicine，2026。期刊網頁正文及數表的本機列印版（部分網頁插圖未載入）、出版社補充 DOCX 的 PDF 列印版、作者 IFSO 會議簡報。Table 2 與 Supplementary Tables S27、S30 區分策略估計、組間差與時間點。研究另於 ObesityWeek 報告。[期刊原文](https://www.sciencedirect.com/science/article/pii/S2589537026005742) · [研究機構公告](https://newsroom.clevelandclinic.org/2026/11/14/cleveland-clinic-study-identifies-best-treatment-strategies-for-weight-loss-after-stopping-glp-1-drugs) |

## 延伸來源

- Rosenstock 等在 SURPASS-1 比較用藥末與 4 週安全性追蹤的 HbA1c、FSG 及體重。族群為 T2D，提供較短停藥時窗的外部證據。本機另存 `SURPASS-1-verified-extract` 數值摘錄，原文可由出版社網站閱讀。[期刊原文](https://dom-pubs.onlinelibrary.wiley.com/doi/full/10.1111/dom.15325)
- Ravussin 等以人體 phase 1 試驗評估使用 tirzepatide 期間的能量利用，另有動物實驗。本報告僅採 PubMed 作者摘要可核實的人體結果，未取得此篇的全文 PDF。[作者摘要與 DOI](https://pubmed.ncbi.nlm.nih.gov/40203836/)
- SELECT 的探索性中介分析只用於檢視 Gemini 的因果推論範圍。ADA Obesity Association 的標準用於定位臨床選擇與共同決策。[SELECT 中介分析](https://doi.org/10.1093/eurheartj/ehag524) · [藥物治療標準](https://pmc.ncbi.nlm.nih.gov/articles/PMC12815056/)

## 如何核對

1. 以「GLP-1減重維持期與停藥策略分析 gemini.md」及既有 semaglutide、tirzepatide 資料夾提供關鍵詞和既有文獻。舊資料裡主試驗的部分擷取、舊投影片及 Gemini 敘述均回到本次取得的來源核實。STEP 1 extension 重用既有文獻庫的期刊 PDF。
2. 以 PubMed、Europe PMC、Crossref、期刊、試驗作者的會議資料與參考文獻回查。檢索包含 `SURMOUNT-MAINTAIN tirzepatide`、`SURMOUNT-4 withdrawal cardiometabolic parameters`、`tirzepatide metabolic adaptation energy expenditure`、`SURMOUNT-4 exit interviews`，及兩項 11 月研究的樣本數、作者和 DOI。
3. 另經 Crossref 逐一比對本報告引用的 12 篇研究與綜論之 DOI 及篇名。核對 PDF 首頁標題、作者及研究身分，透過 LlamaParse 產出可搜尋底稿，再以期刊表格和原圖核對關鍵值。材料明列「期刊 PDF」、「本機列印版」、「會議簡報」等版本。檢索曾命中錯誤學科的同名下載檔，已剔除。
4. 體重逐項記載起點、分母、估計方法與救援規則。影像只用來判讀趨勢與訪視時點。事後分層、觀察性研究與會議資料各按其研究設計解讀。原始數字與 Gemini 主張的差異見[查核表](evidence.md)。

[返回維持期臨床分析](README.md)
