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

`stats_utils.py` and all raw CSV datasets in `data/` remain preserved unmodified. Tasks 4–6 remain planned for subsequent phases.

## Command summary

| Task | Command | Purpose |
| :--- | :--- | :--- |
| Task 1 | `python analysis.py` | Dataset analysis |
| Task 2 | `python abtest.py` | Checkout A/B test |
| Task 3 | `python forecast.py` | Weekly orders forecasting |

## Folder and file list

```text
URK23AI1028_Nandhakumar_DataScientist_LearnSphere/
├── .gitignore
├── README.md
├── requirements.txt
├── analysis.py                           # Task 1 pipeline
├── queries.sql                           # Task 1 SQLite queries
├── abtest.py                             # Task 2 A/B test pipeline
├── AB_TEST_MEMO.md                       # Task 2 structured decision memo
├── forecast.py                           # Task 3 weekly orders forecasting pipeline
├── stats_utils.py                        # Preserved unmodified (for Task 4)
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
│   └── test_forecast.py                  # Focused Task 3 tests
├── Task01_DatasetUnderstandingAndPlan/
├── Task02_DataCleaning/
├── Task03_ExplorationAndCharts/
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task03_ExplorationNotebook.ipynb
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task03_FourCharts.pdf
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task03_ChartObservations.pdf
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task03_ForecastExplanation.pdf
│   └── Supporting_Evidence/
├── Task04_GroupComparisonAndFindings/    # Planned (not yet implemented)
├── Task05_PredictionModel/               # Planned (not yet implemented)
└── Task06_ReportAndPresentation/         # Planned (not yet implemented)
```

## Tools used

- Python 3.12
- `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `pytest`
- `sqlite3` and `statistics.NormalDist` (Python standard library)

## How to open or run the project

1. Install dependencies from `requirements.txt` (`python -m pip install -r requirements.txt`).
2. Run Task 1, Task 2, and Task 3 from the repository root:

```bash
python analysis.py
python abtest.py
python forecast.py
```

3. Run Task 3 focused tests or the complete test suite:

```bash
python -m pytest tests/test_forecast.py -v
python -m pytest -v
```

Planned future assessment commands (pending Tasks 4–5 implementation):
- `stats_utils.py` verification and statistical diagnostics (`Task 4`)
- Final compiled reporting & presentation deliverables (`Task 6`)

## Demo / walkthrough

### Task 1 (`python analysis.py`)
1. `load_raw("data/orders.csv")` loads 1,212 raw rows as text and `clean_orders()` applies `R1`–`R8` (1,196 clean rows; Rs 2,926,610 total revenue; Rs 2,447.00 AOV; 65.3% repeat customers; 13.0% late deliveries).
2. `run_queries()` runs the four SQLite queries in `queries.sql` and `main()` exports `out/orders_clean.csv` and both PNG charts.

### Task 2 (`python abtest.py`)
1. `load_experiment("data/experiment.csv")` loads 24,000 visitor records (`A = 12,018`, `B = 11,982`), `srm_check` returns `0.8162`, and `sample_size_per_group(0.04, 0.008)` returns `10317` users per group.
2. `test_groups(df)` reports `3.88%` vs. `4.63%` (`+0.75` pp lift, 95% CI `+0.24` to `+1.27` pp, `z = 2.896`, `p = 0.0038`), `revenue_test(df)` reports Welch `p = 0.5886`, and `segment_report(df)` reports Bonferroni-adjusted device p-values.

### Task 3 (`python forecast.py`)
1. `load_weekly("data/weekly_orders.csv")` loads 104 weekly records (`2024-01-01` to `2025-12-22`) and `time_split(df, test_weeks=16)` splits chronologically into 88 training weeks and 16 test weeks starting `2025-09-08`.
2. `fit_model(train, FORMULA)` fits `statsmodels` OLS (`R-squared = 0.965`) and achieves test `MAE = 11.2`, `MAPE = 2.6%`, outperforming the 8-week trailing baseline (`MAE = 94.1`, `MAPE = 19.6%`).
3. Fitting `NO_FESTIVAL` shifts `ad_spend_k` from `5.157` to `13.084`, demonstrating omitted-variable confounding from festival weeks.
4. Refitting on all 104 weeks and calling `what_if(full_model, week_no=107, festival=1, ad_spend_k=25, discount_pct=15)` produces a Pongal 2026 planning forecast of `721` orders (95% prediction interval `680` to `761`) and saves `out/forecast.png`.

## AI Usage Log

| Date | Tool | Purpose & Scope | Verification Performed |
| :--- | :--- | :--- | :--- |
| 2026-12-15 | Antigravity AI | Task 1 implementation (`analysis.py`, `queries.sql`, `tests/test_task1.py`, Task 1 deliverables). | Code marked `# AI-assisted (Antigravity), reviewed and verified by me.`; verified via `python analysis.py` and `python -m pytest tests/test_task1.py -v`. |
| 2026-12-15 | Antigravity AI | Task 2 implementation (`abtest.py`, `tests/test_abtest.py`, `CleaningNotebook.py`, Task 2 deliverables, structured draft points in `AB_TEST_MEMO.md`). | Code marked `# AI-assisted (Antigravity), checked by me.`; verified via `python abtest.py`, `python -m pytest -v`, and independent z = 1.96 check (`0.0500`). |
| 2026-12-15 | Antigravity AI | Task 3 implementation (`forecast.py`, `tests/test_forecast.py`, Task 3 notebook, charts, PDFs, AI_Log evidence notes). | Code marked `# AI-assisted (Antigravity), reviewed and validated by me.`; verified via `python forecast.py`, `python -m pytest -v`, and visual inspection of all charts and PDFs. |
