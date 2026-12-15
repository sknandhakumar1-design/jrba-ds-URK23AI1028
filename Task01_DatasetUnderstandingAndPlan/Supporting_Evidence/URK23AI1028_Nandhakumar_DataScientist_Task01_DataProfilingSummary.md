# Task 1 — Data Profiling Summary

**Student:** Nandhakumar (`URK23AI1028`)  
**Institution:** KARUNYA INSTITUTE OF TECHNOLOGY AND SCIENCES — Artificial Intelligence and Data Science Engineering  
**Scenario:** Nesavu Handlooms (`data/orders.csv`)

## 1. Raw Dataset Inventory

| Dataset File | Purpose in Repository | Raw Rows | Columns | Task 1 Action |
| :--- | :--- | ---: | ---: | :--- |
| `data/orders.csv` | Transactional order records (2025) | 1,212 | 12 | Profiled, cleaned, analyzed |
| `data/experiment.csv` | A/B experiment dataset (later task) | 24,000 | 5 | Preserved unmodified |
| `data/weekly_orders.csv` | Weekly order/marketing dataset (later task) | 104 | 5 | Preserved unmodified |

## 2. Raw Schema & Quality Observations (`data/orders.csv`)

Loaded via `pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)` (1,212 rows × 12 columns):

| Column | Raw Unique Values | Leading/Trailing Whitespace Count | Empty Strings | Observed Anomalies / Formatting Issues |
| :--- | ---: | ---: | ---: | :--- |
| `order_id` | 1,200 | 0 | 0 | 12 duplicated `order_id` values (24 rows total) |
| `order_date` | 374 | 0 | 0 | Mixed formats: 1,182 `YYYY-MM-DD`, 30 `DD-MM-YYYY` |
| `customer_id` | 329 | 0 | 0 | Clean (`C1000`–`C15xx` IDs) |
| `state` | 10 | 0 | 0 | Clean (10 Indian states) |
| `zone` | 3 | 0 | 0 | Clean (`Tamil Nadu`, `Other South`, `Rest of India`) |
| `category` | 16 | 15 | 0 | Mixed casing & spaces (`SAREE`, `saree`, ` Saree `, `bedsheet`, etc.) |
| `quantity` | 9 | 0 | 2 | 2 empty (`NH25031`, `NH25509`), 1 negative (`-2` on `NH25449`), 1 zero (`0` on `NH26157`) |
| `unit_price` | 407 | 0 | 0 | 45 values prefixed with `Rs `, 16 values containing commas (e.g., `Rs 3,490`) |
| `payment` | 9 | 20 | 0 | Mixed casing & spaces (`UPI`, `upi`, ` UPI `, `Card`, `card`, `cod`, etc.) |
| `courier` | 4 | 15 | 0 | Trailing spaces (`Vel Couriers ` ×10, `SwiftShip ` ×5) |
| `delivered_late` | 5 | 0 | 0 | Mixed casing (`Yes`, `No`, `no`, `NO`, `yes`) |
| `returned` | 2 | 0 | 0 | Binary text (`Yes`, `No`) |

## 3. Cleaned Dataset Summary (`out/orders_clean.csv`)

- **Rows:** 1,196 (16 rows removed: 12 duplicate IDs, 4 invalid quantities)
- **Columns:** 13 (original 12 columns in original order + `revenue`)
- **Date Range:** `2025-01-01` to `2025-12-31`
- **Unique Customers:** 329
- **States (10):** Andhra Pradesh, Delhi, Gujarat, Karnataka, Kerala, Maharashtra, Tamil Nadu, Telangana, Uttar Pradesh, West Bengal
- **Zones (3):** Tamil Nadu (576 orders), Rest of India (318 orders), Other South (302 orders)
- **Categories (4):** Saree (558), Bedsheet (234), Dhoti (229), Towel (175)
- **Payment Methods (3):** UPI (624), COD (407), CARD (165)
- **Quantity Range:** 1 to 6
- **Unit Price Range:** Rs 150 to Rs 4,480
- **Order Revenue Range:** Rs 300 to Rs 13,290
- **Total Revenue:** Rs 2,926,610
- **Late Deliveries:** 155 orders (13.0%)
- **Returns:** 71 orders (5.9%)
