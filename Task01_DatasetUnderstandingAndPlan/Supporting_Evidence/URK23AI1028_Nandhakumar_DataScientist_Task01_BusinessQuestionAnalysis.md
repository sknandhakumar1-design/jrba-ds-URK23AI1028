# Task 1 — Business Question Analysis & Simpson's Paradox Notes

**Student:** Nandhakumar (`URK23AI1028`)  
**Scenario:** Nesavu Handlooms (Business Decision Support for Mr. Senthil Kumar)

## 1. Core Business KPIs (`kpis(clean_df)`)

| KPI | Observed Value |
| :--- | :--- |
| Clean Orders | 1,196 |
| Unique Customers | 329 |
| Total Revenue | Rs 2,926,610 |
| Average Order Value (AOV) | Rs 2,447.00 |
| Repeat Customer Share (≥ 2 orders) | 65.3% |
| Late-Delivery Rate | 13.0% (155 / 1,196) |
| Return Rate | 5.9% (71 / 1,196) |

## 2. Structured Evidence for the Four Business Questions

1. **Top Product Category (Revenue):** **Saree** leads all categories with **558 orders** (46.7% of orders) and **Rs 2,225,800** (76.1% of total revenue), followed by Bedsheet (234 orders, Rs 325,130), Dhoti (229 orders, Rs 205,900), and Towel (175 orders, Rs 169,780).
2. **Top Five Customers (Revenue):**
   - `C1469`: 20 orders, Rs 70,970
   - `C1468`: 25 orders, Rs 70,500
   - `C1529`: 28 orders, Rs 64,550
   - `C1159`: 16 orders, Rs 53,980
   - `C1204`: 16 orders, Rs 53,060
3. **Monthly Revenue Pattern:** Monthly revenue peaked during the festive Q4 window in **2025-10 (Rs 363,860 across 149 orders, AOV Rs 2,442.01)** and **2025-11 (Rs 360,360 across 137 orders, AOV Rs 2,630.36)**, with strong January sales (**2025-01: Rs 320,640 across 128 orders, AOV Rs 2,505.00**) and lowest revenue in **2025-04 (Rs 161,940 across 81 orders)**.
4. **Courier Late-Delivery Performance (`late_rate_table`):**
   - **Overall (`All`):** SwiftShip = **15.9%** vs. Vel Couriers = **10.8%**.
   - **By Zone:** SwiftShip has *lower* late-delivery rates than Vel Couriers in **every individual zone** — Tamil Nadu (**4.6%** vs. **7.0%**), Other South (**10.3%** vs. **15.0%**), and Rest of India (**23.0%** vs. **33.3%**).

## 3. Simpson's Paradox — Evidence Breakdown

| Courier | Tamil Nadu Orders (% Share) | Tamil Nadu Late % | Other South Orders (% Share) | Other South Late % | Rest of India Orders (% Share) | Rest of India Late % | Overall Orders | Overall Late % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **SwiftShip** | 87 (17.3%) | **4.6%** | 155 (30.8%) | **10.3%** | 261 (51.9%) | **23.0%** | 503 | 15.9% |
| **Vel Couriers** | 489 (70.6%) | **7.0%** | 147 (21.2%) | **15.0%** | 57 (8.2%) | **33.3%** | 693 | 10.8% |

### Key Analytical Findings (Report Reference Notes)

- **Why the reversal occurs:** The two couriers serve vastly different geographic mixes. **70.6%** of Vel Couriers' shipments go to Tamil Nadu (the easiest, lowest-delay zone), and only **8.2%** go to Rest of India (the highest-delay zone). By contrast, **51.9%** of SwiftShip's shipments go to Rest of India and only **17.3%** to Tamil Nadu. Because Rest of India carries much higher base delay rates for both couriers, SwiftShip's aggregate rate is pulled upward by its harder route mix, while Vel Couriers' aggregate rate is pulled downward by its concentration in Tamil Nadu.
- **Why aggregate-only evaluation fails:** Concluding Vel Couriers is better based solely on its 10.8% aggregate rate ignores route difficulty and would be factually misleading at the zone level, where SwiftShip records lower late-delivery rates in all three zones.
- **Evidence-based recommendation for Mr. Senthil Kumar:** Evaluate and allocate courier volume **by delivery zone** rather than by overall late rate. Consider shifting Rest of India and Other South volume toward SwiftShip where capacity and commercial terms (shipping cost, SLA, and pickup coverage — not present in `orders.csv`) permit, rather than treating Vel Couriers as universally faster.
- **Scope limitation (no unsupported causal claims):** `orders.csv` does not record shipping fees, package weight, weather, or courier hub capacity, so observed rates establish zone-stratified performance differences without proving root-cause operational mechanisms.
