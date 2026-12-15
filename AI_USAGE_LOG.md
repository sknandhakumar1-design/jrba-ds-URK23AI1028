# AI_USAGE_LOG — LearnSphere Data Science Project

**Student:** Nandhakumar (`URK23AI1028`) | **Role:** Data Scientist  
**Repository:** https://github.com/sknandhakumar1-design/jrba-ds-URK23AI1028 (`main` @ `7d48d30077582b08929f19d2895eb03c5c5d0dd4`)  
**Companion Workbook:** `DS_URK23AI1028_AI_Log.xlsx` (`AI_Log`, `Reflection_Draft`, `Code_Comment_Mapping` tabs)

---

## 1. Verified AI Interactions (`7` Authentic Entries Covering Tasks 1–5)

| S.No | Task | AI tool | Prompt I typed | What AI gave (1–2 lines) | How I checked it | Correct? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Task 1 | Antigravity AI | `[VERIFIED - transcript.jsonl lines 1 & 59]:` `"# MASTER IMPLEMENTATION PROMPT - JRBA DATA SCIENTIST TASK 1 / Act as a Senior Data Scientist... implement Task 1: Clean the Order Data and Answer Business Questions (20 Marks)..."` | Generated `analysis.py` (`R1`–`R8`, KPIs, SQLite `run_queries`, charts), `queries.sql`, `tests/test_task1.py`, and Task 1 PDF/XLSX; initial `plot_late_by_courier` lacked an all-`NaN` guard for `max_rate`. | Fixed `NaN`/`max_rate` guard, ran `python analysis.py` (`1212->1196`, `Rs 2926610`, `65.3%`, `13.0%`), checked all 4 SQL queries, and ran `python -m pytest tests/test_task1.py -v` (`4 passed`). | Partly |
| 2 | Task 2 | Antigravity AI | `[VERIFIED - transcript.jsonl line 132]:` `"# TASK 2 - PROFESSIONAL IMPLEMENTATION PROMPT / ## JRBA Data Scientist \| Nesavu Handlooms \| Checkout A/B Testing / Act as a Senior Data Scientist... Implement Task 2 completely..."` | Generated `abtest.py`, `CleaningNotebook.py`, `tests/test_abtest.py`, and Task 2 deliverables; initial dry-run computed Bonferroni from unrounded device p-values (`0.0004`/`0.4028`) instead of rounded `p_value` (`0.0003`/`0.4029`). | Aligned `segment_report` to rounded `p_value * n_segments`, ran `python abtest.py` (`SRM p=0.8162`, `Lift=+0.75 pp`, `p=0.0038`, `Welch p=0.5886`), verified 24,000-row equality, and ran `pytest tests/test_abtest.py` (`5 passed`). | Partly |
| 3 | Task 3 | Antigravity AI | `[VERIFIED - transcript.jsonl line 196]:` `"# TASK 3 - COMPLETE IMPLEMENTATION, VALIDATION & SUBMISSION / ## JRBA Data Scientist Assessment \| LearnSphere \| Forecasting & Interpretation / Act as a **senior Python data scientist..."` | Installed `statsmodels`, generated `forecast.py`, `tests/test_forecast.py`, and Task 3 notebook/charts/PDFs; initial `out/forecast.png` had `'Test Start'` overlapping the `714` peak and `Chart4` had legend overlap at `2025-10-15`. | Visually inspected all PNGs via `read_file` to fix text/legend placement, ran `python forecast.py` (`R2=0.965`, `MAE 11.2 vs 94.1`, `Pongal=721`, `PI 680-761`), executed notebook cells, and ran `pytest tests/test_forecast.py` (`5 passed`). | Partly |
| 4 | Task 4 | Antigravity AI | `[VERIFIED - transcript.jsonl line 280]:` `"# TASK 4 - PROFESSIONAL DEBUGGING, TEST-DRIVEN DEVELOPMENT & VERSION CONTROL / ## JRBA Section 2 \| Data Scientist \| Nesavu Handlooms \| LearnSphere..."` | Reproduced all 6 bugs via TDD, fixed `stats_utils.py` in 6 `Fix:` commits (`14e6206`..`deb963e`), added `tests/test_ds.py` and CI; initial `test_forecast_baseline_what_if_and_cli` draft resolved a relative CSV path after `monkeypatch.chdir(tmp_path)`. | Caught `chdir`/path ordering bug during code review before execution, anchored `weekly_path` to `__file__`, ran `python -m pytest -v` (`29 passed`), and verified green CI run `49572926573` (superseded by `49602789432`). | Partly |
| 5 | Task 2 | ChatGPT | `"Explain a p-value and a 95% confidence interval to a shop owner, using this result: conversion 3.88% vs 4.63%, 95% CI +0.24 to +1.27 percentage points, p = 0.0038. Do not use formulas. Explain what this means for the business decision."` | Explained the `+0.75 pp` conversion improvement, statistical evidence (`p = 0.0038`), and `95% CI` (`+0.24 to +1.27 pp`). Recommended Version B for conversion while noting revenue per user was not significantly different. | Verified against `abtest.py` (`rate_a=0.0388`, `rate_b=0.0463`, `diff=0.0075`, `ci_low=0.0024`, `ci_high=0.0127`, `p_value=0.0038`; `revenue_test`: `mean_a=78.45`, `mean_b=81.56`, `p_value=0.5886`) and `AB_TEST_MEMO.md`. | Yes |
| 6 | Task 3 | ChatGPT | `"In our weekly orders model, why does the advertising spend coefficient drop from 13.084 without the festival variable to 5.157 when festival is included, and what does that mean for Mr. Senthil Kumar's advertising budget? Explain in simple business language without formulas."` | Explained that omitting festival periods causes advertising to absorb festival demand, whereas including `festival` reduces `ad_spend_k` from `13.084` to `5.157`, representing association rather than proven causation. | Verified against `forecast.py` (`FORMULA ad_spend_k=5.157, festival=181.825` vs `NO_FESTIVAL ad_spend_k=13.084`) and `data/weekly_orders.csv` (`14` festival weeks avg `646.57` orders & `Rs 24.51k` ad spend vs `90` regular weeks avg `356.99` orders & `Rs 10.14k` ad spend). | Yes |
| 7 | Task 5 (COTPOT) | Antigravity AI | `[VERIFIED - transcript.jsonl line 460]:` `"# MASTER PROMPT - COMPLETE TASK05 PREDICTION MODEL & TASK06 REPORT AND PRESENTATION / Act as a Senior Data Scientist... Complete these two currently empty directories: 1. Task05_PredictionModel/ 2. Task06_ReportAndPresentation/..."` | Generated `Task05_PredictionModel.py` (2 baselines + 3 OLS candidates, 4-fold CV + 16-week holdout, 6 self-tests, 2 PNGs) and Task05/Task06 PDFs & 15-slide PPTX. | Ran `Task05_PredictionModel.py` from root (`holdout MAE=11.23`, `RMSE=13.78`, `MAPE=2.58%`, `CV MAE=20.88`, `6/6` self-tests `PASS`), visually inspected PNGs, verified 15 PPTX slides, and verified green CI run `49602789432`. | Yes |

