# LearnSphere — Data Science Project

## Student Information

- **Student Name:** Nandhakumar
- **Register Number:** URK23AI1028
- **College:** KARUNYA INSTITUTE OF TECHNOLOGY AND SCIENCES
- **Department:** Artificial Intelligence and Data Science Engineering
- **Job Role:** DataScientist
- **Project Name:** LearnSphere (Business Scenario: Nesavu Handlooms)
- **GitHub Repository:** https://github.com/sknandhakumar1-design/jrba-ds-URK23AI1028

## Project Overview

This repository implements the COTPOT Job Role Based Assessment (JRBA), Section 2 — Data Scientist, for **Nesavu Handlooms**. It delivers an end-to-end, reproducible analytics suite spanning raw e-commerce order cleaning and SQL reporting, checkout A/B experiment evaluation, weekly demand forecasting and predictive modeling, test-driven statistical debugging with GitHub Actions CI, and executive reporting.

## Business Objectives

1. **Order Cleaning & Operations Analytics (Task 1):** Standardize dirty 2025 order logs (`data/orders.csv`), compute revenue and retention KPIs, answer business queries in SQLite, and explain courier late-delivery reversals (Simpson's Paradox).
2. **Checkout A/B Testing (Task 2):** Validate randomization (`SRM`) and statistical power on `data/experiment.csv`, test conversion lift and revenue-per-visitor impact of the new one-page checkout, and evaluate device segments with multiple-comparison correction.
3. **Weekly Demand Forecasting & Driver Analysis (Tasks 3 & 5):** Split `data/weekly_orders.csv` chronologically to forecast weekly orders, compare models against trailing baselines, quantify omitted-variable confounding between advertising and festivals, and project Pongal 2026 capacity intervals.
4. **Statistical Software Reliability & Responsible AI (Tasks 4 & 5 JRBA):** Fix six statistical helper bugs in `stats_utils.py` using test-driven development (`BUGS.md`), verify with automated `pytest` + CI, and maintain a verified `AI_Log`.

## Project Architecture

```text
URK23AI1028_Nandhakumar_DataScientist_LearnSphere/
├── .github/workflows/tests.yml
├── .gitignore
├── AB_TEST_MEMO.md
├── BUGS.md
├── README.md
├── requirements.txt
├── analysis.py
├── abtest.py
├── forecast.py
├── queries.sql
├── stats_utils.py
├── data/
│   ├── orders.csv
│   ├── experiment.csv
│   └── weekly_orders.csv
├── out/                                  # Auto-generated at runtime (ignored by git)
├── tests/
│   ├── test_task1.py
│   ├── test_abtest.py
│   ├── test_forecast.py
│   └── test_ds.py
├── Task01_DatasetUnderstandingAndPlan/
├── Task02_DataCleaning/
├── Task03_ExplorationAndCharts/
├── Task04_GroupComparisonAndFinding/
├── Task05_PredictionModel/
└── Task06_ReportAndPresentation/
```

## Task-wise Deliverables

- **`Task01_DatasetUnderstandingAndPlan/`:** `URK23AI1028_Nandhakumar_DataScientist_Task01_DatasetOverview.pdf`, `URK23AI1028_Nandhakumar_DataScientist_Task01_DataDictionary.xlsx`, `URK23AI1028_Nandhakumar_DataScientist_Task01_AnalysisQuestionsAndProblemStatement.pdf`, and `Supporting_Evidence/` (profiling, cleaning rules, SQL outputs, chart PNGs, validation evidence).
- **`Task02_DataCleaning/`:** `URK23AI1028_Nandhakumar_DataScientist_Task02_CleanedDataset.csv`, `URK23AI1028_Nandhakumar_DataScientist_Task02_DataCleaningLog.xlsx`, `URK23AI1028_Nandhakumar_DataScientist_Task02_CleaningNotebook.py`, and `URK23AI1028_Nandhakumar_DataScientist_Task02_CleaningExplanation.pdf`.
- **`Task03_ExplorationAndCharts/`:** `URK23AI1028_Nandhakumar_DataScientist_Task03_ExplorationNotebook.ipynb`, `URK23AI1028_Nandhakumar_DataScientist_Task03_FourCharts.pdf`, `URK23AI1028_Nandhakumar_DataScientist_Task03_ChartObservations.pdf`, `URK23AI1028_Nandhakumar_DataScientist_Task03_ForecastExplanation.pdf`, and `Supporting_Evidence/` (4 PNG charts and AI log notes).
- **`Task04_GroupComparisonAndFinding/`:** `URK23AI1028_Nandhakumar_DataScientist_Task04_GroupComparison.xlsx`, `URK23AI1028_Nandhakumar_DataScientist_Task04_CompletionAndStudyHoursFindings.pdf`, and `Supporting_Evidence/URK23AI1028_Nandhakumar_DataScientist_Task04_AILogNotes.md`.
- **`Task05_PredictionModel/`:** `URK23AI1028_Nandhakumar_DataScientist_Task05_PredictionModel.py`, `URK23AI1028_Nandhakumar_DataScientist_Task05_PredictionTestEvidence.pdf`, `URK23AI1028_Nandhakumar_DataScientist_Task05_ModelExplanation.pdf`, and `Supporting_Evidence/` (holdout & residual PNG charts).
- **`Task06_ReportAndPresentation/`:** `URK23AI1028_Nandhakumar_DataScientist_Task06_FinalReport.pdf`, `URK23AI1028_Nandhakumar_DataScientist_Task06_Recommendations.pdf`, `URK23AI1028_Nandhakumar_DataScientist_Task06_Presentation.pptx`, `URK23AI1028_Nandhakumar_DataScientist_Task06_WrittenWalkthrough.pdf`, and `URK23AI1028_Nandhakumar_DataScientist_Task06_JRBAExecutiveReport.md`.

## Technology Stack

- **Core JRBA Runtime Dependencies (`requirements.txt`):** Python `3.12`, `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `pytest`, plus Python standard library (`sqlite3`, `math`, `statistics.NormalDist`).
- **Offline Document-Generation Tools (preparation only, not imported by runtime modules):** `reportlab`, `openpyxl`, `python-pptx`.
- **CI / Automation:** GitHub Actions (`actions/checkout@v5`, `actions/setup-python@v6`).

## Environment Setup

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## How to Run the Project

| Task | Command | Purpose |
| :--- | :--- | :--- |
| Task 1 | `python analysis.py` | Data cleaning, KPIs, SQL analysis and charts |
| Task 2 | `python abtest.py` | Checkout A/B test analysis |
| Task 3 | `python forecast.py` | Weekly order forecasting |

**Additional Verified Execution Commands (from repository root):**

```bash
# Run Task 5 separate predictive modeling & self-validation pipeline
python Task05_PredictionModel/URK23AI1028_Nandhakumar_DataScientist_Task05_PredictionModel.py

# Run the complete automated test suite
python -m pytest -v
```

## Key Results

- **Task 1 (`analysis.py`):** `1,212` raw rows → `1,196` clean rows (`12` duplicate IDs and `4` invalid quantities removed); Revenue **Rs 2,926,610**, AOV **Rs 2,447.00**, Repeat customers **65.3%**, Late deliveries **13.0%**, Return rate **5.9%**. Courier analysis exposed **Simpson's Paradox** (overall Vel Couriers `10.8%` vs. SwiftShip `15.9%`, yet SwiftShip has lower late rates in every individual zone).
- **Task 2 (`abtest.py`):** `A = 12,018` vs. `B = 11,982` (`SRM p = 0.8162`; required `n = 10,317`). Conversion improved from **3.88%** to **4.63%** (**+0.75 pp**, 95% CI **+0.24 to +1.27 pp**, `z = 2.896`, **`p = 0.0038`**). Revenue per user (`Rs 78.45` vs. `Rs 81.56`) was not statistically significant (`Welch p = 0.5886`). Bonferroni-adjusted device p-values: Android `0.0003`, Desktop `0.4029`, iOS `0.1152`.
- **Task 3 (`forecast.py`):** `104` weeks (`88`/`16` split starting `2025-09-08`), `R-squared = 0.965`, Model `MAE = 11.2` (`MAPE = 2.6%`) vs. 8-week baseline `MAE = 94.1` (`MAPE = 19.6%`). Advertising coefficient shifted from **5.157** (with `festival`) to **13.084** (`NO_FESTIVAL`). Pongal 2026 planning forecast: **721 orders** (**95% PI: 680–761**).
- **Task 4 (`stats_utils.py`, `BUGS.md`):** All six bugs fixed individually across commits `14e6206`..`deb963e`.
- **Task 5 (`Task05_PredictionModel.py`):** Selected Additive OLS (`MAE = 11.23`, `RMSE = 13.78`, `MAPE = 2.58%`, 4-fold expanding CV `MAE = 20.88`) over Interaction OLS (`AIC = 787.64`) and ARX Lag-1 (`holdout MAE = 12.57`). All 6 self-validation checks passed.

## Testing and Continuous Integration

- **Local Test Suite:** `29 passed` across `tests/test_task1.py` (4), `tests/test_abtest.py` (5), `tests/test_forecast.py` (5), and `tests/test_ds.py` (15).
- **GitHub Actions CI (`.github/workflows/tests.yml`):** Automatically installs `requirements.txt` on `ubuntu-latest` (`Python 3.12`) and runs `python -m pytest -v`. Verified green run on commit `7d48d30077582b08929f19d2895eb03c5c5d0dd4`: [Workflow Run #49602789432](https://github.com/sknandhakumar1-design/jrba-ds-URK23AI1028/actions/runs/49602789432).

## Responsible AI Use

All AI assistance was audited against `transcript.jsonl` and repository code comments (`44/44` `# AI-assisted` / `-- AI-assisted` markers across `10` files matched). Seven authentic entries (5 Antigravity implementation sessions across Tasks 1–5 + 2 ChatGPT conceptual explanations verified against `abtest.py`, `forecast.py`, and `data/weekly_orders.csv`) and a student-approved 3-line reflection are recorded in [`AI_USAGE_LOG.md`](AI_USAGE_LOG.md) and formatted for Google Sheets upload in `DS_URK23AI1028_AI_Log.xlsx`.

## Demo / Written Walkthrough

- **COTPOT Written Walkthrough:** [`Task06_ReportAndPresentation/URK23AI1028_Nandhakumar_DataScientist_Task06_WrittenWalkthrough.pdf`](Task06_ReportAndPresentation/URK23AI1028_Nandhakumar_DataScientist_Task06_WrittenWalkthrough.pdf) covers end-to-end execution of Tasks 1–5 (supplemental COTPOT deliverable; does **not** replace the separate JRBA 3-minute MP4 demo).
- **JRBA 3-Minute MP4 Demo Recording Script & Checklist:** [`Task06_ReportAndPresentation/URK23AI1028_Nandhakumar_DataScientist_Task06_DemoRecordingScriptAndChecklist.md`](Task06_ReportAndPresentation/URK23AI1028_Nandhakumar_DataScientist_Task06_DemoRecordingScriptAndChecklist.md) — **MANUAL ACTION REQUIRED** by student to record `.mp4` and upload to Google Drive.

## Limitations and Future Improvements

- **Observational Confounding:** Weekly order regression measures historical associations; controlled non-festival ad spend tests are needed to isolate causal advertising ROI.
- **Missing Operational Telemetry:** Order and experiment logs lack shipping fees, stockout events, and browser/OS funnel drop-offs.
- **Interval Planning:** Forecasts carry uncertainty (e.g., `680–761` orders for Pongal week 107) and should be monitored continuously as new 2026 weekly actuals arrive.

## Submission Links

- **GitHub Repository:** https://github.com/sknandhakumar1-design/jrba-ds-URK23AI1028
- **GitHub Actions CI Run:** https://github.com/sknandhakumar1-design/jrba-ds-URK23AI1028/actions/runs/49602789432
- **Google Drive Submission Folder:** Pending upload by student
- **Google Sheet AI Usage Log (`DS_URK23AI1028_AI_Log`):** Prepared locally in `DS_URK23AI1028_AI_Log.xlsx` and [`AI_USAGE_LOG.md`](AI_USAGE_LOG.md); Google Drive link pending upload
- **Demo Video Link (JRBA 3-Minute MP4):** Recording script & checklist prepared in [`Task06_ReportAndPresentation/URK23AI1028_Nandhakumar_DataScientist_Task06_DemoRecordingScriptAndChecklist.md`](Task06_ReportAndPresentation/URK23AI1028_Nandhakumar_DataScientist_Task06_DemoRecordingScriptAndChecklist.md); `.mp4` recording and Google Drive link **pending student upload**
