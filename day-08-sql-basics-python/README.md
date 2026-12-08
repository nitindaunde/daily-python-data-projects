# Day 8 — SQL Basics with Python (sqlite3)

**20-day Python + Data Analyst plan — Day 8 of 20 — for Tue 8 Dec 2026**

## What I did

SQL is the biggest gap in my stack — Webkit24 and Inspot IT both ask for basic SQL, and Day 14 is the full SQL + Python project. So Day 8 is the first SQL step: I took the same 20-order sales data from Day 1 / Day 5, loaded it into SQLite with Python (`sqlite3`, no server, no install), and answered the same questions with SQL instead of Pandas.

Steps:
1. Loaded `sales_data.csv` with Pandas, filled the 1 missing Sales value with the median Rs 14,500 (same as Day 5).
2. Saved it as a SQLite table called `sales` with `df.to_sql()` — 20 rows, 5 columns.
3. Wrote 7 SQL queries: `SELECT`, `SUM` / `COUNT` / `AVG`, `WHERE`, `GROUP BY`, `ORDER BY`, `HAVING`, `LIMIT`.
4. Checked SQL total vs Python total — they must match.
5. Made a bar chart from the SQL `GROUP BY Region` result, not from Pandas.

## Results

| Finding | Result |
|---|---:|
| Orders | 20 |
| Total sales (SQL) | **Rs 3,69,700** |
| Total sales (Python) | Rs 3,69,700 — **difference Rs 0** |
| Total units | 53 |
| Average sale | Rs 18,485 |
| Sales by region (SQL) | West Rs 1,15,500 · North Rs 1,08,800 · South Rs 77,150 · East Rs 68,250 |
| Sales by product (SQL) | Laptop Rs 2,80,500 · Monitor Rs 59,500 · Keyboard Rs 24,550 · Mouse Rs 5,150 |
| West region only (`WHERE`) | 5 orders, Rs 1,15,500 |
| Laptop orders over Rs 46,000 | 3 — Rs 49,000 (20 Nov, West), Rs 48,000 (4 Nov, West), Rs 47,000 (8 Nov, East) |
| Regions over Rs 70,000 (`HAVING`) | West, North, South — East (Rs 68,250) drops out |
| Top 3 single orders (`LIMIT 3`) | Rs 49,000 · Rs 48,000 · Rs 47,000 — all Laptops |

## The 7 queries (in plain words)

1. `SELECT COUNT(*), SUM(Sales), SUM(Quantity), AVG(Sales) FROM sales` — how much, how many, average order.
2. `... GROUP BY Region ORDER BY total_sales DESC` — sales by region, biggest first.
3. `... GROUP BY Product ORDER BY total_sales DESC` — sales by product, biggest first.
4. `... WHERE Region = 'West'` — filter to one region only.
5. `... WHERE Product = 'Laptop' AND Sales > 46000` — filter with two conditions.
6. `... GROUP BY Region HAVING SUM(Sales) > 70000` — filter *after* grouping (this is what `HAVING` is for — `WHERE` cannot do this).
7. `... ORDER BY Sales DESC LIMIT 3` — top 3 biggest orders.

## What I learned

SQL asks the same questions Pandas does, but in one readable sentence: `GROUP BY` is the SQL version of Pandas `groupby`, `WHERE` filters rows before grouping, `HAVING` filters groups after grouping, and `ORDER BY ... LIMIT 3` is the top-N trick. The check matters most: SQL and Python gave the exact same total (Rs 3,69,700, difference 0), so I know the SQL is right — if they disagreed, the query would be wrong, not the data. `sqlite3` comes built into Python, so this whole project runs in Google Colab on a phone, no laptop and no database server needed.

## Skills used

- SQL — `SELECT`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`, `SUM` / `COUNT` / `AVG`
- Python — `sqlite3`, `pandas.read_sql_query`, `df.to_sql`
- Matplotlib — bar chart from a SQL query result

## Files

- `sales_data.csv` — 20 sales orders (same data as Day 1 / Day 5)
- `analysis.py` — the full script (run it with `python3 analysis.py`; it creates `sales.db`)
- `sales.db` — the SQLite database created by the script
- `sales_by_region_sql.png` — chart: total sales by region, from SQL
- `linkedin/` — 3 LinkedIn images (1080×1080)

## How to run (phone-only)

Open Google Colab on your phone, upload `sales_data.csv` + `analysis.py`, run it. No install — `sqlite3` and `pandas` are already there.
