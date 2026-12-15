# BUGS.md — Task 4 Statistical Helper Debugging Log

This document records the test-driven debugging of six intentional statistical bugs in `stats_utils.py` (starter version preserved in commit `1cfdfb5`, blob `943f3c05efd2879c0a5fd49621bd143bfd7c8043`). Each bug was first exposed with a failing `pytest` test in `tests/test_ds.py`, fixed using standard-library Python only, verified across the test suite, and committed individually.

## Six Statistical Helper Bugs & Fixes

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `pct_change(old, new)` | `pct_change(200, 250)` returned `20.0` instead of `25.0`, and `pct_change(250, 200)` returned `-25.0` instead of `-20.0`; `old=0` was not guarded | Line 8 divided by `new` (`(new - old) / new * 100`) instead of dividing by `old` | Raised `ValueError` when `old == 0`, and changed denominator to `old`: `round((new - old) / old * 100, 1)` (commit `14e6206`) | `test_pct_change_uses_old_value` failed with `assert 20.0 == 25.0` and `test_pct_change_negative_and_zero_old` failed with `assert -25.0 == -20.0` |
| 2 | `sample_std(values)` | `sample_std([2, 4, 4, 4, 5, 5, 7, 9])` returned `2.0` (population SD) instead of `2.138` (sample SD); empty or single-item inputs caused `ZeroDivisionError` | Line 14 divided squared deviations by `len(values)` (`n`) instead of `n - 1` (Bessel's correction) | Validated `len(values) >= 2` (`ValueError` otherwise) and divided by `n - 1` (commit `582ba84`) | `test_sample_std_divides_by_n_minus_1` failed with `assert 2.0 == 2.138` and `test_sample_std_insufficient_values` raised `ZeroDivisionError` |
| 3 | `proportion_ci(successes, n, z=1.96)` | `proportion_ci(48, 1200)` returned `(0.0397, 0.0403)` instead of `(0.0289, 0.0511)` (interval ~35x too narrow) | Line 20 placed `/ n` outside the square root (`math.sqrt(p * (1 - p)) / n`) instead of inside `math.sqrt(p * (1 - p) / n)` | Validated `n > 0` and `0 <= successes <= n`, and moved `/ n` inside `math.sqrt(p * (1 - p) / n)` (commit `8ba1fb5`) | `test_proportion_ci_exact_and_invalid` failed with `assert (0.0397, 0.0403) == (0.0289, 0.0511)` |
| 4 | `two_sided_p(z)` | `two_sided_p(1.96)` returned `0.025` (one-sided), `two_sided_p(-2.896)` returned `0.9981` (upper tail from negative z), and `two_sided_p(0)` returned `0.5` | Line 26 computed `1 - NormalDist().cdf(z)`, omitting both `abs(z)` and multiplying by `2` | Computed two-tailed probability using `round(2 * NormalDist().cdf(-abs(z)), 4)` (commit `f199c45`) | `test_two_sided_p_positive_negative_and_zero` failed with `assert 0.025 == 0.05` |
| 5 | `bonferroni(p_values)` | `bonferroni([0.0001, 0.1343, 0.0384])` returned `[0.0, 0.0448, 0.0128]` (shrunk p-values instead of inflating them) and had no cap at `1.0` | Line 32 divided `p / k` instead of multiplying `p * k` and capping at `1.0` | Handled empty input (`[]`), validated `0 <= p <= 1`, and returned `[round(min(1.0, p * k), 4) for p in p_list]` (commit `eca4153`) | `test_bonferroni_adjusts_caps_and_validates` failed with `assert [0.0, 0.0448, 0.0128] == [0.0003, 0.4029, 0.1152]` |
| 6 | `mape(actual, forecast)` | `mape([100, 0, 200], [90, 5, 230])` crashed with `ZeroDivisionError`; mismatched input lengths were silently truncated by `zip` | Line 37 divided by `abs(a)` without skipping `a == 0` or checking input lengths | Validated equal input lengths, skipped entries where `a == 0`, and raised `ValueError` if all actual values are zero or input is empty (commit `deb963e`) | `test_mape_skips_zero_and_validates_inputs` failed with `ZeroDivisionError: division by zero` |

## Verification Outputs (After Fixes)

Executed directly against the fixed `stats_utils.py`:

```text
pct_change(200, 250) -> 25.0
pct_change(250, 200) -> -20.0
sample_std([2, 4, 4, 4, 5, 5, 7, 9]) -> 2.138
proportion_ci(48, 1200) -> (0.0289, 0.0511)
two_sided_p(1.96) -> 0.05
two_sided_p(-2.896) -> 0.0038
two_sided_p(0) -> 1.0
bonferroni([0.0001, 0.1343, 0.0384]) -> [0.0003, 0.4029, 0.1152]
bonferroni([0.02, 0.5]) -> [0.04, 1.0]
mape([100, 0, 200], [90, 5, 230]) -> 12.5
```