---

## 2. Complete Code-Comment Mapping (`44 / 44` Markers Matched)

| File Path | Marker Count | Lines | Mapped `AI_Log` Entry | Status |
| :--- | ---: | :--- | :--- | :--- |
| `analysis.py` | 8 | 24, 48, 126, 165, 190, 220, 262, 325 | `S.No 1` (Task 1) | MATCHED |
| `queries.sql` | 1 | 1 | `S.No 1` (Task 1) | MATCHED |
| `tests/test_task1.py` | 4 | 15, 34, 45, 77 | `S.No 1` (Task 1) | MATCHED |
| `abtest.py` | 6 | 26, 56, 65, 126, 145, 188 | `S.No 2` (Task 2) | MATCHED |
| `Task02_DataCleaning/URK23AI1028_Nandhakumar_DataScientist_Task02_CleaningNotebook.py` | 1 | 29 | `S.No 2` (Task 2) | MATCHED |
| `tests/test_abtest.py` | 3 | 14, 54, 97 | `S.No 2` (Task 2) | MATCHED |
| `forecast.py` | 7 | 23, 48, 73, 99, 136, 158, 236 | `S.No 3` (Task 3) | MATCHED |
| `tests/test_forecast.py` | 5 | 14, 33, 53, 89, 121 | `S.No 3` (Task 3) | MATCHED |
| `tests/test_ds.py` | 2 | 89, 113 | `S.No 4` (Task 4) | MATCHED |
| `Task05_PredictionModel/URK23AI1028_Nandhakumar_DataScientist_Task05_PredictionModel.py` | 7 | 32, 67, 102, 129, 220, 275, 338 | `S.No 7` (Task 5 COTPOT) | MATCHED |
| **Total** | **44** | — | — | **44 / 44 MATCHED** |

---

## 3. Approved Three-Line Reflection (Student-Authored)

1. **Where AI helped me most:** AI helped me accelerate the development of the LearnSphere data science pipeline, including data cleaning, SQL analysis, A/B testing, forecasting, and automated testing. It also helped me understand statistical results and structure the project into maintainable modules.
2. **One mistake or weak answer caught:** I identified an incorrect Bonferroni-adjusted p-value caused by rounding differences, overlapping chart labels, and a relative-path issue in a test. I caught these through independent numerical checks, visual inspection, and pytest execution before accepting the results.
3. **What I will do differently next time:** I will use more focused prompts, record AI interactions immediately, and independently verify every generated calculation, code change, chart, and statistical conclusion before including it in a final submission.

---

## 4. Evidence Gaps & External Manual Actions

- **Full verbatim text of multi-part prompts (`S.No 1, 2, 3, 4, 7`):** Stored in full (`~4,068–4,100` chars) in `transcript.jsonl`; Excel/Markdown cells display exact verbatim openings for readability.
- **External Google Sheet `DS_URK23AI1028_AI_Log`:** Import `DS_URK23AI1028_AI_Log.xlsx` manually into Google Drive (`AI_Log` as first tab) — no Google Sheets plugin is connected locally.
