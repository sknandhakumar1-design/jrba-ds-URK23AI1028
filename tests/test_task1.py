"""Focused Task 1 verification tests for analysis.py and queries.sql."""

from pathlib import Path
import subprocess
import sys

import pandas as pd

import analysis


ROOT = Path(__file__).resolve().parent.parent


# AI-assisted (Antigravity), reviewed and verified by me.
def test_clean_orders_preserves_input_and_schema():
    raw = analysis.load_raw(ROOT / "data" / "orders.csv")
    raw_copy = raw.copy(deep=True)
    clean, audit = analysis.clean_orders_with_audit(raw)

    assert raw.equals(raw_copy)
    assert len(raw) == 1212
    assert audit["R6_duplicate_order_id"] == 12
    assert audit["R7_invalid_quantity"] == 4
    assert audit["total_removed"] == 16
    assert len(clean) == 1196
    assert list(clean.columns) == list(raw.columns) + ["revenue"]
    assert list(clean.index) == list(range(1196))
    assert pd.api.types.is_datetime64_any_dtype(clean["order_date"])
    for col in ("quantity", "unit_price", "delivered_late", "returned", "revenue"):
        assert pd.api.types.is_integer_dtype(clean[col])


# AI-assisted (Antigravity), reviewed and verified by me.
def test_date_disambiguation_dayfirst_and_iso():
    raw = analysis.load_raw(ROOT / "data" / "orders.csv").iloc[:2].copy()
    raw.loc[0, "order_date"] = "07-04-2025"
    raw.loc[1, "order_date"] = "2025-04-07"
    clean = analysis.clean_orders(raw)

    assert clean.loc[0, "order_date"] == pd.Timestamp("2025-04-07")
    assert clean.loc[1, "order_date"] == pd.Timestamp("2025-04-07")


# AI-assisted (Antigravity), reviewed and verified by me.
def test_kpis_and_late_rate_table():
    raw = analysis.load_raw(ROOT / "data" / "orders.csv")
    clean = analysis.clean_orders(raw)

    assert analysis.kpis(clean) == {
        "orders": 1196,
        "customers": 329,
        "revenue": 2926610,
        "aov": 2447.0,
        "repeat_customer_pct": 65.3,
        "late_pct": 13.0,
        "return_pct": 5.9,
    }

    rates = analysis.late_rate_table(clean)
    assert list(rates.index) == ["SwiftShip", "Vel Couriers"]
    assert list(rates.columns) == ["Tamil Nadu", "Other South", "Rest of India", "All"]
    assert rates.loc["SwiftShip"].to_dict() == {
        "Tamil Nadu": 4.6,
        "Other South": 10.3,
        "Rest of India": 23.0,
        "All": 15.9,
    }
    assert rates.loc["Vel Couriers"].to_dict() == {
        "Tamil Nadu": 7.0,
        "Other South": 15.0,
        "Rest of India": 33.3,
        "All": 10.8,
    }


# AI-assisted (Antigravity), reviewed and verified by me.
def test_sql_queries_and_cli_execution(tmp_path):
    raw = analysis.load_raw(ROOT / "data" / "orders.csv")
    clean = analysis.clean_orders(raw)
    res = analysis.run_queries(clean, sql_path=str(ROOT / "queries.sql"))

    assert list(res.keys()) == [
        "revenue_by_category",
        "top_customers",
        "monthly_summary",
        "late_by_courier_zone",
    ]
    assert res["revenue_by_category"].iloc[0].to_dict() == {
        "category": "Saree",
        "orders": 558,
        "revenue": 2225800,
    }
    assert list(res["top_customers"]["customer_id"]) == [
        "C1469",
        "C1468",
        "C1529",
        "C1159",
        "C1204",
    ]
    assert len(res["monthly_summary"]) == 12
    assert len(res["late_by_courier_zone"]) == 6

    proc = subprocess.run(
        [sys.executable, str(ROOT / "analysis.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    assert proc.stdout.strip().splitlines() == [
        "Raw rows: 1212",
        "Clean rows: 1196",
        "Revenue: Rs 2926610",
        "Average order value: Rs 2447.00",
        "Repeat customers: 65.3%",
        "Late deliveries: 13.0%",
    ]
