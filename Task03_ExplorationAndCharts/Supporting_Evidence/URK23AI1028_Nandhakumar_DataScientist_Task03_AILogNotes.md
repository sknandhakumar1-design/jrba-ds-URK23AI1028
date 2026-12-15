# Task 3 — AI_Log Evidence Notes (For Student Transfer to AI_Log Sheet)

**Student:** Nandhakumar (`URK23AI1028`)  
**Tool:** Antigravity AI  
**Verified Against:** `python forecast.py` and `data/weekly_orders.csv`

## 1. Prompt 1 — Plain-English Coefficient & 95% CI Explanation

- **Prompt:** *"Explain what a regression coefficient and its 95% confidence interval mean using festival coefficient 181.8 (155.4 to 208.2), for a business owner without formulas."*
- **Key Explanation Points:**
  - Holding week trend, ad spend, and discount level constant, festival weeks average roughly **182 more orders** than regular weeks.
  - Because historical data has natural week-to-week randomness, the true average festival lift could plausibly sit anywhere between **155 and 208 extra orders** (the 95% confidence interval).
- **Technical Verification:** Confirmed directly against `forecast.coef_table(main_model)` (`festival = 181.825`, `ci_low = 155.431`, `ci_high = 208.219`, `p_value = 0.000`).

## 2. Prompt 2 — Chronological Train/Test Split

- **Prompt:** *"How should weekly sales data be divided into training and testing sets?"*
- **Key Explanation Points:**
  - Weekly time-series data must be split **chronologically** (earlier weeks in training, latest weeks in testing) rather than randomly shuffled.
  - Shuffling leaks future observations (trend and seasonal patterns from later weeks) into training and produces overly optimistic accuracy.
- **Technical Verification:** Verified `forecast.time_split(df, test_weeks=16)` places the first **88** weeks (`2024-01-01` to `2025-09-01`) in training and the last **16** weeks (`2025-09-08` to `2025-12-22`) in testing with `train["week_start"].max() < test["week_start"].min()`.

## 3. Cross-Check — Advertising Coefficient With vs. Without Festival

- **Cross-Check Question:** *"My advertising coefficient is 13 without the festival column and 5 with it. Which is right?"*
- **Technical Verification (`forecast.py`):**
  - Full model (`FORMULA`): `ad_spend_k = 5.157` (`95% CI: 3.686 to 6.628`).
  - Reduced model (`NO_FESTIVAL`): `ad_spend_k = 13.084`.
- **Decision & Statistical Reason:**
  - **5.157** (from the controlled model including `festival`) is the appropriate adjusted estimate among the included predictors, while **13.084** must **not** be interpreted as a causal advertising lift.
  - Nesavu spends more on ads during festival weeks (observed mean `Rs 22.9k` vs. `Rs 10.1k` in regular weeks), and festivals independently drive high order demand. Omitting `festival` causes `ad_spend_k` to absorb festival-driven demand (omitted-variable confounding). Even `5.157` remains an observational association rather than proven causation.
