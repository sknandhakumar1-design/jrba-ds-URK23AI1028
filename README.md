# URK23AI1028_Nandhakumar_DataScientist_LearnSphere

Student name: Nandhakumar  
Register number: URK23AI1028  
College and department: KARUNYA INSTITUTE OF TECHNOLOGY AND SCIENCES, Artificial Intelligence and Data Science Engineering  
Selected job role: DataScientist  
Project/scenario name: LearnSphere — Nesavu Handlooms (`jrba-ds-URK23AI1028`)

## Project overview

This repository implements the COTPOT Job Role Based Assessment (JRBA), Section 2 — Data Scientist, for the **Nesavu Handlooms** business scenario. Completed work:

- **Task 1 — Order Data Cleaning & SQL Business Analysis (`analysis.py`, `queries.sql`):** Cleans `data/orders.csv` (`R1`–`R8`), computes KPIs, runs four SQLite SQL queries, generates monthly revenue and courier late-delivery charts, and analyzes Simpson's Paradox.
- **Task 2 — Checkout A/B Testing (`abtest.py`, `AB_TEST_MEMO.md`):** Audits `data/experiment.csv`, checks Sample Ratio Mismatch (`SRM`), calculates required sample size, runs pooled two-proportion z-test and Welch's t-test for revenue per visitor, and evaluates device segments with Bonferroni adjustment.
- **Task 3 — Weekly Orders Forecasting & Driver Analysis (`forecast.py`):** Chronologically splits `data/weekly_orders.csv` (`88` train / `16` test weeks), fits `statsmodels` OLS regression (`FORMULA` and `NO_FESTIVAL`), benchmarks against an 8-week trailing mean baseline, diagnoses omitted-variable confounding on advertising spend, forecasts Pongal 2026 (`721` orders; 95% prediction interval `680`–`761`), and generates `out/forecast.png`.
- **Task 4 — Statistical Debugging, TDD & CI (`stats_utils.py`, `tests/test_ds.py`, `BUGS.md`, `.github/workflows/tests.yml`):** Fixed six statistical helper bugs (`pct_change`, `sample_std`, `proportion_ci`, `two_sided_p`, `bonferroni`, `mape`) using test-driven development across six individual `Fix:` commits, documented root causes in `BUGS.md`, added cross-module tests in `tests/test_ds.py`, and configured GitHub Actions CI.

All raw CSV datasets in `data/` remain preserved unmodified. Tasks 5–6 remain planned for subsequent phases.

## Command summary

| Task | Command | Purpose |
| :--- | :--- | :--- |
| Task 1 | `python analysis.py` | Dataset analysis |
| Task 2 | `python abtest.py` | Checkout A/B test |
| Task 3 | `python forecast.py` | Weekly orders forecasting |
| Task 4 | `python -m pytest -v` | Statistical debugging and complete test suite |

## Folder and file list

```text
URK23AI1028_Nandhakumar_DataScientist_LearnSphere/
├── .github/workflows/tests.yml           # GitHub Actions CI workflow (Python 3.12)
├── .gitignore
├── README.md
├── requirements.txt
├── BUGS.md                               # Task 4 six-bug root-cause & verification log
├── analysis.py                           # Task 1 pipeline
├── queries.sql                           # Task 1 SQLite queries
├── abtest.py                             # Task 2 A/B test pipeline
├── AB_TEST_MEMO.md                       # Task 2 structured decision memo
├── forecast.py                           # Task 3 weekly orders forecasting pipeline
├── stats_utils.py                        # Task 4 fixed statistical helpers (6 TDD Fix commits)
├── data/
│   ├── orders.csv                        # Preserved raw dataset (1,212 rows)
│   ├── experiment.csv                    # Preserved raw dataset (24,000 rows)
│   └── weekly_orders.csv                 # Preserved raw dataset (104 rows)
├── out/                                  # Auto-generated at runtime (ignored by git)
│   ├── orders_clean.csv
│   ├── monthly_revenue.png
│   ├── late_by_courier.png
│   └── forecast.png
├── tests/
│   ├── test_task1.py                     # Focused Task 1 tests
│   ├── test_abtest.py                    # Focused Task 2 tests
│   ├── test_forecast.py                  # Focused Task 3 tests
│   └── test_ds.py                        # Task 4 TDD & cross-module tests (15 tests)
├── Task01_DatasetUnderstandingAndPlan/
├── Task02_DataCleaning/
├── Task03_ExplorationAndCharts/
├── Task04_GroupComparisonAndFinding/
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task04_GroupComparison.xlsx
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task04_CompletionAndStudyHoursFindings.pdf
│   └── Supporting_Evidence/
│       └── URK23AI1028_Nandhakumar_DataScientist_Task04_AILogNotes.md
├── Task05_PredictionModel/               # Planned (not yet implemented)
└── Task06_ReportAndPresentation/         # Planned (not yet implemented)
```

