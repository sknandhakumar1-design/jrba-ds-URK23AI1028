# stats_utils.py - Nesavu Handlooms statistics helpers (written by the previous analyst)
import math
from statistics import NormalDist


def pct_change(old, new):
    """Percentage change from old to new, 1 decimal. pct_change(200, 250) -> 25.0"""
    if old == 0:
        raise ValueError("Percentage change is undefined when old is zero.")
    return round((new - old) / old * 100, 1)


def sample_std(values):
    """Sample standard deviation (divide by n - 1), rounded to 3 decimals."""
    values = list(values)
    n = len(values)
    if n < 2:
        raise ValueError("Sample standard deviation requires at least 2 values.")
    mean = sum(values) / n
    return round(math.sqrt(sum((v - mean) ** 2 for v in values) / (n - 1)), 3)


def proportion_ci(successes, n, z=1.96):
    """95% confidence interval (low, high) for a proportion, each rounded to 4 decimals."""
    if n <= 0 or not (0 <= successes <= n):
        raise ValueError(f"Invalid counts: successes={successes}, n={n}.")
    p = successes / n
    se = math.sqrt(p * (1 - p) / n)
    return round(p - z * se, 4), round(p + z * se, 4)


def two_sided_p(z):
    """Two-sided p-value for a z-score, rounded to 4 decimals. Works for negative z too."""
    return round(2 * NormalDist().cdf(-abs(z)), 4)


def bonferroni(p_values):
    """Bonferroni: multiply each p-value by the number of tests, cap at 1.0, 4 decimals."""
    p_list = list(p_values)
    if not p_list:
        return []
    for p in p_list:
        if not (0.0 <= p <= 1.0):
            raise ValueError(f"p-value must be in [0, 1], got {p}.")
    k = len(p_list)
    return [round(min(1.0, p * k), 4) for p in p_list]


def mape(actual, forecast):
    """Mean absolute percentage error in %, 1 decimal. Skip weeks where actual is 0."""
    actual_list = list(actual)
    forecast_list = list(forecast)
    if len(actual_list) != len(forecast_list):
        raise ValueError(
            f"Length mismatch: actual has {len(actual_list)} items, forecast has {len(forecast_list)}."
        )
    errors = [abs(a - f) / abs(a) for a, f in zip(actual_list, forecast_list) if a != 0]
    if not errors:
        raise ValueError("MAPE is undefined when all actual values are zero or input is empty.")
    return round(sum(errors) / len(errors) * 100, 1)
