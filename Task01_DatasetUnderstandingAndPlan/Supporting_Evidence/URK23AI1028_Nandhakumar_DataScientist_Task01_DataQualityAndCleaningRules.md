# Task 1 — Data Quality and Cleaning Rules (`R1`–`R8`)

**Student:** Nandhakumar (`URK23AI1028`)  
**Implementation:** `analysis.py` (`load_raw`, `clean_orders`, `clean_orders_with_audit`)

## 1. Cleaning Rules Applied in Exact Assessment Order

| Rule | Target Columns | Transformation Applied | Rationale & Edge-Case Handling |
| :--- | :--- | :--- | :--- |
| **R1** | All 12 columns | Strip leading and trailing whitespace from every string value | Resolves trailing/leading spaces in `category` (15 rows), `payment` (20 rows), and `courier` (15 rows) before standardization |
| **R2** | `category`, `payment` | `category` → Title Case; `payment` → UPPER CASE | Normalizes 16 raw `category` variants to 4 canonical categories and 9 raw `payment` variants to 3 (`UPI`, `COD`, `CARD`) |
| **R3** | `unit_price` | Remove `Rs` prefix and commas; convert to integer (`int64`) | Cleans 45 `Rs`-prefixed entries and 16 comma-formatted prices; raises `ValueError` on unparseable values rather than inventing numbers |
| **R4** | `order_date` | Parse both `YYYY-MM-DD` (1,182 rows) and `DD-MM-YYYY` (30 rows) into `datetime64[ns]` | Explicit format routing ensures `07-04-2025` is parsed as `2025-04-07` (7 April 2025) rather than July 4 |
| **R5** | `delivered_late`, `returned` | Map case-insensitive `Yes` → `1`, `No` → `0` (`int64`) | Standardizes `Yes`/`yes`/`No`/`no`/`NO`; raises `ValueError` if unexpected values appear |
| **R6** | `order_id` | Drop duplicate `order_id` rows, keeping first occurrence | Removes 12 exact duplicate records (`NH25133`, `NH25151`, `NH25193`, `NH25346`, `NH25503`, `NH25516`, `NH25595`, `NH25685`, `NH25806`, `NH25919`, `NH26087`, `NH26172`) |
| **R7** | `quantity` | Parse integer and drop empty, zero, or negative quantities | Removes 4 invalid rows: `NH25031` (empty), `NH25449` (`-2`), `NH25509` (empty), `NH26157` (`0`) |
| **R8** | `revenue` | Add integer `revenue = quantity * unit_price` (`int64`) | Appended after original 12 columns; index reset to `0..1195` |

## 2. Row-Removal Accounting (Non-Overlapping)

| Stage / Rule | Description | Rows Before | Rows Removed | Rows After |
| :--- | :--- | ---: | ---: | ---: |
| Raw Input | `load_raw("data/orders.csv")` | 1,212 | — | 1,212 |
| R1–R5 | In-place value normalization & type conversion (on copy) | 1,212 | 0 | 1,212 |
| **R6** | Remove duplicate `order_id` (keep first) | 1,212 | **12** | 1,200 |
| **R7** | Remove empty (`""`), zero (`0`), or negative (`-2`) `quantity` | 1,200 | **4** | 1,196 |
| R8 | Compute `revenue` & reset index | 1,196 | 0 | 1,196 |
| **Total** | **Cleaned dataset (`out/orders_clean.csv`)** | **1,212** | **16** | **1,196** |

## 3. Before-and-After Validation Highlights

- **Input immutability:** Verified via `raw.equals(raw_snapshot)` after running `clean_orders(raw)`.
- **First cleaned record (`NH25001`):**
  `NH25001, 2025-01-01, C1051, Telangana, Other South, Towel, 2, 250, COD, Vel Couriers, 0, 0, revenue=500`.
- **Original datasets preserved:** `data/orders.csv`, `data/experiment.csv`, and `data/weekly_orders.csv` remain untouched.
