# A/B Test Decision Memo — Nesavu Handlooms One-Page Checkout

**To:** Mr. Senthil Kumar, Nesavu Handlooms  
**From:** Nandhakumar (`URK23AI1028`), Data Scientist  
**Subject:** Structured Decision Notes — August 2025 Checkout A/B Experiment (`data/experiment.csv`)

---

## Question

- **Business Objective:** Evaluate whether the new one-page checkout (**Group B**) outperforms the existing checkout (**Group A**) across a 4-week August 2025 experiment (`N = 24,000` unique visitors).
- **Pre-Specified Success Criteria:**
  - Baseline conversion rate: `4.00%`
  - Minimum detectable effect (MDE): `+0.80` percentage points (`4.80%` target)
  - Significance level (`alpha`): `0.05` (two-sided), Power: `0.80`
- **Primary Evaluation Dimensions:** Randomization fairness (SRM), statistical power / sample adequacy, overall conversion rate lift, revenue per visitor (including non-converters), and device-level reliability (`Android`, `Desktop`, `iOS`).

## Was the test fair and big enough?

- **Data Integrity:** All `24,000` records passed quality checks (`0` missing values, `0` duplicate `user_id` rows, `0` invalid group/device labels, `0` negative revenues).
- **Randomization Check (SRM):**
  - Observed split: **Group A = 12,018** (`50.08%`) vs. **Group B = 11,982** (`49.92%`).
  - Chi-square SRM p-value = **`0.8162`** (well above the `0.01` warning threshold) — no evidence of Sample Ratio Mismatch; traffic splitting appears reliable.
- **Sample Size Adequacy:**
  - Required sample size for a `+0.8` percentage-point lift from `4%` (`alpha = 0.05`, `power = 0.80`): **`10,317` users per group**.
  - Actual sample size (`12,018` in A and `11,982` in B) exceeds `10,317` per group, confirming the overall experiment was adequately powered.
- **Stopping Discipline Note (Peeking):** Repeatedly checking p-values during a live run and stopping early as soon as `p < 0.05` inflates the false-positive rate above the nominal `5%` level. Analysis should rely on the pre-planned sample size and full 4-week window.

## Results

Summary generated from `python abtest.py`:

| Metric | Group A (Existing) | Group B (One-Page) | Difference / Lift | Test Statistic | p-value | 95% Confidence Interval |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Visitors (`n`) | 12,018 | 11,982 | -36 | SRM $\chi^2$ | `0.8162` | — |
| Conversions | 466 | 555 | +89 | — | — | — |
| Conversion Rate | `3.88%` | `4.63%` | **`+0.75 pp`** | `z = 2.896` | **`0.0038`** | `+0.24` to `+1.27 pp` |
| Revenue per Visitor (all users) | `Rs 78.45` | `Rs 81.56` | `+Rs 3.11` | Welch `t = 0.541` | **`0.5886`** | — |

- **Conversion Finding:** Group B increased conversion by **`+0.75` percentage points** (`3.88%` to `4.63%`; 95% CI: `+0.24` to `+1.27 pp`; two-sided `z = 2.896`, `p = 0.0038 < 0.05`).
- **Revenue per Visitor Finding:** Mean revenue per visitor (including `Rs 0` non-converters) moved from `Rs 78.45` to `Rs 81.56`, but Welch's t-test gives **`p = 0.5886`**, which is **not statistically significant**. More visitors placed orders, yet high order-value variance means the test does not establish a reliable lift in revenue per visitor (distinct from average order value among buyers alone).

## Segments

Device-level conversion breakdown from `abtest.segment_report(df, by="device")`:

| Device | Users A | Users B | Rate A % | Rate B % | Difference (pp) | Unadjusted p-value | Bonferroni p-value |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Android** | 7,137 | 7,089 | 3.43 | 4.70 | +1.26 | `0.0001` | **`0.0003`** |
| **Desktop** | 2,981 | 3,022 | 4.46 | 5.29 | +0.83 | `0.1343` | **`0.4029`** |
| **iOS** | 1,900 | 1,871 | 4.63 | 3.31 | -1.32 | `0.0384` | **`0.1152`** |

- **Android:** Strong, statistically significant improvement (`+1.26 pp`) that remains highly significant after Bonferroni adjustment (`p_bonferroni = 0.0003`).
- **Desktop:** Positive point estimate (`+0.83 pp`), not statistically significant (`p = 0.1343`, `p_bonferroni = 0.4029`).
- **iOS Multiple-Testing Caution:** Although the unadjusted iOS p-value is `0.0384` (`-1.32 pp`), three device segments were tested simultaneously. Applying the Bonferroni correction (`min(1, 0.0384 * 3)`) raises the adjusted p-value to **`0.1152`** (`> 0.05`). Therefore, the observed iOS drop is **not sufficient statistical evidence** to conclude that the new checkout harms iOS conversion.

## Recommendation

- **Structured Recommendation Points:**
  - Roll out the one-page checkout on **Android** (and consider broader rollout with monitoring), supported by the overall conversion lift (`p = 0.0038`) and strong Android gain (`p_bonferroni = 0.0003`).
  - **Do not treat the unadjusted iOS dip as proven harm**, but run a **focused QA / UI check on iOS Safari/mobile viewport** and consider an iOS-specific follow-up test before full iOS replacement if any UX friction is spotted.
  - Continue tracking **revenue per visitor** post-launch because conversion improved while revenue-per-visitor variance prevented confirming a statistically significant revenue lift (`p = 0.5886`).

## Limits

- **Revenue Power & Variance:** Order values vary widely (`Rs 0` to `Rs 9,340`), making `revenue` per visitor underpowered to detect modest revenue differences over 4 weeks.
- **No Qualitative / Funnel Telemetry:** `data/experiment.csv` lacks step-level drop-off, page-load latency, payment-failure, or browser-version metadata needed to verify why iOS or Desktop differed.
- **Next Measurements Needed:** Track checkout step-completion funnel by OS/browser, repeat-purchase / return rates on orders from Checkout B, and post-rollout revenue per visitor over a longer window.
