# Nesavu Handlooms — Executive Assessment Report Draft (JRBA)

*(Evidence-based 7-section draft prepared for student review and personalization; `400–700` words.)*  
**Student:** Nandhakumar (`URK23AI1028`) | **Role:** Data Scientist | **Project:** LearnSphere

## 1. Project Overview & Business Context

This project supports **Nesavu Handlooms** (Mr. Senthil Kumar) across order operations, checkout conversion testing, weekly demand forecasting, and statistical software verification using reproducible Python and SQLite pipelines.

## 2. Order Data Cleaning & Logistics (Task 1)

Applying sequential rules `R1`–`R8` to `data/orders.csv` (`1,212` raw rows) removed `12` duplicate `order_id` records and `4` invalid quantities, yielding **`1,196` clean orders** across **`329` customers** (**Rs 2,926,610** revenue, **Rs 2,447.00** AOV, **65.3%** repeat customers, **13.0%** late deliveries). Saree led revenue (Rs 2,225,800). Courier analysis revealed **Simpson's Paradox**: Vel Couriers had a lower overall late rate (**10.8%**) than SwiftShip (**15.9%**), yet SwiftShip beat Vel Couriers in every individual zone (Tamil Nadu `4.6%` vs `7.0%`; Other South `10.3%` vs `15.0%`; Rest of India `23.0%` vs `33.3%`) because `70.6%` of Vel's shipments are local to Tamil Nadu while `51.9%` of SwiftShip's volume serves Rest of India.

## 3. Checkout A/B Test Decision (Task 2)

All `24,000` records in `data/experiment.csv` passed quality checks. Group A (**12,018**) and Group B (**11,982**) showed no Sample Ratio Mismatch (`p = 0.8162`) and exceeded the required `10,317` users per group. One-page checkout B lifted conversion from **3.88%** to **4.63%** (**+0.75 pp**, 95% CI **+0.24 to +1.27 pp**, `z = 2.896`, **`p = 0.0038`**). Revenue per visitor (`Rs 78.45` vs. `Rs 81.56`) was not statistically significant (`Welch p = 0.5886`). After Bonferroni adjustment across three devices, Android improved significantly (`p_bonferroni = 0.0003`), while iOS (`p = 0.0384`, `p_bonferroni = 0.1152`) did not prove harm.

## 4. Weekly Orders Forecasting & Confounding (Task 3)

Splitting `data/weekly_orders.csv` chronologically (`88` train / `16` test starting `2025-09-08`) gave an OLS model (`R-squared = 0.965`) with holdout **MAE = 11.2** (`MAPE = 2.6%`) versus **MAE = 94.1** (`MAPE = 19.6%`) for the 8-week baseline. Omitting `festival` inflated `ad_spend_k` from **5.157** to **13.084** because festival weeks average both higher demand (`646.57` vs `356.99` orders) and higher ad spend (`Rs 24.51k` vs `Rs 10.14k`). Refitting on 104 weeks projects **721 orders** (**95% PI: 680–761**) for Pongal 2026 (`week_no = 107`).

## 5. Statistical Debugging, Testing & CI (Task 4)

Six intentional bugs in `stats_utils.py` (`pct_change`, `sample_std`, `proportion_ci`, `two_sided_p`, `bonferroni`, `mape`) were fixed in six individual TDD `Fix:` commits (`14e6206`..`deb963e`) and documented in `BUGS.md`. All **29 pytest tests** pass locally and in GitHub Actions (run `49572926573`).

## 6. Prediction Model & Responsible AI Usage (Task 5)

`Task05_PredictionModel.py` compared two baselines and three OLS specifications across 4 expanding CV folds and the 16-week holdout, selecting Additive OLS (`MAE = 11.23`, `RMSE = 13.78`, `MAPE = 2.58%`). Six verified AI interactions, `37/37` matched code comments, and the student-approved reflection are documented in `DS_URK23AI1028_AI_Log.xlsx`.

## 7. Recommendations & Limitations

Evaluate couriers by zone, roll out Checkout B with iOS UX monitoring, plan Pongal inventory using the `680–761` interval, and test non-festival ad spend in controlled experiments rather than treating observational regression coefficients as causal guarantees.
