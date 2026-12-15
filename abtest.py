"""Nesavu Handlooms Checkout A/B Testing Pipeline (Task 2)."""

import argparse
import math
from statistics import NormalDist
import sys
from typing import Any

import pandas as pd
from scipy import stats


DEFAULT_BASELINE_RATE = 0.04
DEFAULT_MDE = 0.008
DEFAULT_ALPHA = 0.05
DEFAULT_POWER = 0.80
CI_Z_CRITICAL = 1.96
SRM_ALERT_THRESHOLD = 0.01


def load_experiment(path: str = "data/experiment.csv") -> pd.DataFrame:
    """Load the experiment CSV dataset without altering source values."""
    return pd.read_csv(path)


# AI-assisted (Antigravity), checked by me.
def sample_size_per_group(
    p_base: float,
    mde: float,
    alpha: float = DEFAULT_ALPHA,
    power: float = DEFAULT_POWER,
) -> int:
    """Compute required sample size per group for a two-proportion z-test."""
    if not (0 < p_base < 1):
        raise ValueError(f"p_base must be in (0, 1), got {p_base}.")
    if mde <= 0 or (p_base + mde) >= 1:
        raise ValueError(f"mde must be > 0 with p_base + mde < 1, got {mde}.")
    if not (0 < alpha < 1):
        raise ValueError(f"alpha must be in (0, 1), got {alpha}.")
    if not (0 < power < 1):
        raise ValueError(f"power must be in (0, 1), got {power}.")

    p1 = p_base
    p2 = p_base + mde
    p_bar = (p1 + p2) / 2.0
    norm = NormalDist()
    z_a = norm.inv_cdf(1.0 - alpha / 2.0)
    z_b = norm.inv_cdf(power)

    numerator = z_a * math.sqrt(2.0 * p_bar * (1.0 - p_bar)) + z_b * math.sqrt(
        p1 * (1.0 - p1) + p2 * (1.0 - p2)
    )
    return math.ceil((numerator / mde) ** 2)


# AI-assisted (Antigravity), checked by me.
def srm_check(n_a: int, n_b: int) -> float:
    """Run a chi-square Sample Ratio Mismatch check and return p-value (4 decimals)."""
    if n_a <= 0 or n_b <= 0:
        raise ValueError(f"Group sizes must be positive, got n_a={n_a}, n_b={n_b}.")
    _, p_value = stats.chisquare([n_a, n_b])
    return round(float(p_value), 4)


# AI-assisted (Antigravity), checked by me.
def proportion_test(
    conv_a: int, n_a: int, conv_b: int, n_b: int
) -> dict[str, float]:
    """Run pooled two-proportion z-test (B vs A) with unpooled 95% CI."""
    if n_a <= 0 or n_b <= 0:
        raise ValueError(f"Sample sizes must be positive, got n_a={n_a}, n_b={n_b}.")
    if not (0 <= conv_a <= n_a) or not (0 <= conv_b <= n_b):
        raise ValueError(
            f"Conversions must satisfy 0 <= conv <= n: A={conv_a}/{n_a}, B={conv_b}/{n_b}."
        )

    rate_a = conv_a / n_a
    rate_b = conv_b / n_b
    diff = rate_b - rate_a
    pooled_rate = (conv_a + conv_b) / (n_a + n_b)
    pooled_se = math.sqrt(pooled_rate * (1.0 - pooled_rate) * (1.0 / n_a + 1.0 / n_b))

    if pooled_se == 0.0:
        z_score = 0.0
        p_value = 1.0
    else:
        z_score = diff / pooled_se
        p_value = 2.0 * (1.0 - NormalDist().cdf(abs(z_score)))

    unpooled_se = math.sqrt(
        (rate_a * (1.0 - rate_a) / n_a) + (rate_b * (1.0 - rate_b) / n_b)
    )
    ci_low = diff - CI_Z_CRITICAL * unpooled_se
    ci_high = diff + CI_Z_CRITICAL * unpooled_se

    return {
        "rate_a": round(rate_a, 4),
        "rate_b": round(rate_b, 4),
        "diff": round(diff, 4),
        "z": round(z_score, 3),
        "p_value": round(p_value, 4),
        "ci_low": round(ci_low, 4),
        "ci_high": round(ci_high, 4),
    }


def _group_counts(df: pd.DataFrame) -> tuple[int, int, int, int]:
    """Extract visitor and conversion counts for groups A and B."""
    group_a = df.loc[df["group"] == "A"]
    group_b = df.loc[df["group"] == "B"]
    n_a = int(len(group_a))
    n_b = int(len(group_b))
    if n_a == 0 or n_b == 0:
        raise ValueError(f"Both groups A and B must be non-empty (A={n_a}, B={n_b}).")
    conv_a = int(group_a["converted"].sum())
    conv_b = int(group_b["converted"].sum())
    return conv_a, n_a, conv_b, n_b


