# Nesavu Handlooms — Executive Assessment Report (JRBA)

**Student:** Nandhakumar (`URK23AI1028`) | **Role:** Data Scientist | **Project:** LearnSphere | **Target Word Range:** 400–700 words

## 1. Business Overview

This project delivers an end-to-end analytics, experimentation, forecasting, and statistical verification suite for **Nesavu Handlooms** (owner: Mr. Senthil Kumar). Using unchanged source datasets (`data/orders.csv`, `data/experiment.csv`, and `data/weekly_orders.csv`), the repository implements reproducible Python and SQLite pipelines at root (`analysis.py`, `queries.sql`, `abtest.py`, `forecast.py`, and `stats_utils.py`) alongside Task 1–6 evidence deliverables.

## 2. Order Cleaning & Courier Insights

Sequential cleaning rules `R1`–`R8` transformed `1,212` raw strings in `data/orders.csv` into **`1,196` clean orders** across **`329` unique customers** by dropping `12` duplicate `order_id` rows and `4` non-positive quantities. Business KPIs show **Rs 2,926,610** total revenue, **Rs 2,447.00** average order value, **65.3%** repeat customers, **13.0%** late deliveries, and **5.9%** returns, with Saree generating **Rs 2,225,800**. Zone breakdown exposed **Simpson's Paradox**: Vel Couriers showed a lower aggregate late rate (**10.8%**) than SwiftShip (**15.9%**), yet SwiftShip beat Vel Couriers in every individual zone—Tamil Nadu (`4.6%` vs. `7.0%`), Other South (`10.3%` vs. `15.0%`), and Rest of India (`23.0%` vs. `33.3%`)—because `70.6%` of Vel's parcels went locally to Tamil Nadu whereas `51.9%` of SwiftShip's volume served distant Rest of India.

## 3. A/B Test Decision

All `24,000` records in `data/experiment.csv` passed integrity validation. Group A (**12,018**) and Group B (**11,982**) showed no Sample Ratio Mismatch (`p = 0.8162`) and exceeded the `10,317` per-arm power threshold. The one-page checkout lifted conversion from **3.88%** to **4.63%** (**+0.75 percentage points**, 95% CI **+0.24 to +1.27 pp**, `z = 2.896`, **`p = 0.0038`**). Revenue per visitor (`Rs 78.45` vs. `Rs 81.56`, Welch `p = 0.5886`) did not differ significantly. After Bonferroni correction across three devices, Android improved significantly (`p = 0.0003`), Desktop was neutral (`p = 0.4029`), and the apparent iOS dip (`unadjusted p = 0.0384`) was non-significant (`p = 0.1152`). We recommend shipping Checkout B primarily on Android/Desktop while investigating iOS checkout friction before forced iOS rollout.

## 4. Weekly Orders Forecast & Drivers

Splitting `data/weekly_orders.csv` (`104` weeks) chronologically into `88` training and `16` holdout weeks (`2025-09-08` onward) yielded an OLS regression (`R-squared = 0.965`) achieving test **MAE = 11.2** (**MAPE = 2.6%**) versus **MAE = 94.1** (**MAPE = 19.6%**) for an 8-week moving-average baseline. Refitting on all `104` weeks projects **721 orders** (**95% PI: 680–761**) for Pongal 2026 (`week_no = 107`). Crucially, omitting `festival` inflated the `ad_spend_k` slope from **5.157** to **13.084** because festival weeks average both higher orders (`646.57` vs. `356.99`) and higher ad spend (`Rs 24.51k` vs. `Rs 10.14k`). Separately, `Task05_PredictionModel.py` validated Additive OLS across 4 expanding-window CV folds (`MAE = 20.88`) and holdout (`MAE = 11.23`, `RMSE = 13.78`, Shapiro `p = 0.6479`).

## 5. Statistical Bug Fixes & Hardest Bug

Six defective functions in `stats_utils.py` (`pct_change`, `sample_std`, `proportion_ci`, `two_sided_p`, `bonferroni`, `mape`) were fixed individually via TDD `Fix:` commits (`14e6206`..`deb963e`) and documented in `BUGS.md`, passing all **29 `pytest` checks** locally and in GitHub Actions (run `49602789432`). The hardest bug to catch visually was **`proportion_ci`** (`8ba1fb5`): placing `/ n` outside `math.sqrt(p * (1 - p))` returned plausible positive bounds without raising exceptions, yet compressed interval half-widths by `sqrt(n)`, making false precision easy to miss until checked numerically via TDD.

## 6. Limitations & Future Improvements

Observational weekly regression captures historical association rather than causal ad ROI; controlled non-festival ad holdouts are needed. Source logs also omit shipping fees, stockouts, and step-level funnel telemetry, while high revenue variance (`Rs 0–Rs 9,340`) reduced RPV and iOS power. Future iterations should log funnel steps upstream, enforce `order_id` uniqueness, monitor rolling 2026 forecast error, and automate pre-push checks for derived report metadata.

## 7. Responsible AI Usage Declaration

All AI usage is transparently documented in `AI_USAGE_LOG.md` and `DS_URK23AI1028_AI_Log.xlsx`, tracing **7 authentic AI interactions** (5 Antigravity implementation logs from `transcript.jsonl` plus 2 ChatGPT conceptual explanations verified against `abtest.py`, `forecast.py`, and `data/weekly_orders.csv`) and matching **`44/44` `# AI-assisted` / `-- AI-assisted` code comments** across `10` repository files, paired with my approved three-line reflection on benefits, caught errors, and verification discipline.
