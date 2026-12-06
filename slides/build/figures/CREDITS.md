# 簡報引用原文圖表的出處與授權

本資料夾的 18 張 PNG 由 `slides/build/crop_figures.py` 自原文 PDF（或 PMC 提供的原圖檔）裁出，供 `slides/build/deck.py` 使用。

## 處理方式

- 只裁出圖本身或其中的分圖，不重畫、不加註、不改數值與標示。
- 存檔時以 2.8 倍解析度轉成點陣圖，並把顏色數減到 200 色以縮小檔案；圖的內容沒有更動。
- 每張投影片在圖的正下方標示作者、期刊、圖號與授權；簡報末尾另有「原文圖表的出處與授權」一張。
- 保留所有權利的文章（JAMA、Lancet、NEJM、Diabetes Care、Cell Metabolism 等）不裁圖，改在 `deck.py` 依原文報告的數值重繪，並在投影片的資料來源列註明「依報告數值重繪」。

## 圖檔清單

| 檔名 | 原文 | 圖號 | 授權 | 使用的投影片 |
| --- | --- | --- | --- | --- |
| `step1ext-fig1a.png` | Wilding JPH, et al. Diabetes Obes Metab 2022;24:1553–64. doi:10.1111/dom.14725 | Figure 1A | CC BY | STEP 1 延伸：停治 52 週後回升約三分之二的減重 |
| `step1ext-fig2.png` | 同上 | Figure 2（A–D 全圖） | CC BY | STEP 1 延伸：同一群人，各項指標的恢復程度並不同步 |
| `step5-fig2.png` | Garvey WT, et al. Nat Med 2022;28:2083–91. doi:10.1038/s41591-022-02026-4 | Figure 2 | CC BY 4.0 | STEP 5：持續 semaglutide 104 週 |
| `attain-design.png` | Aronne LJ, et al. Nat Med 2026. doi:10.1038/s41591-026-04386-7 | Extended Data Fig. 6 | CC BY 4.0 | ATTAIN-MAINTAIN：注射治療 72 週後轉換口服 orforglipron |
| `attain-fig2a.png` | 同上 | Fig. 2a | CC BY 4.0 | 轉換口服 orforglipron：平台者保留 74.7% 與 79.3% |
| `attain-fig3a.png` | 同上 | Fig. 3a | CC BY 4.0 | 同上 |
| `attain-ed1.png` | 同上 | Extended Data Fig. 1 | CC BY 4.0 | 備用｜ATTAIN-MAINTAIN：保留 ≥80% 減重者的比例與安全性 |
| `direct5y-fig2.png` | Lean MEJ, et al. Lancet Diabetes Endocrinol 2024;12:233–46. doi:10.1016/S2213-8587(23)00385-6 | Figure 2 | CC BY 4.0 | DiRECT：緩解率 46% → 36% → 13% |
| `ceriello-fig2.png` | Ceriello A, et al. Lancet Reg Health Eur 2026;101881. doi:10.1016/j.lanepe.2026.101881 | Figure 2 | CC BY 4.0 | 降階治療前先確認：該藥物仍承擔哪些適應症 |
| `surpass1-fig1.png` | Rosenstock J, et al. Diabetes Obes Metab 2024;26:396–9. doi:10.1111/dom.15325 | Figure 1（A–D 全圖） | CC BY-NC-ND 4.0 | SURPASS-1：停用 tirzepatide 4 週，血糖回升先於體重 |
| `jamaim-weight.png` | Horn DB, et al. JAMA Intern Med 2026;186:157–67. PMC12645400 | Figure 1A | CC BY-NC-ND 4.0 | SURMOUNT-4 事後分析：回升程度與代謝效益的消退 |
| `jamaim-sbp.png` | 同上 | Figure 2A | CC BY-NC-ND 4.0 | SURMOUNT-4 分層曲線：收縮壓持續上升，HbA1c 先升後回落 |
| `jamaim-hba1c.png` | 同上 | Figure 3A | CC BY-NC-ND 4.0 | 同上 |
| `slite-fig3ab.png` | Jensen SBK, et al. eClinicalMedicine 2024;69:102475. doi:10.1016/j.eclinm.2024.102475 | Figure 3A–B | CC BY-NC-ND 4.0 | S-LiTE 停治後一年：曾接受運動介入者回升較少 |
| `slite-design.png` | 同上 | Figure 1（節錄設計示意部分） | CC BY-NC-ND 4.0 | 同上 |
| `maintain-design-fig1.png` | Horn DB, et al. Obesity 2025. doi:10.1002/oby.70014（SURMOUNT-MAINTAIN 設計論文） | Figure 1 | CC BY | MAINTAIN 詳解｜救援治療的規則：誰、何時、用什麼劑量 |
| `embraze-fig2b.png` | Pratley RE, et al. Nat Med 2026;32:2673–8. doi:10.1038/s41591-026-04440-4（EMBRAZE） | Fig. 2b（節錄 b 分圖） | CC BY 4.0 | 肌肉專題｜EMBRAZE：停藥 8 週，lean mass 回升而肌力未跟上 |
| `trex-fig3.png` | Green DJ, et al. Nat Med 2026. doi:10.1038/s41591-026-04752-5（T-REx） | Fig. 3（a–d 全圖） | CC BY-NC-ND 4.0 | 肌肉專題｜T-REx：用藥期間加阻力訓練，肌量仍下降、肌力上升 |

