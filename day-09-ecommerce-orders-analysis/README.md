# Day 9 — E-commerce Orders Analysis

**20-day Python + Data Analyst plan — Day 9 of 20 — for Wed 9 Dec 2026**

## What I did

I took 30 e-commerce orders from Jan–Jun 2026 (`orders.csv`) and answered the
three questions from the plan: total revenue, orders by month, and the
best-selling products — with Pandas, the same way as Days 1 and 5.

Steps:
1. Loaded the raw file — 31 rows: 30 real orders + 1 duplicate OrderID
   (1019, the 27 Apr Laptop order, listed twice) and 2 missing Amount values.
2. Cleaned it: dropped the duplicate, filled the 2 missing Amount values
   with the median Amount, Rs 6,400 — the same cleaning rule as Days 1 and 5.
3. Grouped by month, product, category and region, and found the
   best and weakest months and the top product by revenue and by units.
4. Saved 2 bar charts from the grouped results.

## Results

| Finding | Result |
|---|---:|
| Clean orders | **30** (31 raw − 1 duplicate) |
| Total revenue | **Rs 5,04,300** |
| Total units sold | 57 |
| Average order value | **Rs 16,810** |
| Best month | **March 2026 — Rs 1,12,000** (6 orders) |
| Weakest month | February 2026 — Rs 61,100 (4 orders) |
| Top product by revenue | **Laptop — Rs 2,88,000** (6 orders, 57% of revenue) |
| Top product by units | **T-Shirt — 14 units** (only Rs 14,500 revenue) |
| Next by revenue | Smartphone Rs 1,10,000 · Headphones Rs 26,400 · Smartwatch Rs 24,000 |
| Revenue by category | Electronics Rs 4,61,600 (91.5%) · Fashion Rs 42,700 |
| Top region | **North — Rs 1,65,000**, then West Rs 1,24,300, South Rs 1,23,000, East Rs 92,000 |

Revenue by month: Jan Rs 78,200 · Feb Rs 61,100 · Mar Rs 1,12,000 ·
Apr Rs 70,400 · May Rs 98,200 · Jun Rs 84,400.

## What I learned

Revenue and units tell different stories: T-Shirt sold the most units (14)
but made only Rs 14,500, while 6 Laptops made Rs 2,88,000 — so "best-selling"
depends on whether you count units or rupees, and a shop needs both numbers.
March was the best month and February the weakest, even though both had a
similar number of orders — the mix of products matters more than the count.
Electronics is 91.5% of revenue here, so this store is really an electronics
store with a small fashion side. `groupby` + `agg` answers all three plan
questions in a few lines, and the median fill (Rs 6,400) is honest about the
2 missing Amounts instead of guessing them.

## Skills used

- Python, Pandas — `read_csv`, `drop_duplicates`, `fillna(median)`,
  `groupby` + `agg`, `idxmax` / `idxmin`
- Matplotlib — bar chart by month, horizontal bar chart by product

## Files

- `orders.csv` — 31 raw e-commerce orders, Jan–Jun 2026 (synthetic data)
- `analysis.py` — the full script (run it with `python3 analysis.py`)
- `revenue_by_month.png` — chart: revenue by month
- `revenue_by_product.png` — chart: revenue by product
- `linkedin/` — 3 LinkedIn images (1080×1080)

## How to run (phone-only)

Open Google Colab on your phone, upload `orders.csv` + `analysis.py`, run it.
No install — `pandas` is already there.
