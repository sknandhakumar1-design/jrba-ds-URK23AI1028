"""Focused Task 3 tests for forecast.py covering all 22 assessment checks."""

from pathlib import Path

import pandas as pd
import pytest

import forecast


ROOT = Path(__file__).resolve().parent.parent


# AI-assisted (Antigravity), reviewed and validated by me.
def test_load_weekly_and_chronological_validation(tmp_path):
    df = forecast.load_weekly(str(ROOT / "data" / "weekly_orders.csv"))
    assert len(df) == 104
    assert pd.api.types.is_datetime64_any_dtype(df["week_start"])
    assert list(df["week_no"]) == list(range(1, 105))
    assert df["week_start"].is_monotonic_increasing

    bad_cols = tmp_path / "bad_cols.csv"
    df[["week_start", "orders"]].to_csv(bad_cols, index=False)
    with pytest.raises(ValueError):
        forecast.load_weekly(str(bad_cols))

    unsorted = tmp_path / "unsorted.csv"
    df.iloc[::-1].drop(columns=["week_no"]).to_csv(unsorted, index=False)
    with pytest.raises(ValueError):
        forecast.load_weekly(str(unsorted))


# AI-assisted (Antigravity), reviewed and validated by me.
def test_time_split_chronological_and_invalid_sizes():
    df = forecast.load_weekly(str(ROOT / "data" / "weekly_orders.csv"))
    train, test = forecast.time_split(df)

    assert len(train) == 88
    assert len(test) == 16
    assert test["week_start"].iloc[0].strftime("%Y-%m-%d") == "2025-09-08"
    assert list(train.index) == list(range(88))
    assert list(test.index) == list(range(88, 104))
    assert train["week_start"].max() < test["week_start"].min()

    with pytest.raises(ValueError):
        forecast.time_split(df, test_weeks=0)
    with pytest.raises(ValueError):
        forecast.time_split(df, test_weeks=104)
    with pytest.raises(ValueError):
        forecast.time_split(df, test_weeks=True)


# AI-assisted (Antigravity), reviewed and validated by me.
def test_fit_model_coef_table_and_omitted_variable():
    df = forecast.load_weekly(str(ROOT / "data" / "weekly_orders.csv"))
    train, _ = forecast.time_split(df)

    m1 = forecast.fit_model(train, formula=forecast.FORMULA)
    assert round(m1.rsquared, 3) == 0.965

    tbl = forecast.coef_table(m1)
    assert list(tbl.columns) == ["coef", "ci_low", "ci_high", "p_value"]
    assert list(tbl.index) == [
        "Intercept",
        "week_no",
        "festival",
        "ad_spend_k",
        "discount_pct",
    ]
    assert tbl.loc["Intercept", "coef"] == 220.306
    assert tbl.loc["week_no"].to_dict()["coef"] == 1.277
    assert tbl.loc["week_no", "ci_low"] == 1.101
    assert tbl.loc["week_no", "ci_high"] == 1.453
    assert tbl.loc["festival", "coef"] == 181.825
    assert tbl.loc["festival", "ci_low"] == 155.431
    assert tbl.loc["festival", "ci_high"] == 208.219
    assert tbl.loc["ad_spend_k", "coef"] == 5.157
    assert tbl.loc["ad_spend_k", "ci_low"] == 3.686
    assert tbl.loc["ad_spend_k", "ci_high"] == 6.628
    assert tbl.loc["discount_pct", "coef"] == 3.541
    assert tbl.loc["discount_pct", "ci_low"] == 2.580
    assert tbl.loc["discount_pct", "ci_high"] == 4.502

    m2 = forecast.fit_model(train, formula=forecast.NO_FESTIVAL)
    tbl2 = forecast.coef_table(m2)
    assert tbl2.loc["ad_spend_k", "coef"] == 13.084


# AI-assisted (Antigravity), reviewed and validated by me.
def test_baseline_mae_and_mape_helpers():
    df = forecast.load_weekly(str(ROOT / "data" / "weekly_orders.csv"))
    train, test = forecast.time_split(df)
    base = forecast.baseline_forecast(train, test)

    assert isinstance(base, pd.Series)
    assert list(base.index) == list(test.index)
    expected_mean = float(train["orders"].iloc[-8:].mean())
    assert (base == expected_mean).all()

    with pytest.raises(ValueError):
        forecast.baseline_forecast(train.iloc[:5], test)

    assert forecast.mae([10, 20], [12, 17]) == 2.5
    assert forecast.mape([100, 200], [110, 180]) == 10.0

    m1 = forecast.fit_model(train, formula=forecast.FORMULA)
    pred = m1.predict(test)
    assert forecast.mae(test["orders"], pred) == 11.2
    assert forecast.mape(test["orders"], pred) == 2.6
    assert forecast.mae(test["orders"], base) == 94.1
    assert forecast.mape(test["orders"], base) == 19.6

    with pytest.raises(ValueError):
        forecast.mape([0, 100], [10, 110])
    with pytest.raises(ValueError):
        forecast.mae([10, 20], [10])
    with pytest.raises(ValueError):
        forecast.mape([10, 20], [10])


# AI-assisted (Antigravity), reviewed and validated by me.
def test_what_if_and_main_execution(tmp_path, monkeypatch, capsys):
    df = forecast.load_weekly(str(ROOT / "data" / "weekly_orders.csv"))
    full_model = forecast.fit_model(df, formula=forecast.FORMULA)
    result = forecast.what_if(
        full_model, week_no=107, festival=1, ad_spend_k=25, discount_pct=15
    )

    assert isinstance(result, tuple) and len(result) == 3
    pred_val, low, high = result
    assert all(isinstance(v, int) for v in result)
    assert (pred_val, low, high) == (721, 680, 761)
    assert low < pred_val < high

    monkeypatch.chdir(tmp_path)
    exit_code = forecast.main([str(ROOT / "data" / "weekly_orders.csv")])
    assert exit_code == 0
    assert (tmp_path / "out" / "forecast.png").is_file()
    out = capsys.readouterr().out
    assert "0.965" in out
    assert "721" in out
