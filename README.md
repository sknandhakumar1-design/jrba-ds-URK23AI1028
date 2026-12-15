# URK23AI1028_Nandhakumar_DataScientist_LearnSphere

Student name: Nandhakumar  
Register number: URK23AI1028  
College and department: KARUNYA INSTITUTE OF TECHNOLOGY AND SCIENCES, Artificial Intelligence and Data Science Engineering  
Selected job role: DataScientist  
Project/scenario name: LearnSphere — Nesavu Handlooms (`jrba-ds-URK23AI1028`)

## Project overview

This repository implements the COTPOT Job Role Based Assessment (JRBA), Section 2 — Data Scientist, for the **Nesavu Handlooms** business scenario. Currently, **Task 1 (Clean the Order Data and Answer Business Questions)** is completed and validated. Tasks 2–6 folders are created per the COTPOT architecture and remain pending future implementation; `stats_utils.py` and all raw CSV datasets in `data/` are preserved unmodified.

## Folder and file list

```text
URK23AI1028_Nandhakumar_DataScientist_LearnSphere/
├── .gitignore
├── README.md
├── requirements.txt
├── analysis.py
├── queries.sql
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
│   └── test_task1.py                     # Focused Task 1 validation tests
├── Task01_DatasetUnderstandingAndPlan/
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task01_DatasetOverview.pdf
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task01_DataDictionary.xlsx
│   ├── URK23AI1028_Nandhakumar_DataScientist_Task01_AnalysisQuestionsAndProblemStatement.pdf
│   └── Supporting_Evidence/
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_DataProfilingSummary.md
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_DataQualityAndCleaningRules.md
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_BusinessQuestionAnalysis.md
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_SQLQueryResults.md
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_ChartEvidenceAndIndex.md
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_ValidationResults.md
│       ├── URK23AI1028_Nandhakumar_DataScientist_Task01_MonthlyRevenueChart.png
│       └── URK23AI1028_Nandhakumar_DataScientist_Task01_LateByCourierChart.png
├── Task02_DataCleaning/                  # Planned (not yet implemented)
├── Task03_ExplorationAndCharts/          # Planned (not yet implemented)
├── Task04_GroupComparisonAndFindings/    # Planned (not yet implemented)
├── Task05_PredictionModel/               # Planned (not yet implemented)
└── Task06_ReportAndPresentation/         # Planned (not yet implemented)
```

## Tools used

- Python 3.12
- `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `pytest`
- `sqlite3` (Python standard library)

## How to open or run the project

1. Ensure dependencies from `requirements.txt` are installed (`pip install -r requirements.txt`).
2. Run Task 1 from the repository root:

```bash
python analysis.py
```

Or specify a custom orders CSV path:

```bash
python analysis.py path/to/orders.csv
```

Run Task 1 automated tests:

```bash
pytest tests/test_task1.py
```

Planned future assessment commands (pending Tasks 2–5 implementation):
- Experiment / A/B test analysis and `stats_utils.py` verification (`Task 4`)
- Weekly demand forecasting model (`Task 5`)

## Demo / walkthrough

1. `load_raw("data/orders.csv")` reads all 1,212 rows strictly as strings (`dtype=str, keep_default_na=False`).
2. `clean_orders(raw)` returns a new DataFrame after applying rules `R1`–`R8` in sequence: stripping whitespace (`R1`), standardizing `category` and `payment` casing (`R2`), parsing integer `unit_price` (`R3`), parsing `YYYY-MM-DD` and `DD-MM-YYYY` dates (`R4`), mapping `delivered_late`/`returned` to `1`/`0` (`R5`), deduplicating `order_id` (`R6`: 12 removed), filtering invalid `quantity` (`R7`: 4 removed), and adding `revenue = quantity * unit_price` (`R8`).
3. `kpis(df)` and `late_rate_table(df)` compute headline KPIs and zone-level vs. overall courier late-delivery percentages (exposing Simpson's Paradox).
4. `run_queries(df, sql_path="queries.sql")` runs `revenue_by_category`, `top_customers`, `monthly_summary`, and `late_by_courier_zone` in SQLite.
5. `main()` exports `out/orders_clean.csv`, saves `out/monthly_revenue.png` and `out/late_by_courier.png`, and prints the six summary lines:

```text
Raw rows: 1212
Clean rows: 1196
Revenue: Rs 2926610
Average order value: Rs 2447.00
Repeat customers: 65.3%
Late deliveries: 13.0%
```

## AI Usage Log

| Date | Tool | Purpose & Scope | Verification Performed |
| :--- | :--- | :--- | :--- |
| 2026-12-15 | Antigravity AI | Assisted with implementing `analysis.py`, `queries.sql`, `tests/test_task1.py`, and Task 1 documentation deliverables. | Marked AI-assisted blocks (`# AI-assisted (Antigravity), reviewed and verified by me.`), ran `python analysis.py` and `pytest tests/test_task1.py`, and verified all outputs against assessment checks. |
