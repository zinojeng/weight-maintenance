# 全文、附錄與研究方法

2026-12-06 更新：[14 個研究計畫／18 篇報告的相近設計並排比較](trials-comparison.zh-TW.md)與 [CSV](trials-comparison.zh-TW.csv)。依分組時點與維持策略分為六組；每組補充試驗骨架及關鍵差異。比較表另列原始文獻及數據定位；此增補不代表新增下列本機 PDF／Markdown 收藏或頁數。

本次查核截至 2026 年 12 月 4 日。問題聚焦於曾接受 tirzepatide 且進入體重維持期的成人，直接比較續用、降至每週 5 mg 與撤藥。依臨床問題補查其他 incretin 治療的停藥追蹤、食慾與能量代謝實驗及兩項 2026 年 11 月觀察研究。本次為針對性文獻回顧，並從 ADA 及 EASD 2026 的實際議程、錄影與會議摘要追索相關全文。

## 本機全文索引

研究電腦的「原始PDF」資料夾中，下表每個檔名主幹均對應同名 PDF 與 LlamaParse Markdown。公開讀者可循右欄開啟原文與附錄。圖表摘錄依原文圖號定位；PDF 閱讀器的頁碼可能包含封面。

| 本機檔名主幹 | 來源、版本與查核位置 |
|---|---|
| `SURMOUNT-4` | Aronne 等，JAMA，2023 年 12 月線上、2024 年 1 月刊印。期刊版全文。Table 2 是第 36→88 週體重與腰圍的隨機比較。PMID 38078870，NCT04660643。[原文](https://jamanetwork.com/journals/jama/fullarticle/2812936) |
| `SURMOUNT-4-supplement` | 同文 Supplement 2。eTable 2 為導入期，eTable 3 為 efficacy estimand，eTable 7 為心率等安全性量測，eFigure 8 為血壓軌跡。[原文附加資料](https://jamanetwork.com/journals/jama/fullarticle/2812936#supplemental-tab) |
| `SURMOUNT-4-posthoc-PMC-print` | Horn 等，JAMA Internal Medicine，2025 年 11 月 24 日線上、2026 年 2 月卷期。以 PMC 全文與原圖製作本機列印版。Tables 1–2、Figures 1–3，PMID 41284285。[全文與圖表](https://pmc.ncbi.nlm.nih.gov/articles/PMC12645400/) |
| `SURMOUNT-4-posthoc-supplement` | 同文 Supplement 2。eTable 1 列實測與填補人數，eTable 2 分列以 fasting insulin 和 C-peptide 計算的 HOMA2，eFigure 5 為血脂訪視。[原始附錄](https://pmc-oa-opendata.s3.amazonaws.com/PMC12645400.1/jamainternmed-e256112-s002.pdf) |
| `SURMOUNT-MAINTAIN` | Horn 等，The Lancet，2026 年 5 月 12 日線上。期刊版全文。Figures 1–3、Tables 2–3。PMID 42119587，NCT06047548。[期刊 DOI](https://doi.org/10.1016/S0140-6736%2826%2900656-2) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/42119587/) |
| `MAINTAIN-design` | Horn 等，Obesity 2025，13 頁。§2 與 Table 1 載明原始主要終點、平台與體重保留率定義。[全文](https://doi.org/10.1002/oby.70014) |
| `MAINTAIN-protocol-SAP` | Lancet 原始 Appendix 1，339 頁。含原始及最終 protocol、amendments、統計分析計畫。最終 §6.9.1 的救援表在本版內頁 62（PDF 第 197 頁）。[Appendix 1](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc1.pdf) |
| `MAINTAIN-appendix2` | 原始 Supplementary appendix 2。pp. 8–9、Table S3/S4、Figures S3/S9/S10/S11。完整方案與統計分析計畫見上一列。[Appendix 2](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc2.pdf) · [Appendix 1](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626006562-mmc1.pdf) |
| `SURMOUNT-4-exit-interviews` | Carmichael 等，The Patient，2025。母試驗受試者的質性研究。Table 3 可區分「有提及食慾者」與全部訪談者。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985590/) |
| `MAINTAIN-appetite-OW` | Stanford 等，ObesityWeek 2026，Oral-055。原作者簡報，slides 5–8，預先指定的探索性食慾量表，救援後採末次觀察值填補。此為會議資料。[簡報](https://lillyscience.lilly.com/download/4JQ5sWKlDXlg42xda6QGMO) |
| `MAINTAIN-DXA-OW`、`MAINTAIN-clinical-factors-OW` | ObesityWeek 2026 的原作者會議資料。分別為預先指定 DXA 子研究與維持成功相關因子的事後分析。[DXA](https://lillyscience.lilly.com/download/2xVjagXj3I0QmCX9UvFXCx) · [維持相關因子](https://lillyscience.lilly.com/download/5mUNhGpEatnvSFxyf1JPXW) |
| `STEP1-extension`、`STEP1-supplement` | Wilding 等，Diabetes, Obesity and Metabolism，2022。主文 Table 2、Figure 2C；附錄 Table S1 原檔為 DOCX，另製 PDF 後解析。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9542252/) · [Table S1 原檔](https://pmc-oa-opendata.s3.amazonaws.com/PMC9542252.1/DOM-24-1553-s002.docx) |
| `S-LiTE-exercise-followup` | Jensen 等，eClinicalMedicine，2024。Liraglutide 與監督式運動試驗的停治後追蹤。追蹤流失和不同藥物限制外推。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10965408/) |
| `GLP1-review` | Moiz 等，eClinicalMedicine，2026，PMID 42256676。即提問所附 PII S2589-5370(26)00240-3。Figure 3 提出長期照護構想。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13240724/) |
| `Ceriello-Italy` | Ceriello 等，The Lancet Regional Health – Europe，2026。全文 Methods、Results 及 limitations。研究以連續兩次以上就診未再開 GLP-1 RA 定義停藥，停藥前人時歸於暴露期。[期刊 DOI](https://doi.org/10.1016/j.lanepe.2026.101881) |
| `Gasoyan-Cleveland-publisher-text-print`、`Cleveland-supplement`、`Cleveland-IFSO-slides` | Gasoyan 等，eClinicalMedicine，2026。期刊網頁正文及數表的本機列印版（部分網頁插圖未載入）、出版社補充 DOCX 的 PDF 列印版、作者 IFSO 會議簡報。Table 2 與 Supplementary Tables S27、S30 區分策略估計、組間差與時間點。研究另於 ObesityWeek 報告。[期刊原文](https://www.sciencedirect.com/science/article/pii/S2589537026005742) · [研究機構公告](https://newsroom.clevelandclinic.org/2026/11/14/cleveland-clinic-study-identifies-best-treatment-strategies-for-weight-loss-after-stopping-glp-1-drugs) |

## 肌肉、功能與阻力訓練專題來源

| 本機檔名主幹 | 原始資料與定位 |
|---|---|
| `SURMOUNT-1-DXA` | Look 等，治療期間體組成，Figure 1 與 Results 的 74%／26%。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11965027/) |
| `EMBRAZE` | 第 24 週同時停用 tirzepatide 與 apitegromab／placebo，第 32 週 DXA 與客觀功能。Figure 2B、Extended Data Table 2。[期刊全文](https://doi.org/10.1038/s41591-026-04440-4) |
| `Wong-reduced-frequency` | 混合用藥病例系列，延長間隔後的 BIA 與追蹤選擇，Figures 1、3。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13250739/) |
| `Green-tirzepatide-resistance` | T-REx，Nature Medicine。Table 1、Figures 3–4、Extended Data 的組間估計與客觀肌力。[期刊全文](https://doi.org/10.1038/s41591-026-04752-5) |
| `S-LiTE-supplement` | 作者原始 DOCX，保留原檔、轉製 PDF 後解析。Figure S3A、Table S8 分別標示 lean mass 和 total fat-free mass。[作者附錄](https://pmc-oa-opendata.s3.amazonaws.com/PMC10965408.1/mmc1.docx) |
| `S-LiTE-physical-fitness` | 隨機日至第 52 週的階梯、心肺適能與膝伸肌力測試，Table 2。[體適能全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13388483/) |
| `EWGSOP2` | 歐洲工作小組對肌力、肌肉數量與身體表現的共識，Tables 1–3。[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6322506/) |

七份新增 PDF 共 113 頁，均有逐頁 LlamaParse Markdown。ADA 1676-P 另以原作者會議摘要引用。[ADA 摘要](https://doi.org/10.2337/db26-1676-P) · [肌肉專題](muscle-after-incretin.zh-TW.md)

## 12 月 4 日補入的四份全文

| 使用者檔名主幹 | 期刊版本、頁數與定位 |
|---|---|
| `SURPASS-1 Diabetes Obesity Metabolism - 2023 - Rosenstock - Impact on glycated haemoglobin and body weight changes after stopping` | Rosenstock 等，4 頁期刊研究信函。2023 年線上發表，2024 年卷期。Methods §2、Results §§3.1–3.3、Figure 1。正文敘述第 42 週七點 SMBG 的方向，詳細曲線在另附的 Figure S1C。本機亦保留前次建立的中文數值摘錄 `SURPASS-1-verified-extract`。[期刊全文](https://doi.org/10.1111/dom.15325) |
| `Tirzepatide Ravussin Cell Metabolism 2025` | Ravussin 等，29 頁，含補充資料。Figures 2、4、5 與 PDF p.24 Table S3 可核對人體飲食、減重與能量消耗，以及人體與動物試驗設計的差別。[期刊全文](https://doi.org/10.1016/j.cmet.2025.03.011) |
| `SELECT mediation analysis` | Colhoun 等，European Heart Journal，11 頁。Tables 1–3 分列單一與聯合中介估計；本機另補入 23 頁的 `SELECT-mediation-supplement`，Table S1（p.2）列出各風險因子訪視時程。[期刊全文](https://doi.org/10.1093/eurheartj/ehag524) · [原始附錄](https://pmc-oa-opendata.s3.amazonaws.com/PMC13789446.1/ehag524_supplementary_data.pdf) |
| `ADA Obesity Association 2025` | 31 頁。檔名保留原命名，正式發表於 2026 年 1 月。這是 BMJ Open Diabetes Research & Care 與 ADA 同步刊載的指引。PDF p.19 §2.16、p.22 §2.29a–b。[BMJ 共刊版](https://doi.org/10.1136/bmjdrc-2025-005729) · [ADA 版](https://doi.org/10.2337/doci25-0008) |

## 會議資料與相關原著

| 本機 PDF 或錄影定位 | 證據來源 |
|---|---|
| ADA 4763 與 1706-P、2602-P | 4763 以本機逐字字幕及原場第 64 張擷取畫面定位 Aronne 的營養段落，再以正式指引 §§2.19–2.20 確認證據等級。兩份海報另依期刊與出版社登錄的完整摘要，核對研究起點、中斷定義與單位。[ADA 錄影](https://professionaleducation.diabetes.org/ProductInfo/SOCinObesity) · [1706-P](https://doi.org/10.2337/db26-1706-P) · [2602-P](https://doi.org/10.2337/db26-2602-P) |
| EASD DNSG 48053、`EASD-DNSG-nutrition-review` | 原片 **1:27:54**，保存在 My Passport 的 EASD2026／2026-10-02／48053 場次目錄。以講者畫面、投影片與原聲核對 Mechanick 及 Chiavaroli 兩段。de Paulo 等 16 頁期刊 PDF 用於確認回顧納入人數、飲食背景介入與證據缺口。[EASD 議程](https://virtualcongress.easd.org/pag/session/48053) · [期刊全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13244000/) |
| EASD SO 069 摘要 785、`EASD-785-UK-primary-care` | 以 47902 場次的逐講議程核對講者與主題。210 天分組方式、胃腸道事件率及人年單位取自 Ulrich 等的 13 頁期刊 PDF，見 Methods 與 Results 的 Safety analysis。[EASD 785](https://virtualcongress.easd.org/pag/presentation/269679) · [期刊全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13262276/) |
| ENDO MTP27 原始錄影、校訂逐字稿與投影片 | Garvey 的 *Meet the Professor*，2026-06-15。由 My Passport 原片核對 26:46 口服接續、29:13 降至 5 mg、35:29 減重過度病例，另以 WD_BLACK 的相同逐字稿與投影片索引覆核。[原片定位與講座分析](endo-2026-mtp27.md) · [Endocrine Society 錄影清單](https://www.endocrine.org/-/media/endocrine/files/endo-2026/endo_2026_session_recordings_list-final.pdf) |
| `STEP5` | ENDO 增補 Garvey 等的 Nature Medicine 期刊 PDF，含附加資料共 23 頁，已用 LlamaParse 轉為逐頁 Markdown。Figure 2a 呈現持續使用 semaglutide 至第 104 週的體重曲線，可與 STEP 1 extension 的撤藥曲線對讀。[STEP 5 期刊全文](https://www.nature.com/articles/s41591-022-02026-4) |
| ADA 原場錄影 4763、4890 | 以 ADA 本機議程、兩場 SRT 與投影片定位，對照 [ADA 4763](https://events.diabetes.org/live/player/4763)、[ADA 4890](https://events.diabetes.org/live/player/4890)。另核對 [ADA 1676-P 正式摘要](https://doi.org/10.2337/db26-1676-P)。 |
| `ATTAIN-MAINTAIN` | Nature Medicine，25 頁。ADA 4763 討論的口服接續試驗。主要終點見 Results 平台亞組，另見 Figures 2–3 的支持性分析。[期刊全文](https://www.nature.com/articles/s41591-026-04386-7) |
| `BELIEVE`、`BELIEVE-EASD-abstract` | 31 頁期刊全文與 1 頁 EASD 原始摘要。第 72 週以後資料另核對原講者投影片。EASD 議程 47805，presentation 269003。[期刊全文](https://www.nature.com/articles/s41591-026-04204-0) · [撤藥報告與投影片](https://www.lilly.com/hcp/congresses/easd-2026/believe-study-extension) |
| `OCTANE-EASD-abstract` | 1 頁長幅 PDF，含作者摘要與海報。EASD 議程 48032，presentation 270561。本回顧引用的是會議階段的研究結果。[原始摘要與海報](https://sciencehub.novonordisk.com/congresses/easd2026/aronne.html) |
| `COURAGE-Lancet`、`COURAGE-appendix` | EASD S46，Rosenstock 分講原圖 0040／0043；正式期刊版主文 17 頁（Figure 4）、原始 501 頁附錄（Table S2、protocol §5.1.4）。主文與附錄按原頁碼分檔。[期刊原文](https://doi.org/10.1016/S0140-6736%2826%2901953-7) · [原始附錄](https://ars.els-cdn.com/content/image/1-s2.0-S0140673626019537-mmc1.pdf) |
| `SP21-DiRECT5y`、`SP21-LookAHEAD-PMC-print` | SP21 中 Clément 引用的兩項人體研究。前者是 Glasgow 校方保存的期刊 PDF；後者為 PMC 全文、數表與三張原圖的本機列印版。記錄 remission 時核對五年延伸樣本，記錄 A1c 軌跡時核對 Look AHEAD 的事後分群。[DiRECT](https://eprints.gla.ac.uk/315287/7/315287.pdf) · [Look AHEAD](https://pmc.ncbi.nlm.nih.gov/articles/PMC4955927/) |
| `EASD-LOX` | 與 LBA 58 同題的期刊原著，使用小鼠體重循環與細胞模型研究脂肪組織 stiffness，並含人體橫斷相關資料。[Zhu 等，Journal of Lipid Research](https://pmc.ncbi.nlm.nih.gov/articles/PMC13571246/) |
| `SO058-EASD-707` | 1 頁 EASD 會議原摘要。Espinoza Peralta 等，墨西哥 T2D 單組世代，以換藥當天為起點評估四個月體重與 HbA1c 的變化。[原始摘要](https://easddistribute.m-anage.com/from.storage?image=DRQMKAdip9FzW2MCANbX42tiPECAMyqzzyjPHTu4d12MPu6VS5dZukM6KGdI-dFN0) |
| `SO-EASD-809` | Manzano 等，SO 072。大鼠接受 semaglutide 28 天，再停藥 28 天，研究體重、體組成與菌相；兩個時段的百分比各以該時段起點為基準。[原始摘要 PDF](https://easddistribute.m-anage.com/from.storage?image=DRQMKAdip9FzW2MCANbX44KTA-ZXuaISPQpQI8aWfc-Gk7YnQgazxP2mGLRXbVVi0) |
| EASD 原場錄影 47785 | 2026-10-02。02:27–02:34 的開場音訊確認 Shahrad Taheri 臨時取消。Soo Lim 在 05:45–07:15 展示韓國 semaglutide 世代的設計、體重和未發表的體組成資料。議程 ID 與原片畫面均已核對。[EASD 原議程](https://virtualcongress.easd.org/pag/session/47785) · [會議錄影](https://library.virtual-meeting.org/1/library/session/6128) |

本機以 ADA 分場議程、字幕及擷取投影片定位講者內容。EASD 的官方議程快照含 512 筆場次、3,185 筆報告登錄（含同一研究重複登錄），以停藥、減量、換藥、維持與候選試驗名搜尋，再檢視對應原檔。初次增補包含使用者提供的四份全文（75 頁）。依 87 場索引追查 SP21 與其他場次後，再加入對應原著、作者補充資料及會議摘要。用 PDF 實際頁數、逐頁 Markdown 標記與解析完成紀錄核對。截至 12 月 4 日，全庫累計 **35 對 PDF／Markdown、1,033 頁**，其中 COURAGE 的原始附錄含完整 protocol 與統計計畫，共 501 頁。本機清單逐項記錄來源、圖表定位及 SHA-256。[會議時間碼、數據及解讀](conference-2026.md) · [SP21 與 COURAGE 的決策分析](maintenance-decisions.md)

12 月 5 日依 ENDO MTP27 增補 STEP 5，逐頁核對後，全庫累計 **36 對 PDF／Markdown、1,056 頁**。ENDO 場次另以原始錄影、校訂逐字稿、帶時間碼的畫面及官方議程交叉核對。[ENDO 講座整理](endo-2026-mtp27.md)

12 月 6 日增補兩篇 EASD 相關期刊全文，LlamaParse 逐頁核對後，全庫累計 **38 對 PDF／Markdown、1,085 頁**。ADA 1706-P、2602-P 以會議摘要引用，另存於本機資料夾，未計入全文頁數。[ADA 與 EASD 的新增比較](conference-2026.md#nutrition-and-discontinuation)

Wang 等的停用 semaglutide 研究僅取得期刊摘要，人體部分是 28 名女性的單組追蹤。該文另做雌鼠實驗；本回顧將其與 Manzano 的大鼠會議摘要分別引註。Wang 未列入上列本機全文數。[Wang 等，期刊摘要](https://doi.org/10.1111/dom.70571)

## 如何核對

1. 以「GLP-1減重維持期與停藥策略分析 gemini.md」及既有 semaglutide、tirzepatide 資料夾提供關鍵詞和既有文獻。舊資料裡主試驗的部分擷取、舊投影片及 Gemini 敘述均回到本次取得的來源核實。STEP 1 extension 重用既有文獻庫的期刊 PDF。
2. 以 PubMed、Europe PMC、Crossref、期刊、試驗作者的會議資料與參考文獻回查。檢索包含 `SURMOUNT-MAINTAIN tirzepatide`、`SURMOUNT-4 withdrawal cardiometabolic parameters`、`tirzepatide metabolic adaptation energy expenditure`、`SURMOUNT-4 exit interviews`，及兩項 11 月研究的樣本數、作者和 DOI。
3. 首輪以 Crossref 比對 12 篇研究與綜論之 DOI 及篇名。增補資料另核對期刊版本、原始摘要或會議議程。核對 PDF 首頁標題、作者及研究身分，透過 LlamaParse 產出可搜尋底稿，再以期刊表格和原圖核對關鍵值。材料明列「期刊 PDF」、「本機列印版」、「會議簡報」等版本。檢索曾命中錯誤學科的同名下載檔，已剔除。
4. 體重逐項記載起點、分母、估計方法與救援規則。影像只用來判讀趨勢與訪視時點。事後分層、觀察性研究與會議資料各按其研究設計解讀。原始數字與 Gemini 主張的差異見[查核表](evidence.md)。

[返回維持期臨床分析](README.md)
