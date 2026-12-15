# Task 4 — AI_Log Evidence Notes (For Student Transfer to Google Sheet `AI_Log`)

**Student:** Nandhakumar (`URK23AI1028`)  
**Tool:** Antigravity AI  
**Note:** Google Sheet `AI_Log` must be updated manually by the student using these verified notes.

## 1. Required Task 4 Prompts

### Prompt 1 — Population vs. Sample Standard Deviation
- **Exact Prompt:** *"Explain the difference between population and sample standard deviation with the numbers 2, 4, 4, 4, 5, 5, 7, 9. Why does a sample divide by n − 1?"*
- **AI Suggestion Summary:** Population SD divides the sum of squared deviations (`32`) by `n = 8` (`sqrt(32/8) = 2.0`), treating the 8 values as the complete population. Sample SD divides by `n - 1 = 7` (`sqrt(32/7) = 2.138`) to apply Bessel's correction because deviations around the sample mean underestimate true population variance by `(n - 1) / n`.
- **Independent Verification:** Verified `sample_std([2, 4, 4, 4, 5, 5, 7, 9])`: buggy `stats_utils.py` returned `2.0`, failing `test_sample_std_divides_by_n_minus_1` (`expected 2.138`); fixed implementation dividing by `n - 1` returned `2.138`.
- **Accepted / Rejected:** Accepted mathematical explanation and Bessel's correction; implemented in commit `582ba84`.

### Prompt 2 — Single Function + Failing Test Diagnosis (`proportion_ci`)
- **Exact Prompt:** *"Why does this test fail? Explain, but do not rewrite the whole function."* (Scoped strictly to `proportion_ci` and `test_proportion_ci_exact_and_invalid` returning `(0.0397, 0.0403)` instead of `(0.0289, 0.0511)`.)
- **AI Suggestion Summary:** Identified that `se = math.sqrt(p * (1 - p)) / n` divided by `n` outside the square root instead of inside `math.sqrt(p * (1 - p) / n)`, shrinking the standard error by a factor of `sqrt(1200) ≈ 34.64`.
- **Did AI Find the Bug?:** Yes — localized the exact operator-precedence error without rewriting the module.
- **Independent Verification:** Verified `sqrt(0.04 * 0.96 / 1200) = 0.0056568...`, yielding `0.04 ± 1.96 * 0.005657 = (0.0289, 0.0511)`. Committed in `8ba1fb5`.

## 2. Code Blocks Marked `# AI-assisted (Antigravity), reviewed and validated by me.`
- Cross-module tests in `tests/test_ds.py` (`test_analysis_cleaning_kpis_and_invalid_flag`, `test_forecast_baseline_what_if_and_cli`) — verified via `python -m pytest tests/test_ds.py -v` (`15 passed`).

## 3. Summary Checklist for Google Sheet `AI_Log` (Tasks 1–4)
- **Task 1:** Order cleaning rules (`R1`–`R8`) & Simpson's Paradox zone analysis (`analysis.py`, `queries.sql`).
- **Task 2:** Plain-English p-value / 95% CI explanation (`3.88%` vs `4.63%`, `p = 0.0038`) + Python z-test & peeking cross-checks (`abtest.py`).
- **Task 3:** Festival coefficient & CI explanation (`181.8`) + chronological split + omitted-variable confounding cross-check (`13.084` vs `5.157`) (`forecast.py`).
- **Task 4:** Sample SD Bessel's correction (`n - 1`) + single-function failing-test diagnosis (`proportion_ci`) (`stats_utils.py`, `BUGS.md`).
- **3-Line Reflection Draft Notes (Student to Edit in Own Words):**
  1. Using failing tests before editing helped confirm the exact numerical discrepancy on all six helper functions.
  2. Cross-checking AI explanations against independent Python/statistical calculations caught potential pitfalls (such as integer division, one-sided tails, and `sqrt(p*(1-p))/n`).
  3. Keeping commits isolated to one fix plus its test made each statistical correction auditable.