## 使用前請留意

- **CC BY／CC BY 4.0**（STEP 1 延伸、STEP 5、ATTAIN-MAINTAIN、DiRECT 五年、Ceriello、SURMOUNT-MAINTAIN 設計論文、EMBRAZE）：可再利用，須標示出處與授權；簡報已逐圖標示。`embraze-fig2b.png` 只取 Fig. 2 的 b 分圖，CC BY 4.0 允許節錄，圖下已註明。
- **CC BY-NC-ND 4.0**（SURPASS-1 停藥追蹤、SURMOUNT-4 事後分析、S-LiTE 停治後追蹤、T-REx，共 7 張）：只限非商業使用，且不得改作。`trex-fig3.png` 是整張 Fig. 3，沒有裁出局部。
  - 學術演講、院內教學屬非商業使用。若簡報會用在廠商贊助的場次、收費課程或出版品，請先取得出版者授權，或改用依數值重繪的版本。
  - 其中 `jamaim-*.png`（各取多分圖中的 A 圖）與 `slite-design.png`（節錄 Figure 1 的一部分）是從原圖裁出局部。裁切是否構成「改作」各方解讀不一；若主辦單位要求嚴格，請改放整張原圖或向出版者確認。
- 授權條款依各文章 PDF 首頁或文末的授權聲明登錄；若出版者日後更改授權，以出版者網頁為準。

## 依數值重繪、未裁原圖的研究

SURMOUNT-4（JAMA 2024）、SURMOUNT-MAINTAIN（Lancet 2026，含 Appendix 2 Table S4；ObesityWeek 2026 的 DXA 次研究與食慾量表報告，會議投影片由原作者保留權利，只取原圖已標示的數值）、COURAGE（Lancet 2026）、Look AHEAD（Obesity 2014、Diabetes Care 2016）、STEP 4（JAMA 2021）、STEP 1（NEJM 2021）、SELECT（Nat Med 2024）、SURMOUNT-1 三年（NEJM 2025）、Bunck 等（Diabetes Care 2009、2011）、Cleveland Clinic 目標試驗模擬（eClinicalMedicine 2026）、SURMOUNT-1 DXA 次研究（Diabetes Obes Metab 2025）、T-REx 的三項最大肌力（Nat Med 2026，Table 1）、S-LiTE 停治後的體組成（eClinicalMedicine 2024，Table S8）。

重繪的圖只呈現論文內文、表格或補充資料已報告的時間點與估計值，沒有描繪中間的時間點。