def test_groups(df: pd.DataFrame) -> dict[str, float]:
    """Run overall conversion proportion test for group B versus group A."""
    conv_a, n_a, conv_b, n_b = _group_counts(df)
    return proportion_test(conv_a, n_a, conv_b, n_b)


# AI-assisted (Antigravity), checked by me.
def revenue_test(df: pd.DataFrame) -> dict[str, float]:
    """Compare revenue per visitor (including zeros) via Welch's two-sample t-test."""
    rev_a = df.loc[df["group"] == "A", "revenue"].astype(float)
    rev_b = df.loc[df["group"] == "B", "revenue"].astype(float)
    if len(rev_a) < 2 or len(rev_b) < 2:
        raise ValueError(
            f"Each group needs at least 2 observations for Welch t-test (A={len(rev_a)}, B={len(rev_b)})."
        )

    t_stat, p_value = stats.ttest_ind(rev_b, rev_a, equal_var=False)
    return {
        "mean_a": round(float(rev_a.mean()), 2),
        "mean_b": round(float(rev_b.mean()), 2),
        "t": round(float(t_stat), 3),
        "p_value": round(float(p_value), 4),
    }


# AI-assisted (Antigravity), checked by me.
def segment_report(df: pd.DataFrame, by: str = "device") -> pd.DataFrame:
    """Build A-Z sorted segment conversion table with Bonferroni-adjusted p-values."""
    if by not in df.columns:
        raise ValueError(f"Segment column '{by}' not found in DataFrame.")

    segments = sorted(df[by].dropna().unique().tolist())
    n_segments = len(segments)
    columns = [
        "users_a",
        "users_b",
        "rate_a_pct",
        "rate_b_pct",
        "diff_pts",
        "p_value",
        "p_bonferroni",
    ]
    if n_segments == 0:
        return pd.DataFrame(columns=columns)

    rows: list[dict[str, Any]] = []
    for segment in segments:
        subset = df.loc[df[by] == segment]
        conv_a, n_a, conv_b, n_b = _group_counts(subset)
        res = proportion_test(conv_a, n_a, conv_b, n_b)
        p_bonf = round(min(1.0, res["p_value"] * n_segments), 4)
        rows.append(
            {
                by: segment,
                "users_a": n_a,
                "users_b": n_b,
                "rate_a_pct": round((conv_a / n_a) * 100.0, 2),
                "rate_b_pct": round((conv_b / n_b) * 100.0, 2),
                "diff_pts": round(((conv_b / n_b) - (conv_a / n_a)) * 100.0, 2),
                "p_value": res["p_value"],
                "p_bonferroni": p_bonf,
            }
        )

    table = pd.DataFrame(rows).set_index(by)
    return table[columns]


# AI-assisted (Antigravity), checked by me.
def main(argv: list[str] | None = None) -> int:
    """Execute the Task 2 A/B test analysis pipeline from the CLI."""
    parser = argparse.ArgumentParser(
        description="Analyze Nesavu Handlooms checkout A/B experiment."
    )
    parser.add_argument(
        "input_csv",
        nargs="?",
        default="data/experiment.csv",
        help="Path to experiment CSV (default: data/experiment.csv)",
    )
    args = parser.parse_args(argv)

    df = load_experiment(args.input_csv)
    _, n_a, _, n_b = _group_counts(df)
    srm_p = srm_check(n_a, n_b)
    req_n = sample_size_per_group(
        DEFAULT_BASELINE_RATE, DEFAULT_MDE, DEFAULT_ALPHA, DEFAULT_POWER
    )
    conv_res = test_groups(df)
    rev_res = revenue_test(df)
    table = segment_report(df, by="device")

    print(f"Users: A = {n_a}, B = {n_b} (SRM p-value = {srm_p:.4f})")
    if srm_p < SRM_ALERT_THRESHOLD:
        print(
            "WARNING: SRM p-value < 0.01 indicates a potentially broken random split; "
            "results cannot be trusted without investigation."
        )
    print(f"Required sample size: {req_n} users per group for a 0.8-point lift from 4%.")
    print(
        f"Conversion: A = {conv_res['rate_a'] * 100:.2f}%, "
        f"B = {conv_res['rate_b'] * 100:.2f}%, "
        f"Lift = {conv_res['diff'] * 100:+.2f} percentage points"
    )
    print(
        f"95% CI = {conv_res['ci_low'] * 100:+.2f} to {conv_res['ci_high'] * 100:+.2f} "
        f"percentage points, z = {conv_res['z']:.3f}, p-value = {conv_res['p_value']:.4f}"
    )
    print(
        f"Revenue per user: A = Rs {rev_res['mean_a']:.2f}, "
        f"B = Rs {rev_res['mean_b']:.2f}, Welch p-value = {rev_res['p_value']:.4f}"
    )
    print("Device report:")
    print(table.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
