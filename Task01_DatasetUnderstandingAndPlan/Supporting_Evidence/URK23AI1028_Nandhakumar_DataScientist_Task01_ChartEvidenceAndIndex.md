# Task 1 — Chart Evidence and Output Index

**Student:** Nandhakumar (`URK23AI1028`)  
**Generator:** `python analysis.py`

## Generated Output Artifacts (`out/`)

| Output File | Format | Generator Function | Visual / Data Verification |
| :--- | :--- | :--- | :--- |
| `out/orders_clean.csv` | CSV (1,196 rows × 13 cols) | `main()` in `analysis.py` | Verified column order (`order_id..returned, revenue`), `YYYY-MM-DD` date strings, integer types, first row `NH25001` |
| `out/monthly_revenue.png` | PNG (150 DPI) | `plot_monthly_revenue()` | Displays 12 monthly bars (`2025-01` to `2025-12`), Rs currency y-axis formatting, exact bar labels, peak in `2025-10` (Rs 363,860) and `2025-11` (Rs 360,360) |
| `out/late_by_courier.png` | PNG (150 DPI) | `plot_late_by_courier()` | Grouped bar chart comparing `SwiftShip` vs `Vel Couriers` across `Tamil Nadu`, `Other South`, `Rest of India`, and `All` with percentage labels on every bar |

## Visual Interpretation Guide for Final Report (Heading 2)

1. **`out/monthly_revenue.png`:** Highlights clear seasonal demand spikes in January (`Rs 320,640`) and October–November (`Rs 363,860` and `Rs 360,360`), alongside softer Q2 months (`2025-04`: `Rs 161,940`, `2025-05`: `Rs 167,980`).
2. **`out/late_by_courier.png`:** Visually exposes Simpson's Paradox — SwiftShip's bars sit below Vel Couriers' bars in all three zone groups (`4.6%` vs `7.0%`, `10.3%` vs `15.0%`, `23.0%` vs `33.3%`), yet invert in the `All` group (`15.9%` vs `10.8%`) separated by the vertical dashed divider.
