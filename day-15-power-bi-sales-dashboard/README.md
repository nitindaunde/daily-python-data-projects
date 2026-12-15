# Day 15 — Power BI Sales Dashboard

Part of my 20-day Python + Data Analyst plan.

## Question
Can the Day 14 e-commerce data become a one-page sales dashboard —
KPI cards, revenue by month/category/segment/region, and slicers —
with every number checked before it goes on the dashboard?

## Data
Sample data, created for practice (not real customers), reused from
Day 14: 60 orders, Jan–Jun 2026, 10 products, 16 customers.
`analysis.py` joins orders + products + customers into one clean,
dashboard-ready table, `sales_data.csv`.

## What I built
- `sales_data.csv` — one flat table ready to import into Power BI
- `dax_measures.txt` — the DAX for every KPI card (Total Revenue,
  Total Orders, Average Order Value, Total Customers, Electronics
  Share %) plus the one-page dashboard layout: 4 KPI cards, revenue
  by month, by category, by segment/region, and slicers for
  Category / Segment / Region / Month
- `analysis.py` — computes and cross-checks every KPI in Python
  first (category and month totals must equal the grand total),
  and saves the two chart images
- `dashboard_preview.png` — preview of the dashboard layout

Honest note: I am phone-only right now, so this folder contains the
dashboard data, DAX measures, layout and preview — not a .pbix file.
Import `sales_data.csv` into Power BI Desktop, paste the measures,
and the dashboard rebuilds in minutes.

## Findings (same verified numbers as Day 14)
- Total revenue Rs 6,76,800 from 60 orders / 79 units / 16 customers;
  average order Rs 11,280
- Electronics Rs 5,70,500 = 84.3% of revenue; Laptop alone
  Rs 3,36,000 (49.6%)
- Best month June 2026 (Rs 1,61,300); weakest May (Rs 42,100)
- New segment spent most (Rs 3,33,000, 49.2%), ahead of Premium
  (Rs 1,94,900) and Regular (Rs 1,48,900)
- South is the top region (Rs 2,05,100), West the lowest
  (Rs 85,700) — a 2.4x gap the slicers make easy to explore
- Cross-check: category total = month total = grand total,
  difference 0

## Files
- `analysis.py` — join, KPI calculation, cross-check, charts
- `sales_data.csv` — dashboard-ready sample data
- `dax_measures.txt` — Power BI DAX measures + layout
- `revenue_by_month.png`, `revenue_by_category.png` — charts
- `dashboard_preview.png` — dashboard layout preview

Run: `python3 analysis.py` (needs pandas + matplotlib)

Tomorrow: Day 16 — Automate a Weekly Report in Python.
