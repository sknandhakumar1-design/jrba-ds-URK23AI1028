# Task 1 — Validation Results Evidence

**Student:** Nandhakumar (`URK23AI1028`)  
**Command Verified:** `python analysis.py` and `python analysis.py data/orders.csv`

## 1. CLI Output Verification

```text
Raw rows: 1212
Clean rows: 1196
Revenue: Rs 2926610
Average order value: Rs 2447.00
Repeat customers: 65.3%
Late deliveries: 13.0%
```

## 2. KPI & Cleaning Verification

| Check | Expected | Observed | Status |
| :--- | :--- | :--- | :--- |
| Raw Rows | 1,212 | 1,212 | Pass |
| R6 Duplicate `order_id` Removed | 12 | 12 | Pass |
| R7 Invalid `quantity` Removed | 4 | 4 | Pass |
| Total Removed | 16 | 16 | Pass |
| Clean Rows (`orders`) | 1,196 | 1,196 | Pass |
| Unique Customers (`customers`) | 329 | 329 | Pass |
| Revenue (`revenue`) | 2,926,610 | 2,926,610 | Pass |
| Average Order Value (`aov`) | 2447.00 | 2447.00 | Pass |
| Repeat Customer % (`repeat_customer_pct`) | 65.3 | 65.3 | Pass |
| Late Delivery % (`late_pct`) | 13.0 | 13.0 | Pass |
| Return % (`return_pct`) | 5.9 | 5.9 | Pass |
| First Clean Record | `NH25001, 2025-01-01, C1051, Telangana, Other South, Towel, 2, 250, COD, Vel Couriers, 0, 0, revenue 500` | Exact match | Pass |
| Date Disambiguation (`07-04-2025`) | `2025-04-07` | `2025-04-07` | Pass |
| Input `raw` Immutability | Unchanged after `clean_orders(raw)` | Unchanged | Pass |
| `stats_utils.py` & `data/*.csv` | Preserved unmodified | Preserved | Pass |
