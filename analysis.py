"""Nesavu Handlooms Order Cleaning, KPI, SQL, and Visualization Pipeline (Task 1)."""

import argparse
from pathlib import Path
import sqlite3
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd


ZONE_COLUMNS = ["Tamil Nadu", "Other South", "Rest of India"]
FLAG_MAP = {"yes": 1, "no": 0}


def load_raw(path):
    """Load the raw orders CSV with all columns preserved as text."""
    return pd.read_csv(path, dtype=str, keep_default_na=False)


# AI-assisted (Antigravity), reviewed and verified by me.
def _parse_order_dates(series):
    """Parse YYYY-MM-DD and DD-MM-YYYY date strings into pandas datetime64[ns]."""
    iso_mask = series.str.fullmatch(r"\d{4}-\d{2}-\d{2}")
    dmy_mask = series.str.fullmatch(r"\d{2}-\d{2}-\d{4}")
    parsed = pd.Series(pd.NaT, index=series.index, dtype="datetime64[ns]")

    if iso_mask.any():
        parsed.loc[iso_mask] = pd.to_datetime(
            series.loc[iso_mask], format="%Y-%m-%d", errors="raise"
        )
    if dmy_mask.any():
        parsed.loc[dmy_mask] = pd.to_datetime(
            series.loc[dmy_mask], format="%d-%m-%Y", errors="raise"
        )

    other_mask = ~(iso_mask | dmy_mask)
    if other_mask.any():
        parsed.loc[other_mask] = pd.to_datetime(
            series.loc[other_mask], dayfirst=True, errors="raise"
        )
    return parsed


