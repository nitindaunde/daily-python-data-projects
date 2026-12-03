# Day 2 — Expense Tracker in Python

**20-day Python + Data Analyst plan — Day 2 of 20**

## What I did

I recorded 6 days of daily expenses in a CSV (`expenses.csv`, 21 rows: Date, Category, Item, Amount) and analysed them with Python and Pandas — the same cleaning habit as Day 1, on a new kind of data.

Steps:
1. Loaded the CSV with Pandas.
2. Found 1 missing Amount (Breakfast, 6 Dec) and filled it with the median Amount, Rs 135 — so no row is lost.
3. Removed 1 duplicate row (Bus fare, 1 Dec, entered twice).
4. Calculated **total spend by category** and **spend per day** using `groupby`.
5. Made 2 charts with Matplotlib and saved them as PNGs.

## Results

| Finding | Value |
|---|---|
| Total spend overall | Rs 4,652 |
| Days tracked | 6 (1–6 Dec 2026) |
| Average spend per day | Rs 775 |
| Biggest category | Food — Rs 2,615 |
| Highest-spend day | 2 Dec 2026 — Rs 1,190 |

Total spend by category: Food Rs 2,615 · Study Rs 499 · Entertainment Rs 449 · Health Rs 320 · Transport Rs 320 · Mobile Recharge Rs 299 · Shopping Rs 150.
Spend per day: 1 Dec Rs 220 · 2 Dec Rs 1,190 · 3 Dec Rs 579 · 4 Dec Rs 729 · 5 Dec Rs 1,159 · 6 Dec Rs 775.

## Skills used

- Python, Pandas — `read_csv`, `isnull`, `fillna`, `drop_duplicates`, `groupby`, `sum`, `nunique`, `idxmax`
- Data cleaning — handling missing values, removing duplicates
- Matplotlib — bar charts, saving charts as PNG

## Files

- `expenses.csv` — the raw expenses data (21 rows)
- `analysis.py` — the full cleaning + analysis script (run it with `python3 analysis.py`)
- `spend_by_category.png` — chart: total spend by category
- `spend_by_day.png` — chart: spend per day

## How to run

```bash
pip install pandas matplotlib
python3 analysis.py
```

## What I learned

The same cleaning steps work on any messy table — and `groupby` turns a list of small daily spends into a clear answer: most of my money went on Food, and one big grocery day can double a day's spend.
