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

`stats_utils.py` and all raw CSV datasets in `data/` remain preserved unmodified. Tasks 3–6 remain planned for subsequent phases.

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
├── stats_utils.py                        # Preserved unmodified (for Task 4)
├── data/
│   ├── orders.csv                        # Preserved raw dataset (1,212 rows)
│   ├── experiment.csv                    # Preserved raw dataset (24,000 rows)
│   └── weekly_orders.csv                 # Preserved raw dataset (104 rows)
├── out/                                  # Auto-generated at runtime (ignored by git)
│   ├── orders_clean.csv
│   ├── monthly_revenue.png
│   └── late_by_courier.png
├── tests/
│   ├── test_task1.py                     # Focused Task 1 tests
│   └── test_abtest.py                    # Focused Task 2 tests
├── Task01_DatasetUnderstandingAndPlan/
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task01_DatasetOverview.pdf
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task01_DataDictionary.xlsx
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task01_AnalysisQuestionsAndProblemStatement.pdf
│   └── Supporting_Evidence/
├── Task02_DataCleaning/
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task02_CleanedDataset.csv
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task02_DataCleaningLog.xlsx
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task02_CleaningNotebook.py
│   └── URK23AI1028_Nandhakumar_DataScientist_Task02_CleaningExplanation.pdf
├── Task03_ExplorationAndCharts/          # Planned (not yet implemented)
├── Task04_GroupComparisonAndFindings/    # Planned (not yet implemented)
├── Task05_PredictionModel/               # Planned (not yet implemented)
└── Task06_ReportAndPresentation/         # Planned (not yet implemented)
```

## Tools used

- Python 3.12
- `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `pytest`
- `sqlite3` and `statistics.NormalDist` (Python standard library)

## How to open or run the project

1. Install dependencies from `requirements.txt` (`pip install -r requirements.txt`).
2. Run Task 1 from the repository root:

```bash
python analysis.py
```

3. Run Task 2 from the repository root:

```bash
python abtest.py
```

4. Run the Task 2 reproducible cleaning workflow:

```bash
python Task02_DataCleaning/URK23AI1028_Nandhakumar_DataScientist_Task02_CleaningNotebook.py
```

5. Run the automated test suite:

```bash
python -m pytest -v
```

Planned future assessment commands (pending Tasks 3–5 implementation):
- `stats_utils.py` verification and statistical diagnostics (`Task 4`)
- Weekly demand forecasting model (`Task 5`)

## Demo / walkthrough

### Task 1 (`python analysis.py`)
1. `load_raw("data/orders.csv")` loads 1,212 raw rows as text and `clean_orders()` applies `R1`–`R8` (1,196 clean rows; Rs 2,926,610 total revenue; Rs 2,447.00 AOV; 65.3% repeat customers; 13.0% late deliveries).
2. `run_queries()` runs the four SQLite queries in `queries.sql` and `main()` exports `out/orders_clean.csv` and both PNG charts.

### Task 2 (`python abtest.py`)
1. `load_experiment("data/experiment.csv")` loads 24,000 visitor records (`A = 12,018`, `B = 11,982`).
2. `srm_check(12018, 11982)` returns `0.8162` (no Sample Ratio Mismatch); `sample_size_per_group(0.04, 0.008)` returns `10317` users per group.
3. `test_groups(df)` reports conversion `3.88%` vs. `4.63%` (`+0.75` pp lift, 95% CI `+0.24` to `+1.27` pp, `z = 2.896`, `p = 0.0038`).
4. `revenue_test(df)` reports Welch revenue per visitor `Rs 78.45` vs. `Rs 81.56` (`p = 0.5886`).
5. `segment_report(df, by="device")` outputs Android (`p_bonferroni = 0.0003`), Desktop (`p_bonferroni = 0.4029`), and iOS (`p_bonferroni = 0.1152`).

## AI Usage Log

| Date | Tool | Purpose & Scope | Verification Performed |
| :--- | :--- | :--- | :--- |
| 2026-12-15 | Antigravity AI | Task 1 implementation (`analysis.py`, `queries.sql`, `tests/test_task1.py`, Task 1 deliverables). | Code marked `# AI-assisted (Antigravity), reviewed and verified by me.`; verified via `python analysis.py` and `python -m pytest tests/test_task1.py -v`. |
| 2026-12-15 | Antigravity AI | Task 2 implementation (`abtest.py`, `tests/test_abtest.py`, `CleaningNotebook.py`, Task 2 deliverables, structured draft points in `AB_TEST_MEMO.md`). | Code marked `# AI-assisted (Antigravity), checked by me.`; verified via `python abtest.py`, `python -m pytest -v`, and independent z = 1.96 two-sided p-value check (`0.0500`). |
