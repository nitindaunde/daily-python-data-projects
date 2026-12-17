# Day 17 — Customer Segmentation (RFM basics)

Part of my 20-day Python + Data Analyst plan.

## Question
Which customers are our best, which are regular, and is anyone
drifting away? RFM answers this with three simple numbers per
customer: Recency (days since last order), Frequency (order count)
and Monetary (total spend).

## Data
Sample data, created for practice (not real customers), reused from
Day 14–16: 60 orders, 16 customers, Jan–Jun 2026, in `sales_data.csv`.
Snapshot date = 27 Jun 2026, the day after the last sample order.

## What I built
- `rfm_analysis.py` — builds one RFM row per customer, applies clear
  segment rules (Champions = 4+ orders and Rs 50,000+ spend;
  Loyal/Recent = ordered in last 60 days with 2+ orders;
  At Risk = no order for 120+ days; otherwise Regular), then saves
  the tables and charts. Rules are written in plain code so anyone
  can check or change them.
- `rfm_customers.csv` / `segment_summary.csv` — the results
- `rfm_segments.png` — revenue by segment + recency vs spend

## Findings (verified by the script's cross-check)
- 16 customers, 60 orders, total revenue Rs 6,76,800
- **Champions: only 5 customers, but Rs 3,29,500 — 48.7% of revenue**
- Loyal/Recent: 8 customers, Rs 2,63,200 (38.9%)
- Regular: 3 customers, Rs 84,100 (12.4%)
- No customer is "At Risk" yet — the longest gap is 103 days, and
  15 of 16 customers ordered more than once
- Top 5 customers alone are 58.1% of revenue, so keeping repeat
  buyers happy matters more than chasing only new ones
- Cross-check: RFM revenue total − raw data total = 0, and RFM
  order count = 60

Run: `python3 rfm_analysis.py` (needs pandas + matplotlib)

Tomorrow: Day 18 — Simple Prediction with Machine Learning.
