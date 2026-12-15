"""Task 4 cross-module and TDD regression tests for Nesavu Handlooms."""

import pandas as pd
import pytest

import abtest
import analysis
import forecast
import stats_utils


@pytest.fixture(scope="module")
def orders():
    return analysis.clean_orders(analysis.load_raw("data/orders.csv"))


def test_clean_orders_row_count(orders):
    assert len(orders) == 1196


def test_pct_change_uses_old_value():
    assert stats_utils.pct_change(200, 250) == 25.0


def test_sample_size_per_group():
    assert abtest.sample_size_per_group(0.04, 0.008) == 10317


def test_forecast_split():
    train, test = forecast.time_split(forecast.load_weekly())
    assert (len(train), len(test)) == (88, 16)


def test_pct_change_negative_and_zero_old():
    assert stats_utils.pct_change(250, 200) == -20.0
    with pytest.raises(ValueError):
        stats_utils.pct_change(0, 100)


def test_sample_std_divides_by_n_minus_1():
    assert stats_utils.sample_std([2, 4, 4, 4, 5, 5, 7, 9]) == 2.138


def test_sample_std_insufficient_values():
    with pytest.raises(ValueError):
        stats_utils.sample_std([])
    with pytest.raises(ValueError):
        stats_utils.sample_std([42])


def test_proportion_ci_exact_and_invalid():
    assert stats_utils.proportion_ci(48, 1200) == (0.0289, 0.0511)
    with pytest.raises(ValueError):
        stats_utils.proportion_ci(5, 0)
    with pytest.raises(ValueError):
        stats_utils.proportion_ci(-1, 100)
    with pytest.raises(ValueError):
        stats_utils.proportion_ci(101, 100)


def test_two_sided_p_positive_negative_and_zero():
    assert stats_utils.two_sided_p(1.96) == 0.05
    assert stats_utils.two_sided_p(-2.896) == 0.0038
    assert stats_utils.two_sided_p(0) == 1.0


def test_bonferroni_adjusts_caps_and_validates():
    assert stats_utils.bonferroni([0.0001, 0.1343, 0.0384]) == [
        0.0003,
        0.4029,
        0.1152,
    ]
    assert stats_utils.bonferroni([0.02, 0.5]) == [0.04, 1.0]
    assert stats_utils.bonferroni([]) == []
    with pytest.raises(ValueError):
        stats_utils.bonferroni([-0.01, 0.2])
    with pytest.raises(ValueError):
        stats_utils.bonferroni([0.2, 1.1])


def test_mape_skips_zero_and_validates_inputs():
    assert stats_utils.mape([100, 0, 200], [90, 5, 230]) == 12.5
    with pytest.raises(ValueError):
        stats_utils.mape([0, 0], [5, 10])
    with pytest.raises(ValueError):
        stats_utils.mape([100, 200], [110])


# AI-assisted (Antigravity), reviewed and validated by me.
def test_analysis_cleaning_kpis_and_invalid_flag(orders, tmp_path):
    raw = analysis.load_raw("data/orders.csv")
    assert len(raw) == 1212
    assert orders.loc[0, "order_id"] == "NH25001"
    assert int(orders["revenue"].sum()) == 2926610
    assert analysis.kpis(orders)["repeat_customer_pct"] == 65.3

    bad_csv = tmp_path / "bad_orders.csv"
    raw.head(2).assign(delivered_late=["Maybe", "No"]).to_csv(bad_csv, index=False)
    bad_raw = analysis.load_raw(str(bad_csv))
    with pytest.raises(ValueError):
        analysis.clean_orders(bad_raw)


def test_abtest_srm_proportion_and_invalid_inputs():
    assert abtest.srm_check(5000, 5300) == 0.0031
    res = abtest.proportion_test(200, 5000, 250, 5000)
    assert res["z"] == 2.412
    assert res["p_value"] == 0.0159
    with pytest.raises(ValueError):
        abtest.proportion_test(10, 0, 5, 100)


# AI-assisted (Antigravity), reviewed and validated by me.
def test_forecast_baseline_what_if_and_cli(capsys, tmp_path, monkeypatch):
    from pathlib import Path

    weekly_path = Path(__file__).resolve().parent.parent / "data" / "weekly_orders.csv"
    df = forecast.load_weekly(str(weekly_path))
    train, test = forecast.time_split(df)
    base = forecast.baseline_forecast(train, test)
    assert list(base.index) == list(test.index)
    assert forecast.mae(test["orders"], base) == 94.1

    full_model = forecast.fit_model(df, formula=forecast.FORMULA)
    assert forecast.what_if(full_model, 107, 1, 25, 15) == (721, 680, 761)

    with pytest.raises(ValueError):
        forecast.time_split(df, test_weeks=0)

    monkeypatch.chdir(tmp_path)
    assert forecast.main([str(weekly_path)]) == 0
    assert (tmp_path / "out" / "forecast.png").is_file()
    captured = capsys.readouterr().out
    assert "Pongal 2026 Planning Forecast" in captured
    assert "0.965" in captured


def test_stats_utils_additional_positive_z_and_mape_all_positive():
    assert stats_utils.two_sided_p(2.896) == 0.0038
    assert stats_utils.mape([100, 200], [110, 180]) == 10.0
