# Day 16 — Automate a Weekly Report in Python

Part of my 20-day Python + Data Analyst plan.

## Question
Instead of making the same sales summary by hand every week, can one
Python script read the data and write the weekly report automatically?

## Data
Sample data, created for practice (not real customers), reused from
Day 14/15: 60 orders, Jan–Jun 2026, in `sales_data.csv`.

## What I built
- `weekly_report.py` — groups orders into ISO weeks (Monday start),
  calculates latest-week KPIs, change vs the previous week, top
  category and region, then writes `weekly_report.md` and saves
  `weekly_revenue.png`. Run it again with fresh data and the report
  rebuilds itself.
- `weekly_report.md` — the auto-generated report (do not edit by hand;
  rerun the script)
- `weekly_revenue.png` — revenue for every week

## Findings (verified by the script's cross-check)
- 25 weeks covered, total revenue Rs 6,76,800 from 60 orders
- Best week: starting 16 Mar 2026 — Rs 72,500
- Average weekly revenue Rs 27,072, median Rs 17,000 — a few big
  Laptop weeks pull the average well above the typical week
- Latest sample week (22 Jun 2026) was small: Rs 5,500 from 2 orders,
  down 88.7% from the previous week's Rs 48,600 — the report flags
  the drop automatically instead of hiding it
- Cross-check: sum of weekly revenue − grand total = 0

Run: `python3 weekly_report.py` (needs pandas + matplotlib)

Tomorrow: Day 17 — Customer Segmentation (RFM basics).