# AI-assisted (Antigravity), reviewed and verified by me.
def clean_orders_with_audit(raw):
    """Apply cleaning rules R1-R8 in order and return (cleaned_df, removal_counts)."""
    original_columns = list(raw.columns)
    df = raw.copy()
    removal_counts = {
        "raw_rows": int(len(df)),
        "R6_duplicate_order_id": 0,
        "R7_invalid_quantity": 0,
        "total_removed": 0,
        "clean_rows": 0,
    }

    # R1: Strip leading and trailing whitespace from every value.
    for col in df.columns:
        df[col] = df[col].astype(str).str.strip()

    # R2: Standardize category to Title Case and payment to UPPER CASE.
    df["category"] = df["category"].str.title()
    df["payment"] = df["payment"].str.upper()

    # R3: Parse unit_price into integer after removing 'Rs' prefix and commas.
    cleaned_price = (
        df["unit_price"]
        .str.replace(r"(?i)^rs\.?\s*", "", regex=True)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    numeric_price = pd.to_numeric(cleaned_price, errors="coerce")
    if numeric_price.isna().any() or (numeric_price % 1 != 0).any():
        bad_prices = df.loc[
            numeric_price.isna() | (numeric_price % 1 != 0), "unit_price"
        ].unique().tolist()
        raise ValueError(f"Invalid unit_price values encountered: {bad_prices}")
    df["unit_price"] = numeric_price.astype("int64")

    # R4: Parse order_date into pandas datetime (handling YYYY-MM-DD and DD-MM-YYYY).
    df["order_date"] = _parse_order_dates(df["order_date"])

    # R5: Convert delivered_late and returned into 1/0 integer flags.
    for flag_col in ("delivered_late", "returned"):
        mapped = df[flag_col].str.strip().str.lower().map(FLAG_MAP)
        if mapped.isna().any():
            bad_flags = df.loc[mapped.isna(), flag_col].unique().tolist()
            raise ValueError(f"Unexpected values in {flag_col}: {bad_flags}")
        df[flag_col] = mapped.astype("int64")

    # R6: Remove duplicate order_id records, retaining the first occurrence.
    before_r6 = len(df)
    df = df.drop_duplicates(subset=["order_id"], keep="first")
    removal_counts["R6_duplicate_order_id"] = int(before_r6 - len(df))

    # R7: Convert quantity to integer and drop empty, zero, or negative quantities.
    before_r7 = len(df)
    qty_numeric = pd.to_numeric(df["quantity"], errors="coerce")
    valid_qty_mask = qty_numeric.notna() & (qty_numeric % 1 == 0) & (qty_numeric > 0)
    df = df.loc[valid_qty_mask].copy()
    df["quantity"] = qty_numeric.loc[valid_qty_mask].astype("int64")
    removal_counts["R7_invalid_quantity"] = int(before_r7 - len(df))

    # R8: Compute integer revenue = quantity * unit_price.
    df["revenue"] = (df["quantity"] * df["unit_price"]).astype("int64")

    df = df[original_columns + ["revenue"]].reset_index(drop=True)
    removal_counts["total_removed"] = (
        removal_counts["R6_duplicate_order_id"]
        + removal_counts["R7_invalid_quantity"]
    )
    removal_counts["clean_rows"] = int(len(df))
    return df, removal_counts


def clean_orders(raw):
    """Return a newly cleaned DataFrame after applying rules R1-R8 in exact order."""
    cleaned_df, _ = clean_orders_with_audit(raw)
    return cleaned_df


# AI-assisted (Antigravity), reviewed and verified by me.
def kpis(df):
    """Compute core business KPIs from the cleaned orders DataFrame."""
    orders = int(len(df))
    if orders == 0:
        return {
            "orders": 0,
            "customers": 0,
            "revenue": 0,
            "aov": 0.0,
            "repeat_customer_pct": 0.0,
            "late_pct": 0.0,
            "return_pct": 0.0,
        }

    customers = int(df["customer_id"].nunique())
    revenue = int(df["revenue"].sum())
    aov = round(revenue / orders, 2)

    customer_order_counts = df.groupby("customer_id").size()
    repeat_customers = int((customer_order_counts >= 2).sum())
    repeat_customer_pct = (
        round(repeat_customers / customers * 100, 1) if customers > 0 else 0.0
    )

    late_pct = round(float(df["delivered_late"].mean() * 100), 1)
    return_pct = round(float(df["returned"].mean() * 100), 1)

    return {
        "orders": orders,
        "customers": customers,
        "revenue": revenue,
        "aov": aov,
        "repeat_customer_pct": repeat_customer_pct,
        "late_pct": late_pct,
        "return_pct": return_pct,
    }


# AI-assisted (Antigravity), reviewed and verified by me.
def late_rate_table(df):
    """Return courier late-delivery percentage table by zone plus overall 'All' column."""
    all_columns = ZONE_COLUMNS + ["All"]
    if len(df) == 0:
        return pd.DataFrame(columns=all_columns)

    zone_rates = (
        df.pivot_table(
            index="courier",
            columns="zone",
            values="delivered_late",
            aggfunc="mean",
        )
        * 100.0
    ).reindex(columns=ZONE_COLUMNS)

    overall_rates = df.groupby("courier")["delivered_late"].mean() * 100.0
    table = zone_rates.copy()
    table["All"] = overall_rates
    table = table[all_columns].round(1).sort_index()
    table.columns.name = None
    return table


# AI-assisted (Antigravity), reviewed and verified by me.
def run_queries(df, sql_path="queries.sql"):
    """Run named SQL queries from sql_path against cleaned orders in SQLite."""
    sql_text = Path(sql_path).read_text(encoding="utf-8")
    queries = {}
    current_name = None
    current_lines = []

    for line in sql_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("-- name:"):
            if current_name is not None:
                queries[current_name] = "\n".join(current_lines).strip()
            current_name = stripped.split("-- name:", 1)[1].strip()
            current_lines = []
        elif current_name is not None:
            current_lines.append(line)

    if current_name is not None:
        queries[current_name] = "\n".join(current_lines).strip()

    with sqlite3.connect(":memory:") as conn:
        df.to_sql("orders", conn, index=False, if_exists="replace")
        return {
            name: pd.read_sql_query(sql, conn)
            for name, sql in queries.items()
            if sql
        }


# AI-assisted (Antigravity), reviewed and verified by me.
def plot_monthly_revenue(monthly_df, output_path):
    """Save a clean business-report bar chart of monthly revenue."""
    fig, ax = plt.subplots(figsize=(10, 5.2))
    months = monthly_df["month"].tolist()
    revenues = monthly_df["revenue"].tolist()

    bars = ax.bar(months, revenues, color="#1f5a8a", width=0.62, edgecolor="#143c5c")
    ax.set_title(
        "Nesavu Handlooms — Monthly Revenue (2025)",
        fontsize=13,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Month", fontsize=10, labelpad=8)
    ax.set_ylabel("Revenue (Rs)", fontsize=10, labelpad=8)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"Rs {int(x):,}"))
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.xticks(rotation=30, ha="right", fontsize=9)
    plt.yticks(fontsize=9)

    max_rev = max(revenues) if revenues else 0
    ax.set_ylim(0, max_rev * 1.15 if max_rev > 0 else 1)
    for bar, rev in zip(bars, revenues):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + (max_rev * 0.015),
            f"Rs {rev:,}",
            ha="center",
            va="bottom",
            fontsize=7.5,
            color="#222222",
        )

    fig.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


