"""Nesavu Handlooms Weekly Order Forecasting & Driver Analysis (Task 3)."""

import argparse
from pathlib import Path
import sys
from typing import Iterable

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


FORMULA = "orders ~ week_no + festival + ad_spend_k + discount_pct"
NO_FESTIVAL = "orders ~ week_no + ad_spend_k + discount_pct"
REQUIRED_COLUMNS = ["week_start", "orders", "ad_spend_k", "discount_pct", "festival"]
BASELINE_WINDOW = 8


# AI-assisted (Antigravity), reviewed and validated by me.
def load_weekly(path: str = "data/weekly_orders.csv") -> pd.DataFrame:
    """Load weekly orders CSV, validate schema/chronology, and add sequential week_no."""
    df = pd.read_csv(path, parse_dates=["week_start"])
    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns in weekly dataset: {missing_cols}")
    if len(df) == 0:
        raise ValueError("Weekly dataset is empty.")
    if not pd.api.types.is_datetime64_any_dtype(df["week_start"]):
        raise ValueError("Column 'week_start' must parse as datetime.")
    if df[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError("Weekly dataset contains unexpected missing values.")
    if not df["week_start"].is_monotonic_increasing:
        raise ValueError("Column 'week_start' must be in chronological order.")

    for num_col in ("orders", "ad_spend_k", "discount_pct", "festival"):
        if not pd.api.types.is_numeric_dtype(df[num_col]):
            raise ValueError(f"Column '{num_col}' must be numeric.")

    result = df.copy()
    result["week_no"] = range(1, len(result) + 1)
    return result


# AI-assisted (Antigravity), reviewed and validated by me.
def time_split(
    df: pd.DataFrame, test_weeks: int = 16
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Chronologically split df into train and last test_weeks without shuffling."""
    if not isinstance(test_weeks, int) or isinstance(test_weeks, bool):
        raise ValueError(f"test_weeks must be an integer, got {test_weeks!r}.")
    if test_weeks <= 0 or test_weeks >= len(df):
        raise ValueError(
            f"test_weeks must be between 1 and {len(df) - 1}, got {test_weeks}."
        )

    split_idx = len(df) - test_weeks
    train = df.iloc[:split_idx].copy()
    test = df.iloc[split_idx:].copy()
    return train, test


def fit_model(train: pd.DataFrame, formula: str = FORMULA):
    """Fit an OLS regression model on training data using statsmodels formula API."""
    if not isinstance(formula, str) or not formula.strip():
        raise ValueError("formula must be a non-empty string.")
    return smf.ols(formula, data=train).fit()


# AI-assisted (Antigravity), reviewed and validated by me.
def coef_table(results) -> pd.DataFrame:
    """Extract coefficients, 95% confidence intervals, and p-values rounded to 3 decimals."""
    conf_int = results.conf_int()
    table = pd.DataFrame(
        {
            "coef": results.params,
            "ci_low": conf_int[0],
            "ci_high": conf_int[1],
            "p_value": results.pvalues,
        },
        index=results.params.index,
    )
    return table.round(3)


def baseline_forecast(train: pd.DataFrame, test: pd.DataFrame) -> pd.Series:
    """Predict constant mean of the last 8 training weeks across the test index."""
    if len(train) < BASELINE_WINDOW:
        raise ValueError(
            f"At least {BASELINE_WINDOW} training weeks are required, got {len(train)}."
        )
    mean_orders = float(train["orders"].iloc[-BASELINE_WINDOW:].mean())
    return pd.Series(mean_orders, index=test.index, dtype=float)


# AI-assisted (Antigravity), reviewed and validated by me.
def _validate_eval_arrays(
    actual: Iterable[float], predicted: Iterable[float]
) -> tuple[np.ndarray, np.ndarray]:
    """Validate and convert actual and predicted sequences to matching 1D float arrays."""
    act = np.asarray(list(actual) if not hasattr(actual, "__len__") else actual, dtype=float)
    pred = np.asarray(
        list(predicted) if not hasattr(predicted, "__len__") else predicted, dtype=float
    )
    if act.ndim != 1 or pred.ndim != 1 or len(act) == 0:
        raise ValueError("actual and predicted must be non-empty 1D sequences.")
    if len(act) != len(pred):
        raise ValueError(
            f"Length mismatch: actual has {len(act)} items, predicted has {len(pred)}."
        )
    if not np.all(np.isfinite(act)) or not np.all(np.isfinite(pred)):
        raise ValueError("actual and predicted must contain only finite numeric values.")
    return act, pred


def mae(actual: Iterable[float], predicted: Iterable[float]) -> float:
    """Compute Mean Absolute Error rounded to 1 decimal place."""
    act, pred = _validate_eval_arrays(actual, predicted)
    return round(float(np.mean(np.abs(act - pred))), 1)


def mape(actual: Iterable[float], predicted: Iterable[float]) -> float:
    """Compute Mean Absolute Percentage Error (%) rounded to 1 decimal place."""
    act, pred = _validate_eval_arrays(actual, predicted)
    if np.any(act == 0.0):
        raise ValueError(
            "MAPE cannot be computed when actual values contain zero (would cause division by zero)."
        )
    pct_errors = np.abs((act - pred) / act) * 100.0
    return round(float(np.mean(pct_errors)), 1)


# AI-assisted (Antigravity), reviewed and validated by me.
def what_if(
    results, week_no: int, festival: int, ad_spend_k: float, discount_pct: float
) -> tuple[int, int, int]:
    """Return rounded (forecast, obs_ci_lower, obs_ci_upper) 95% prediction interval."""
    row = pd.DataFrame(
        [
            {
                "week_no": week_no,
                "festival": festival,
                "ad_spend_k": ad_spend_k,
                "discount_pct": discount_pct,
            }
        ]
    )
    frame = results.get_prediction(row).summary_frame(alpha=0.05)
    forecast = int(round(float(frame["mean"].iloc[0])))
    low = int(round(float(frame["obs_ci_lower"].iloc[0])))
    high = int(round(float(frame["obs_ci_upper"].iloc[0])))
    return forecast, low, high


# AI-assisted (Antigravity), reviewed and validated by me.
def plot_forecast(
    df: pd.DataFrame,
    test: pd.DataFrame,
    model_pred: pd.Series,
    baseline_pred: pd.Series,
    output_path: str = "out/forecast.png",
) -> None:
    """Plot 104-week actual orders alongside 16-week test regression and baseline forecasts."""
    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(11, 5.4))
    ax.plot(
        df["week_start"],
        df["orders"],
        color="#1f5a8a",
        linewidth=1.9,
        marker="o",
        markersize=3.2,
        label="Actual Weekly Orders (104 weeks)",
    )
    ax.plot(
        test["week_start"],
        model_pred,
        color="#d97706",
        linewidth=2.2,
        linestyle="--",
        marker="s",
        markersize=4.2,
        label="OLS Regression Test Forecast (16 weeks)",
    )
    ax.plot(
        test["week_start"],
        baseline_pred,
        color="#6b7280",
        linewidth=2.0,
        linestyle=":",
        label="8-Week Mean Baseline Forecast",
    )

    split_date = test["week_start"].iloc[0]
    y_min, y_max = ax.get_ylim()
    ax.set_ylim(y_min, y_max * 1.06)
    ax.axvline(split_date, color="#374151", linestyle="-.", linewidth=1.1, alpha=0.8)
    ax.text(
        split_date,
        y_max * 1.03,
        f" Test Start ({split_date.strftime('%Y-%m-%d')})",
        fontsize=8.5,
        color="#374151",
        va="top",
        ha="left",
    )

    ax.set_title(
        "Nesavu Handlooms — Weekly Orders & 16-Week Out-of-Sample Forecast",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Week Start Date", fontsize=10, labelpad=8)
    ax.set_ylabel("Weekly Orders", fontsize=10, labelpad=8)
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    plt.xticks(rotation=30, ha="right", fontsize=9)
    plt.yticks(fontsize=9)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, loc="upper left", fontsize=9)

    fig.tight_layout()
    fig.savefig(out_file, dpi=150, bbox_inches="tight")
    plt.close(fig)


# AI-assisted (Antigravity), reviewed and validated by me.
def main(argv: list[str] | None = None) -> int:
    """Run the Task 3 forecasting pipeline, driver analysis, and chart generation."""
    parser = argparse.ArgumentParser(
        description="Forecast Nesavu Handlooms weekly orders using OLS regression."
    )
    parser.add_argument(
        "input_csv",
        nargs="?",
        default="data/weekly_orders.csv",
        help="Path to weekly orders CSV (default: data/weekly_orders.csv)",
    )
    args = parser.parse_args(argv)

    df = load_weekly(args.input_csv)
    train, test = time_split(df, test_weeks=16)
    first_test_date = test["week_start"].iloc[0].strftime("%Y-%m-%d")

    print(
        f"Dataset: {len(df)} weeks x {df.shape[1]} columns "
        f"({df['week_start'].min().strftime('%Y-%m-%d')} to {df['week_start'].max().strftime('%Y-%m-%d')})"
    )
    print(
        f"Chronological split: {len(train)} training weeks, {len(test)} test weeks "
        f"(first test week: {first_test_date})"
    )

    main_model = fit_model(train, formula=FORMULA)
    table = coef_table(main_model)
    test_pred = main_model.predict(test)
    base_pred = baseline_forecast(train, test)

    model_mae = mae(test["orders"], test_pred)
    model_mape = mape(test["orders"], test_pred)
    base_mae = mae(test["orders"], base_pred)
    base_mape = mape(test["orders"], base_pred)

    print(f"\nMain Model Training R-squared: {main_model.rsquared:.3f}")
    print("Coefficient Table (95% CI):")
    print(table.to_string())
    print(f"\nModel Test MAE: {model_mae:.1f}, Model Test MAPE: {model_mape:.1f}%")
    print(f"Baseline Test MAE: {base_mae:.1f}, Baseline Test MAPE: {base_mape:.1f}%")
    beats = model_mae < base_mae and model_mape < base_mape
    print(
        f"Baseline comparison: Regression {'beats' if beats else 'does not beat'} "
        f"the 8-week baseline (MAE {model_mae:.1f} vs {base_mae:.1f}; "
        f"MAPE {model_mape:.1f}% vs {base_mape:.1f}%)."
    )

    no_fest_model = fit_model(train, formula=NO_FESTIVAL)
    ad_full = float(main_model.params["ad_spend_k"])
    ad_no_fest = float(no_fest_model.params["ad_spend_k"])
    print(
        f"\nNO_FESTIVAL ad_spend_k coefficient: {ad_no_fest:.3f} "
        f"(vs {ad_full:.3f} in full model)"
    )
    print(
        "Explanation: Nesavu spends more on ads during festival weeks, and festivals independently "
        "drive higher demand; omitting 'festival' causes 'ad_spend_k' to absorb confounded festival demand."
    )

    full_model = fit_model(df, formula=FORMULA)
    pongal_forecast, pongal_low, pongal_high = what_if(
        full_model, week_no=107, festival=1, ad_spend_k=25, discount_pct=15
    )
    print(
        f"\nPongal 2026 Planning Forecast (not a guarantee): {pongal_forecast} orders "
        f"(95% prediction interval: {pongal_low} to {pongal_high})"
    )

    plot_forecast(df, test, test_pred, base_pred, output_path="out/forecast.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