## Tools used

- Python 3.12
- `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `pytest`
- `sqlite3`, `math`, and `statistics.NormalDist` (Python standard library)
- GitHub Actions (`actions/checkout@v5`, `actions/setup-python@v6`)

## How to open or run the project

1. Install dependencies from `requirements.txt` (`python -m pip install -r requirements.txt`).
2. Run Task 1, Task 2, and Task 3 pipelines from the repository root:

```bash
python analysis.py
python abtest.py
python forecast.py
```

3. Run Task 4 and complete automated test suite:

```bash
python -m pytest tests/test_ds.py -v
python -m pytest -v
```

## Demo / walkthrough

### Task 1 (`python analysis.py`)
1. `load_raw("data/orders.csv")` loads 1,212 raw rows as text and `clean_orders()` applies `R1`–`R8` (1,196 clean rows; Rs 2,926,610 total revenue; Rs 2,447.00 AOV; 65.3% repeat customers; 13.0% late deliveries).
2. `run_queries()` runs the four SQLite queries in `queries.sql` and `main()` exports `out/orders_clean.csv` and both PNG charts.

### Task 2 (`python abtest.py`)
1. `load_experiment("data/experiment.csv")` loads 24,000 visitor records (`A = 12,018`, `B = 11,982`), `srm_check` returns `0.8162`, and `sample_size_per_group(0.04, 0.008)` returns `10317` users per group.
2. `test_groups(df)` reports `3.88%` vs. `4.63%` (`+0.75` pp lift, 95% CI `+0.24` to `+1.27` pp, `z = 2.896`, `p = 0.0038`), `revenue_test(df)` reports Welch `p = 0.5886`, and `segment_report(df)` reports Bonferroni-adjusted device p-values.

### Task 3 (`python forecast.py`)
1. `load_weekly("data/weekly_orders.csv")` loads 104 weekly records and `time_split(df, test_weeks=16)` splits chronologically into 88 training weeks and 16 test weeks starting `2025-09-08`.
2. `fit_model(train, FORMULA)` fits `statsmodels` OLS (`R-squared = 0.965`), beating the 8-week baseline (`MAE 11.2` vs. `94.1`), diagnoses omitted-variable confounding on `ad_spend_k` (`5.157` vs. `13.084`), and forecasts Pongal 2026 (`721` orders; 95% PI `680`–`761`).

### Task 4 (`python -m pytest -v`)
1. Preserved the original buggy `stats_utils.py` (starter commit `1cfdfb5`, blob `943f3c0`), wrote failing pytest tests for each bug, and fixed each in its own commit: `pct_change` (`14e6206`), `sample_std` (`582ba84`), `proportion_ci` (`8ba1fb5`), `two_sided_p` (`f199c45`), `bonferroni` (`eca4153`), and `mape` (`deb963e`).
2. Verified `tests/test_ds.py` (`15 passed`), full local suite (`29 passed`), `BUGS.md`, `.github/workflows/tests.yml`, and `Task04_GroupComparisonAndFinding/` deliverables.

## AI Usage Log

| Date | Tool | Purpose & Scope | Verification Performed |
| :--- | :--- | :--- | :--- |
| 2026-12-15 | Antigravity AI | Task 1 implementation (`analysis.py`, `queries.sql`, `tests/test_task1.py`, Task 1 deliverables). | Code marked `# AI-assisted (Antigravity), reviewed and verified by me.`; verified via `python analysis.py` and `python -m pytest tests/test_task1.py -v`. |
| 2026-12-15 | Antigravity AI | Task 2 implementation (`abtest.py`, `tests/test_abtest.py`, `CleaningNotebook.py`, Task 2 deliverables, structured draft points in `AB_TEST_MEMO.md`). | Code marked `# AI-assisted (Antigravity), checked by me.`; verified via `python abtest.py`, `python -m pytest -v`, and independent z = 1.96 check (`0.0500`). |
| 2026-12-15 | Antigravity AI | Task 3 implementation (`forecast.py`, `tests/test_forecast.py`, Task 3 notebook, charts, PDFs, AI_Log evidence notes). | Code marked `# AI-assisted (Antigravity), reviewed and validated by me.`; verified via `python forecast.py`, `python -m pytest -v`, and visual inspection of all charts and PDFs. |
| 2026-12-15 | Antigravity AI | Task 4 TDD debugging (`stats_utils.py`, `tests/test_ds.py`, `BUGS.md`, `.github/workflows/tests.yml`, Task 4 Excel/PDF deliverables). | Executed failing test before each fix, verified all 6 individual Fix commits, and ran `python -m pytest -v` (`29 passed`). |
