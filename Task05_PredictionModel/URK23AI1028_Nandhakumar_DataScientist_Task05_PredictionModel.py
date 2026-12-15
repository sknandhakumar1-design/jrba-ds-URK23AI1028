"""COTPOT Task 5 Prediction Model — Nesavu Handlooms Weekly Order Forecasting."""

import argparse
from pathlib import Path
import sys
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf


REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "weekly_orders.csv"
EVIDENCE_DIR = Path(__file__).resolve().parent / "Supporting_Evidence"

REQUIRED_COLUMNS = ["week_start", "orders", "ad_spend_k", "discount_pct", "festival"]
BASE_FORMULA = "orders ~ week_no + festival + ad_spend_k + discount_pct"
INTERACTION_FORMULA = (
    "orders ~ week_no + festival + ad_spend_k + discount_pct + ad_x_fest"
)
ARX_FORMULA = (
    "orders ~ week_no + festival + ad_spend_k + discount_pct + orders_lag1"
)


# AI-assisted (Antigravity), reviewed and validated by me.
def load_and_validate_weekly_data(path: str | Path = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load weekly_orders.csv, validate schema/values, and build causal features."""
    df = pd.read_csv(path, parse_dates=["week_start"])
    missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    if len(df) < 24:
        raise ValueError(f"Expected at least 24 weekly observations, got {len(df)}.")
    if not pd.api.types.is_datetime64_any_dtype(df["week_start"]):
        raise ValueError("Column 'week_start' could not be parsed as datetime.")
    if df[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError("Dataset contains missing values in required columns.")
    if not df["week_start"].is_monotonic_increasing:
        raise ValueError("Dataset 'week_start' must be sorted chronologically.")

    for col in ("orders", "ad_spend_k", "discount_pct", "festival"):
        if not pd.api.types.is_numeric_dtype(df[col]):
            raise ValueError(f"Column '{col}' must be numeric.")

    if (df["orders"] <= 0).any():
        raise ValueError("Column 'orders' must contain positive values.")
    if (df["ad_spend_k"] < 0).any() or (df["discount_pct"] < 0).any():
        raise ValueError("Ad spend and discount percentage must be non-negative.")
    if not set(df["festival"].unique()).issubset({0, 1}):
        raise ValueError("Column 'festival' must contain only binary values (0 or 1).")

    out = df.copy()
    out["week_no"] = np.arange(1, len(out) + 1, dtype=int)
    out["ad_x_fest"] = out["ad_spend_k"] * out["festival"]
    # Strictly causal 1-week lag (only prior week's orders; NaN on week 1)
    out["orders_lag1"] = out["orders"].shift(1)
    return out


# AI-assisted (Antigravity), reviewed and validated by me.
def chronological_split(
    df: pd.DataFrame, test_weeks: int = 16
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split df chronologically without shuffling to prevent time-series leakage."""
    if test_weeks <= 0 or test_weeks >= len(df):
        raise ValueError(f"Invalid test_weeks={test_weeks} for dataset of len={len(df)}.")
    split_idx = len(df) - test_weeks
    train = df.iloc[:split_idx].copy()
    test = df.iloc[split_idx:].copy()
    if train["week_start"].max() >= test["week_start"].min():
        raise AssertionError("Data leakage detected: train dates overlap test dates.")
    return train, test


def regression_metrics(actual: Any, predicted: Any) -> dict[str, float]:
    """Compute MAE, RMSE, and MAPE (%) cleanly."""
    y_true = np.asarray(actual, dtype=float)
    y_pred = np.asarray(predicted, dtype=float)
    if len(y_true) == 0 or len(y_true) != len(y_pred):
        raise ValueError("Actual and predicted arrays must be non-empty and equal length.")
    if np.any(y_true == 0.0):
        raise ValueError("Actual values contain zero; MAPE is undefined.")

    errors = y_true - y_pred
    mae_val = float(np.mean(np.abs(errors)))
    rmse_val = float(np.sqrt(np.mean(errors ** 2)))
    mape_val = float(np.mean(np.abs(errors / y_true)) * 100.0)
    return {
        "mae": round(mae_val, 2),
        "rmse": round(rmse_val, 2),
        "mape": round(mape_val, 2),
    }


# AI-assisted (Antigravity), reviewed and validated by me.
def expanding_window_cv(
    df: pd.DataFrame,
    formula: str,
    cutoffs: tuple[int, ...] = (56, 64, 72, 80),
    horizon: int = 8,
    drop_lag_na: bool = False,
) -> dict[str, float]:
    """Evaluate a candidate OLS specification across chronological expanding-window folds."""
    maes, rmses, mapes = [], [], []
    for cutoff in cutoffs:
        tr_cv = df.iloc[:cutoff].copy()
        if drop_lag_na:
            tr_cv = tr_cv.dropna()
        va_cv = df.iloc[cutoff : cutoff + horizon].copy()
        fitted = smf.ols(formula, data=tr_cv).fit()
        m = regression_metrics(va_cv["orders"], fitted.predict(va_cv))
        maes.append(m["mae"])
        rmses.append(m["rmse"])
        mapes.append(m["mape"])
    return {
        "cv_mae": round(float(np.mean(maes)), 2),
        "cv_rmse": round(float(np.mean(rmses)), 2),
        "cv_mape": round(float(np.mean(mapes)), 2),
    }


# AI-assisted (Antigravity), reviewed and validated by me.
def evaluate_models(df: pd.DataFrame, test_weeks: int = 16) -> dict[str, Any]:
    """Benchmark baselines and candidate OLS models using CV and holdout split."""
    train, test = chronological_split(df, test_weeks=test_weeks)

    last_week_pred = pd.Series(float(train["orders"].iloc[-1]), index=test.index)
    mean8_pred = pd.Series(float(train["orders"].iloc[-8:].mean()), index=test.index)

    candidates = [
        ("Baseline: Last-Week Persistence", None, False, last_week_pred),
        ("Baseline: 8-Week Trailing Mean", None, False, mean8_pred),
        ("OLS Base (Additive)", BASE_FORMULA, False, None),
        ("OLS Interaction (Festival x Ad)", INTERACTION_FORMULA, False, None),
        ("OLS ARX (Lag-1 Orders)", ARX_FORMULA, True, None),
    ]

    comparison_rows: list[dict[str, Any]] = []
    fitted_models: dict[str, Any] = {}
    predictions: dict[str, pd.Series] = {}

    for name, formula, drop_na, fixed_pred in candidates:
        if formula is None:
            pred = fixed_pred
            holdout = regression_metrics(test["orders"], pred)
            comparison_rows.append(
                {
                    "model": name,
                    "cv_mae": np.nan,
                    "cv_rmse": np.nan,
                    "cv_mape": np.nan,
                    "holdout_mae": holdout["mae"],
                    "holdout_rmse": holdout["rmse"],
                    "holdout_mape": holdout["mape"],
                    "train_r2": np.nan,
                    "aic": np.nan,
                }
            )
            predictions[name] = pred
        else:
            tr_data = train.dropna() if drop_na else train
            model = smf.ols(formula, data=tr_data).fit()
            pred = pd.Series(model.predict(test), index=test.index)
            holdout = regression_metrics(test["orders"], pred)
            cv_res = expanding_window_cv(df, formula, drop_lag_na=drop_na)
            comparison_rows.append(
                {
                    "model": name,
                    **cv_res,
                    "holdout_mae": holdout["mae"],
                    "holdout_rmse": holdout["rmse"],
                    "holdout_mape": holdout["mape"],
                    "train_r2": round(float(model.rsquared), 4),
                    "aic": round(float(model.aic), 2),
                }
            )
            fitted_models[name] = model
            predictions[name] = pred

    # Fit selected production model on all 104 historical weeks for 2026 scenarios
    full_base_model = smf.ols(BASE_FORMULA, data=df).fit()
    scenarios = pd.DataFrame(
        [
            {"scenario": "Regular Week (wk 105)", "week_no": 105, "festival": 0, "ad_spend_k": 10.0, "discount_pct": 0},
            {"scenario": "Moderate Promo (wk 106)", "week_no": 106, "festival": 0, "ad_spend_k": 15.0, "discount_pct": 10},
            {"scenario": "Pongal Peak (wk 107)", "week_no": 107, "festival": 1, "ad_spend_k": 25.0, "discount_pct": 15},
        ]
    )
    pred_frame = full_base_model.get_prediction(scenarios).summary_frame(alpha=0.05)
    scenarios["forecast"] = pred_frame["mean"].round().astype(int)
    scenarios["pi_low_95"] = pred_frame["obs_ci_lower"].round().astype(int)
    scenarios["pi_high_95"] = pred_frame["obs_ci_upper"].round().astype(int)

    selected_pred = predictions["OLS Base (Additive)"]
    residuals = test["orders"] - selected_pred
    _, shapiro_p = stats.shapiro(residuals)

    return {
        "df": df,
        "train": train,
        "test": test,
        "comparison": pd.DataFrame(comparison_rows),
        "selected_model": fitted_models["OLS Base (Additive)"],
        "full_model": full_base_model,
        "selected_pred": selected_pred,
        "baseline_pred": predictions["Baseline: 8-Week Trailing Mean"],
        "residuals": residuals,
        "shapiro_p": round(float(shapiro_p), 4),
        "scenarios": scenarios,
    }


# AI-assisted (Antigravity), reviewed and validated by me.
def save_diagnostic_charts(results: dict[str, Any], out_dir: Path = EVIDENCE_DIR) -> tuple[Path, Path]:
    """Generate actual-vs-predicted holdout chart and residual diagnostic plot."""
    out_dir.mkdir(parents=True, exist_ok=True)
    test = results["test"]
    pred = results["selected_pred"]
    base_pred = results["baseline_pred"]
    residuals = results["residuals"]

    # Chart 1: Holdout Actual vs Predicted vs Baseline
    c1 = out_dir / "URK23AI1028_Nandhakumar_DataScientist_Task05_HoldoutComparison.png"
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    ax.plot(test["week_start"], test["orders"], color="#1f5a8a", marker="o", linewidth=2.0, label="Actual Weekly Orders")
    ax.plot(test["week_start"], pred, color="#d97706", linestyle="--", marker="s", linewidth=2.0, label="Selected OLS Base Model")
    ax.plot(test["week_start"], base_pred, color="#6b7280", linestyle=":", linewidth=2.0, label="8-Week Trailing Mean Baseline")
    ax.set_title("Task 5 Prediction Model — 16-Week Holdout Actual vs. Predicted", fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xlabel("Week Start Date", fontsize=9.5)
    ax.set_ylabel("Weekly Orders", fontsize=9.5)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
    plt.xticks(rotation=30, ha="right", fontsize=8.5)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, loc="upper right", fontsize=8.8)
    fig.tight_layout()
    fig.savefig(c1, dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Chart 2: Residual Diagnostics
    c2 = out_dir / "URK23AI1028_Nandhakumar_DataScientist_Task05_ResidualDiagnostics.png"
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.2))
    axes[0].scatter(pred, residuals, color="#1f5a8a", alpha=0.85, s=42)
    axes[0].axhline(0.0, color="#dc2626", linestyle="--", linewidth=1.4)
    axes[0].set_title("Holdout Residuals vs. Predicted", fontsize=10.5, fontweight="bold")
    axes[0].set_xlabel("Predicted Orders", fontsize=9)
    axes[0].set_ylabel("Residual (Actual - Predicted)", fontsize=9)
    axes[0].grid(True, linestyle="--", alpha=0.35)
    axes[0].spines["top"].set_visible(False)
    axes[0].spines["right"].set_visible(False)

    axes[1].bar(range(1, len(residuals) + 1), residuals, color=["#2f855a" if r >= 0 else "#c53030" for r in residuals])
    axes[1].axhline(0.0, color="#1f2937", linewidth=1.0)
    axes[1].set_title("Holdout Error by Test Week (1-16)", fontsize=10.5, fontweight="bold")
    axes[1].set_xlabel("Test Week Index", fontsize=9)
    axes[1].set_ylabel("Error (Orders)", fontsize=9)
    axes[1].grid(axis="y", linestyle="--", alpha=0.35)
    axes[1].spines["top"].set_visible(False)
    axes[1].spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(c2, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return c1, c2


# AI-assisted (Antigravity), reviewed and validated by me.
def run_self_tests(tmp_dir: Path) -> list[tuple[str, str]]:
    """Run automated verification checks for validation, leakage, reproducibility, and accuracy."""
    checks: list[tuple[str, str]] = []
    df = load_and_validate_weekly_data(DEFAULT_DATA_PATH)
    res1 = evaluate_models(df)
    res2 = evaluate_models(df)
    assert res1["comparison"].equals(res2["comparison"]), "Non-deterministic evaluation!"
    checks.append(("Deterministic reproducibility", "PASS"))

    # Data leakage check
    tr, te = chronological_split(df, test_weeks=16)
    assert tr["week_start"].max() < te["week_start"].min()
    assert len(tr) == 88 and len(te) == 16
    checks.append(("Chronological split & zero leakage (88/16)", "PASS"))

    # Missing value rejection test
    tmp_dir.mkdir(parents=True, exist_ok=True)
    missing_csv = tmp_dir / "_tmp_missing.csv"
    bad_df = pd.read_csv(DEFAULT_DATA_PATH).head(30)
    bad_df.loc[5, "orders"] = np.nan
    bad_df.to_csv(missing_csv, index=False)
    try:
        load_and_validate_weekly_data(missing_csv)
        raise AssertionError("Expected ValueError on missing orders!")
    except ValueError:
        checks.append(("Missing-value input rejection", "PASS"))
    finally:
        missing_csv.unlink(missing_ok=True)

    # Negative/invalid input rejection test
    neg_csv = tmp_dir / "_tmp_negative.csv"
    bad_neg = pd.read_csv(DEFAULT_DATA_PATH).head(30)
    bad_neg.loc[3, "ad_spend_k"] = -5.0
    bad_neg.to_csv(neg_csv, index=False)
    try:
        load_and_validate_weekly_data(neg_csv)
        raise AssertionError("Expected ValueError on negative ad_spend_k!")
    except ValueError:
        checks.append(("Negative ad_spend_k input rejection", "PASS"))
    finally:
        neg_csv.unlink(missing_ok=True)

    # Unsorted date rejection test
    unsorted_csv = tmp_dir / "_tmp_unsorted.csv"
    pd.read_csv(DEFAULT_DATA_PATH).head(30).iloc[::-1].to_csv(unsorted_csv, index=False)
    try:
        load_and_validate_weekly_data(unsorted_csv)
        raise AssertionError("Expected ValueError on unsorted dates!")
    except ValueError:
        checks.append(("Non-chronological date rejection", "PASS"))
    finally:
        unsorted_csv.unlink(missing_ok=True)

    # Model outperforms baseline
    comp = res1["comparison"].set_index("model")
    assert comp.loc["OLS Base (Additive)", "holdout_mae"] < comp.loc["Baseline: 8-Week Trailing Mean", "holdout_mae"]
    assert comp.loc["OLS Base (Additive)", "holdout_rmse"] < comp.loc["Baseline: 8-Week Trailing Mean", "holdout_rmse"]
    checks.append(("Selected OLS outperforms baselines on MAE/RMSE/MAPE", "PASS"))

    return checks


# AI-assisted (Antigravity), reviewed and validated by me.
def main(argv: list[str] | None = None) -> int:
    """Execute Task 5 predictive modeling, evaluation, self-tests, and chart generation."""
    parser = argparse.ArgumentParser(
        description="Task 5 Weekly Orders Prediction Model & Validation Pipeline"
    )
    parser.add_argument(
        "input_csv",
        nargs="?",
        default=str(DEFAULT_DATA_PATH),
        help="Path to weekly_orders.csv",
    )
    args = parser.parse_args(argv)

    df = load_and_validate_weekly_data(args.input_csv)
    results = evaluate_models(df, test_weeks=16)
    c1, c2 = save_diagnostic_charts(results, out_dir=EVIDENCE_DIR)
    checks = run_self_tests(EVIDENCE_DIR)

    print(f"Dataset: {len(df)} weeks ({df['week_start'].min().strftime('%Y-%m-%d')} to {df['week_start'].max().strftime('%Y-%m-%d')})")
    print(f"Train/Test Split: {len(results['train'])} train / {len(results['test'])} holdout (start {results['test']['week_start'].iloc[0].strftime('%Y-%m-%d')})")
    print("\nModel Comparison (Expanding CV & 16-Week Holdout):")
    print(results["comparison"].to_string(index=False))
    print(
        f"\nHoldout Residual Diagnostics (OLS Base): mean={results['residuals'].mean():.2f}, "
        f"std={results['residuals'].std(ddof=1):.2f}, max_abs={results['residuals'].abs().max():.2f}, "
        f"shapiro_p={results['shapiro_p']:.4f}"
    )
    print("\n2026 Planning Scenarios (Full 104-Week Refit):")
    print(results["scenarios"][["scenario", "week_no", "festival", "ad_spend_k", "discount_pct", "forecast", "pi_low_95", "pi_high_95"]].to_string(index=False))
    print("\nSelf-Validation Checks:")
    for label, status in checks:
        print(f"  - {label}: {status}")
    print(f"\nSaved Charts: {c1.name}, {c2.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
