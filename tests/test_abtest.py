"""Focused Task 2 tests for abtest.py covering all public functions and edge cases."""

from pathlib import Path

import pandas as pd
import pytest

import abtest


ROOT = Path(__file__).resolve().parent.parent


# AI-assisted (Antigravity), checked by me.
def test_load_experiment_default_and_custom_path(tmp_path):
    df = abtest.load_experiment(str(ROOT / "data" / "experiment.csv"))
    assert df.shape == (24000, 5)
    assert list(df.columns) == ["user_id", "group", "device", "converted", "revenue"]

    custom_csv = tmp_path / "custom_exp.csv"
    df.head(40).to_csv(custom_csv, index=False)
    loaded = abtest.load_experiment(str(custom_csv))
    assert loaded.shape == (40, 5)


def test_sample_size_per_group_assessment_checks_and_validation():
    assert abtest.sample_size_per_group(0.04, 0.004) == 39475
    assert abtest.sample_size_per_group(0.10, 0.02) == 3841
    assert abtest.sample_size_per_group(0.04, 0.008) == 10317

    with pytest.raises(ValueError):
        abtest.sample_size_per_group(0.0, 0.01)
    with pytest.raises(ValueError):
        abtest.sample_size_per_group(0.04, -0.01)
    with pytest.raises(ValueError):
        abtest.sample_size_per_group(0.95, 0.10)
    with pytest.raises(ValueError):
        abtest.sample_size_per_group(0.04, 0.01, alpha=1.2)
    with pytest.raises(ValueError):
        abtest.sample_size_per_group(0.04, 0.01, power=0.0)


def test_srm_check_normal_abnormal_and_invalid():
    assert abtest.srm_check(5000, 5300) == 0.0031
    assert abtest.srm_check(12018, 11982) == 0.8162
    assert abtest.srm_check(5000, 5000) == 1.0

    with pytest.raises(ValueError):
        abtest.srm_check(0, 100)
    with pytest.raises(ValueError):
        abtest.srm_check(100, -5)


# AI-assisted (Antigravity), checked by me.
def test_proportion_test_symmetry_unequal_sizes_and_zero_edges():
    pos = abtest.proportion_test(200, 5000, 250, 5000)
    assert pos == {
        "rate_a": 0.04,
        "rate_b": 0.05,
        "diff": 0.01,
        "z": 2.412,
        "p_value": 0.0159,
        "ci_low": 0.0019,
        "ci_high": 0.0181,
    }

    neg = abtest.proportion_test(250, 5000, 200, 5000)
    assert neg["diff"] == -0.01
    assert neg["z"] == -2.412
    assert neg["p_value"] == pos["p_value"]
    assert neg["ci_low"] == -0.0181
    assert neg["ci_high"] == -0.0019

    unequal = abtest.proportion_test(40, 1000, 90, 1500)
    assert unequal["rate_a"] == 0.04
    assert unequal["rate_b"] == 0.06
    assert unequal["diff"] == 0.02
    assert unequal["p_value"] < 0.05

    both_zero = abtest.proportion_test(0, 100, 0, 150)
    assert both_zero["z"] == 0.0
    assert both_zero["p_value"] == 1.0
    assert both_zero["ci_low"] == 0.0
    assert both_zero["ci_high"] == 0.0

    one_zero = abtest.proportion_test(0, 100, 5, 100)
    assert one_zero["rate_a"] == 0.0
    assert one_zero["rate_b"] == 0.05
    assert one_zero["p_value"] < 0.05

    with pytest.raises(ValueError):
        abtest.proportion_test(10, 0, 5, 100)
    with pytest.raises(ValueError):
        abtest.proportion_test(105, 100, 5, 100)


# AI-assisted (Antigravity), checked by me.
def test_dataset_tests_segments_revenue_and_main(capsys):
    df = abtest.load_experiment(str(ROOT / "data" / "experiment.csv"))

    overall = abtest.test_groups(df)
    assert overall == {
        "rate_a": 0.0388,
        "rate_b": 0.0463,
        "diff": 0.0075,
        "z": 2.896,
        "p_value": 0.0038,
        "ci_low": 0.0024,
        "ci_high": 0.0127,
    }

    rev = abtest.revenue_test(df)
    assert rev["mean_a"] == 78.45
    assert rev["mean_b"] == 81.56
    assert rev["p_value"] == 0.5886

    # Verify zeros are included in revenue_test
    synth = pd.DataFrame(
        {
            "group": ["A", "A", "A", "B", "B", "B"],
            "converted": [1, 0, 0, 1, 0, 0],
            "revenue": [300, 0, 0, 600, 0, 0],
        }
    )
    synth_rev = abtest.revenue_test(synth)
    assert synth_rev["mean_a"] == 100.0
    assert synth_rev["mean_b"] == 200.0

    table = abtest.segment_report(df, by="device")
    assert list(table.index) == ["Android", "Desktop", "iOS"]
    assert list(table.columns) == [
        "users_a",
        "users_b",
        "rate_a_pct",
        "rate_b_pct",
        "diff_pts",
        "p_value",
        "p_bonferroni",
    ]
    assert table.loc["Android"].to_dict() == {
        "users_a": 7137,
        "users_b": 7089,
        "rate_a_pct": 3.43,
        "rate_b_pct": 4.7,
        "diff_pts": 1.26,
        "p_value": 0.0001,
        "p_bonferroni": 0.0003,
    }
    assert table.loc["Desktop"].to_dict() == {
        "users_a": 2981,
        "users_b": 3022,
        "rate_a_pct": 4.46,
        "rate_b_pct": 5.29,
        "diff_pts": 0.83,
        "p_value": 0.1343,
        "p_bonferroni": 0.4029,
    }
    assert table.loc["iOS"].to_dict() == {
        "users_a": 1900,
        "users_b": 1871,
        "rate_a_pct": 4.63,
        "rate_b_pct": 3.31,
        "diff_pts": -1.32,
        "p_value": 0.0384,
        "p_bonferroni": 0.1152,
    }

    # Verify Bonferroni capping at 1.0
    cap_df = pd.DataFrame(
        {
            "group": ["A", "A", "B", "B", "A", "A", "B", "B"],
            "device": ["X", "X", "X", "X", "Y", "Y", "Y", "Y"],
            "converted": [1, 0, 1, 0, 1, 0, 1, 0],
            "revenue": [100, 0, 100, 0, 100, 0, 100, 0],
        }
    )
    cap_table = abtest.segment_report(cap_df, by="device")
    assert (cap_table["p_bonferroni"] <= 1.0).all()

    with pytest.raises(ValueError):
        abtest.segment_report(df, by="missing_col")
    with pytest.raises(ValueError):
        abtest.test_groups(df.loc[df["group"] == "A"])

    exit_code = abtest.main([str(ROOT / "data" / "experiment.csv")])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert "SRM p-value = 0.8162" in out
    assert "Required sample size: 10317" in out
    assert "Lift = +0.75 percentage points" in out
    assert "Welch p-value = 0.5886" in out
