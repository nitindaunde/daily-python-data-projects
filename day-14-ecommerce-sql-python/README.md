# Day 14 — ⭐ Week 2 Big Project: E-commerce SQL + Python Analysis

Part of my 20-day Python + Data Analyst plan — the Week 2 showcase project.

## Question
When sales data is split across three tables — orders, products and
customers — can SQL JOINs answer the business questions: revenue by
month, by category and by customer segment, top products, and repeat
customers?

## Data
Sample data, created for practice (not real customers):
- `orders.csv` — 60 orders, Jan–Jun 2026 (OrderID, Date, CustomerID,
  ProductID, Quantity, Amount)
- `products.csv` — 10 products with category and unit price
- `customers.csv` — 16 sample customers with segment (New / Regular /
  Premium) and region

## What I built
`analysis.py` loads the three CSVs into SQLite (`ecommerce.db`) and
answers each question with SQL — `JOIN`, `GROUP BY`, `HAVING`,
`strftime` for months — then cross-checks the SQL revenue total against
Pandas: exact match, difference 0. Two Matplotlib charts are saved from
the SQL results.

## Findings
- Total revenue Rs 6,76,800 from 60 orders / 79 units; average order
  Rs 11,280
- Electronics dominates: Rs 5,70,500 = 84.3% of revenue from 26 orders;
  Laptop alone is Rs 3,36,000 (49.6%, 7 units)
- Best month June 2026 (Rs 1,61,300, 9 orders); weakest May
  (Rs 42,100, 7 orders) — order count alone does not explain revenue,
  the product mix does
- Surprise: the "New" segment spent most (Rs 3,33,000, 49.2%), ahead of
  Premium (Rs 1,94,900) — a segment label does not guarantee spend; a
  few big electronics orders drive the total
- 10 of 16 customers ordered 3+ times; the most frequent (Customer D,
  9 orders) spent only Rs 30,500, while Customer E spent Rs 99,200 in
  3 orders — frequency and value are different things

## Files
- `analysis.py` — SQLite loading, JOIN queries, cross-check, charts
- `orders.csv`, `products.csv`, `customers.csv` — sample data
- `ecommerce.db` — the SQLite database built by the script
- `revenue_by_month.png`, `revenue_by_category.png` — charts

Run: `python3 analysis.py` (needs pandas + matplotlib; sqlite3 is built in)

Tomorrow: Day 15 — Power BI Sales Dashboard.
