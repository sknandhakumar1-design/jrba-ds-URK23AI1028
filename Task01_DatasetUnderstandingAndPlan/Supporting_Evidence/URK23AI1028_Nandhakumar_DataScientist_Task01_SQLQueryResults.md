# Task 1 — SQL Query Definitions and Verified Results

**Student:** Nandhakumar (`URK23AI1028`)  
**SQL File:** `queries.sql` (executed via `run_queries(clean_df, sql_path="queries.sql")` in SQLite)

## 1. `revenue_by_category`

**Purpose:** Rank product categories by total order volume and revenue contribution.

```sql
-- name: revenue_by_category
SELECT
    category,
    COUNT(*) AS orders,
    SUM(revenue) AS revenue
FROM orders
GROUP BY category
ORDER BY revenue DESC;
```

| category | orders | revenue |
| :--- | ---: | ---: |
| Saree | 558 | 2225800 |
| Bedsheet | 234 | 325130 |
| Dhoti | 229 | 205900 |
| Towel | 175 | 169780 |

## 2. `top_customers`

**Purpose:** Identify the top five revenue-generating customers (tie-broken deterministically by `customer_id ASC`).

```sql
-- name: top_customers
SELECT
    customer_id,
    COUNT(*) AS orders,
    SUM(revenue) AS revenue
FROM orders
GROUP BY customer_id
ORDER BY revenue DESC, customer_id ASC
LIMIT 5;
```

| customer_id | orders | revenue |
| :--- | ---: | ---: |
| C1469 | 20 | 70970 |
| C1468 | 25 | 70500 |
| C1529 | 28 | 64550 |
| C1159 | 16 | 53980 |
| C1204 | 16 | 53060 |

## 3. `monthly_summary`

**Purpose:** Track monthly order count, revenue, and AOV (`YYYY-MM`) chronologically across 2025. Uses `* 1.0` to avoid SQLite integer division.

```sql
-- name: monthly_summary
SELECT
    strftime('%Y-%m', order_date) AS month,
    COUNT(*) AS orders,
    SUM(revenue) AS revenue,
    ROUND(SUM(revenue) * 1.0 / COUNT(*), 2) AS aov
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month ASC;
```

| month | orders | revenue | aov |
| :--- | ---: | ---: | ---: |
| 2025-01 | 128 | 320640 | 2505.00 |
| 2025-02 | 83 | 194660 | 2345.30 |
| 2025-03 | 74 | 215460 | 2911.62 |
| 2025-04 | 81 | 161940 | 1999.26 |
| 2025-05 | 68 | 167980 | 2470.29 |
| 2025-06 | 94 | 241570 | 2569.89 |
| 2025-07 | 88 | 218510 | 2483.07 |
| 2025-08 | 106 | 264910 | 2499.15 |
| 2025-09 | 99 | 203310 | 2053.64 |
| 2025-10 | 149 | 363860 | 2442.01 |
| 2025-11 | 137 | 360360 | 2630.36 |
| 2025-12 | 89 | 213410 | 2397.87 |

## 4. `late_by_courier_zone`

**Purpose:** Disaggregate courier late-delivery counts and percentages by delivery zone (`ROUND(... * 100.0 / COUNT(*), 1)`).

```sql
-- name: late_by_courier_zone
SELECT
    courier,
    zone,
    COUNT(*) AS orders,
    SUM(delivered_late) AS late_orders,
    ROUND(SUM(delivered_late) * 100.0 / COUNT(*), 1) AS late_pct
FROM orders
GROUP BY courier, zone
ORDER BY courier ASC, zone ASC;
```

| courier | zone | orders | late_orders | late_pct |
| :--- | :--- | ---: | ---: | ---: |
| SwiftShip | Other South | 155 | 16 | 10.3 |
| SwiftShip | Rest of India | 261 | 60 | 23.0 |
| SwiftShip | Tamil Nadu | 87 | 4 | 4.6 |
| Vel Couriers | Other South | 147 | 22 | 15.0 |
| Vel Couriers | Rest of India | 57 | 19 | 33.3 |
| Vel Couriers | Tamil Nadu | 489 | 34 | 7.0 |