# AI-assisted (Antigravity), reviewed and verified by me.
def plot_late_by_courier(rate_table, output_path):
    """Save a grouped bar chart comparing courier late-delivery rates by zone and All."""
    categories = list(rate_table.columns)
    couriers = list(rate_table.index)
    x_positions = list(range(len(categories)))
    bar_width = 0.35 if len(couriers) > 1 else 0.5
    palette = ["#2b6cb0", "#d97706", "#2f855a", "#718096"]

    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    offset_start = -bar_width * (len(couriers) - 1) / 2

    max_rate = 0.0
    for idx, courier in enumerate(couriers):
        values = [float(rate_table.loc[courier, col]) for col in categories]
        valid_vals = [v for v in values if pd.notna(v)]
        if valid_vals:
            max_rate = max(max_rate, max(valid_vals))
        plot_values = [v if pd.notna(v) else 0.0 for v in values]
        positions = [x + offset_start + idx * bar_width for x in x_positions]
        bars = ax.bar(
            positions,
            plot_values,
            width=bar_width,
            label=courier,
            color=palette[idx % len(palette)],
        )
        for bar, val in zip(bars, values):
            if pd.notna(val):
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.6,
                    f"{val:.1f}%",
                    ha="center",
                    va="bottom",
                    fontsize=9,
                    fontweight="bold",
                    color="#222222",
                )

    ax.axvline(len(categories) - 1.5, color="#888888", linestyle=":", linewidth=1.1)
    ax.set_title(
        "Late-Delivery Rate by Courier and Delivery Zone (Simpson's Paradox)",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Delivery Zone / Overall", fontsize=10, labelpad=8)
    ax.set_ylabel("Late-Delivery Rate (%)", fontsize=10, labelpad=8)
    ax.set_xticks(x_positions)
    ax.set_xticklabels(categories, fontsize=9.5)
    ax.set_ylim(0, max_rate * 1.2 + 2 if max_rate > 0 else 10)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(title="Courier", frameon=False, fontsize=9.5)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


# AI-assisted (Antigravity), reviewed and verified by me.
def main(argv=None):
    """Run the Task 1 cleaning, KPI, SQL, and chart pipeline from the CLI."""
    parser = argparse.ArgumentParser(
        description="Clean Nesavu Handlooms order data and generate KPIs and charts."
    )
    parser.add_argument(
        "input_csv",
        nargs="?",
        default="data/orders.csv",
        help="Path to raw orders CSV (default: data/orders.csv)",
    )
    args = parser.parse_args(argv)

    raw_df = load_raw(args.input_csv)
    clean_df = clean_orders(raw_df)
    summary = kpis(clean_df)
    rates = late_rate_table(clean_df)

    sql_path = Path(__file__).resolve().parent / "queries.sql"
    query_results = run_queries(clean_df, sql_path=str(sql_path))

    out_dir = Path("out")
    out_dir.mkdir(parents=True, exist_ok=True)

    export_df = clean_df.copy()
    export_df["order_date"] = export_df["order_date"].dt.strftime("%Y-%m-%d")
    export_df.to_csv(out_dir / "orders_clean.csv", index=False)

    plot_monthly_revenue(query_results["monthly_summary"], out_dir / "monthly_revenue.png")
    plot_late_by_courier(rates, out_dir / "late_by_courier.png")

    print(f"Raw rows: {len(raw_df)}")
    print(f"Clean rows: {summary['orders']}")
    print(f"Revenue: Rs {summary['revenue']}")
    print(f"Average order value: Rs {summary['aov']:.2f}")
    print(f"Repeat customers: {summary['repeat_customer_pct']:.1f}%")
    print(f"Late deliveries: {summary['late_pct']:.1f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
