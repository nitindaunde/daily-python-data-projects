# Day 7 — ⭐ WEEK 1 BIG PROJECT: Superstore Sales Analysis

**20-day Python + Data Analyst plan — Day 7 of 20, Week 1 essential project**
**Resume project: Sales Data Analysis and Dashboard**

**Status: ✅ Built locally 2026-12-05 (for Day 7, Monday 7 Dec) — not yet pushed to GitHub.**

## What I did

Full EDA on a Superstore-style sales dataset — `superstore.csv`, 182 rows, Jan–Nov 2026
(synthetic Superstore-style data, generated for this project with seed 7 — labelled as such,
not a real store's data). Steps:

1. **Cleaned it:** 2 missing Sales values filled with the median, 2 missing Profit values
   filled with the median, 2 duplicate rows removed → 180 clean orders.
2. **Grouped it:** total sales and profit by region, by category, by product, and by month.
3. **Found the story:** which region and category actually make money, the top 10 products,
   the best month, and the 8 orders that lost money.
4. **Charted it:** 4 charts with Matplotlib.

## Results — verified by running analysis.py twice, same numbers both times

| Finding | Result |
|---|---:|
| Total sales (180 orders) | Rs 46,80,219 |
| Total profit | Rs 6,63,257 |
| Profit margin | 14.2% |
| Total units sold | 549 |
| Top region | West — Rs 18,71,794 (54 orders) |
| Top category | Technology — Rs 24,96,242, profit Rs 4,35,642 |
| Top product | Laptop — Rs 14,19,227 (31 units) |
| Best month | July 2026 — Rs 12,53,600 |
| Weakest month | October 2026 — Rs 79,860 |
| Loss-making orders | 8 of 180 |

By region: West Rs 18,71,794 · North Rs 9,76,660 · East Rs 9,46,926 · South Rs 8,84,839.
By category: Technology Rs 24,96,242 · Furniture Rs 21,01,860 · Office Supplies Rs 82,117
(57 orders — lots of small orders, very little sales).

Top 5 products: Laptop Rs 14,19,227 · Sofa Rs 7,18,343 · Desk Rs 5,80,066 ·
Monitor Rs 5,59,033 · Bookshelf Rs 4,23,761.

## What I learned

Technology brings the most sales AND the most profit here, while Office Supplies keeps
the team busy with 57 small orders for only Rs 82,117. West is the strongest region by
far. And 8 orders lost money — discounting / low-margin Furniture is where the profit
leaks. That is the kind of finding a dashboard should surface first.

## Skills used

- Python, Pandas — `read_csv`, `isnull`, `fillna` (median), `drop_duplicates`, `groupby`, `to_datetime`
- EDA — grouping by region / category / product / month, profit margin, loss-making orders
- Matplotlib — bar and line charts, saving charts as PNG

## Files

- `superstore.csv` — the Superstore-style dataset (182 rows, Jan–Nov 2026)
- `analysis.py` — the full script: cleans, groups, prints findings, saves 4 charts (run it with `python3 analysis.py`)
- `sales_by_region.png` — chart: total sales by region
- `sales_by_category.png` — chart: total sales by category
- `profit_by_category.png` — chart: total profit by category
- `monthly_sales.png` — chart: monthly sales trend, Jan–Nov 2026

## How to run

```bash
pip install pandas matplotlib
python3 analysis.py
```
