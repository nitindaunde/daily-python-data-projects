# Day 1 — Sales Data Cleaning

**20-day Python + Data Analyst plan — Day 1 of 20**

## What I did

I took a small, messy sales file (`sales_data.csv`, 20 rows: Date, Product, Region, Sales, Quantity) and cleaned it with Python and Pandas, exactly like a junior Data Analyst does on the job.

Steps:
1. Loaded the CSV with Pandas.
2. Found 1 missing Sales value (Keyboard, South, 7 Nov) and filled it with the median Sales value — so no row is lost.
3. Removed any duplicate rows.
4. Calculated **total sales by product** and **total sales by region** using `groupby`.
5. Made 2 charts with Matplotlib and saved them as PNGs.

## Results

| Finding | Value |
|---|---|
| Total sales overall | Rs 369,700 |
| Total quantity sold | 53 units |
| Best-selling product | Laptop — Rs 280,500 |
| Top region | West — Rs 115,500 |

Total sales by product: Laptop Rs 280,500 · Monitor Rs 59,500 · Keyboard Rs 24,550 · Mouse Rs 5,150.
Total sales by region: West Rs 115,500 · North Rs 108,800 · South Rs 77,150 · East Rs 68,250 (after cleaning — the missing Keyboard/South sale was filled with the median, Rs 14,500).

## Skills used

- Python, Pandas — `read_csv`, `isnull`, `fillna`, `drop_duplicates`, `groupby`, `sum`
- Data cleaning — handling missing values, removing duplicates
- Matplotlib — bar charts, saving charts as PNG

## Files

- `sales_data.csv` — the raw sales data (20 rows)
- `analysis.py` — the full cleaning + analysis script (run it with `python3 analysis.py`)
- `sales_by_product.png` — chart: total sales by product
- `sales_by_region.png` — chart: total sales by region

## How to run

```bash
pip install pandas matplotlib
python3 analysis.py
```

## What I learned

How real data is never clean — one missing value can break a total — and how `groupby` turns raw rows into a simple answer a manager can use.
