# Day 5 — Sales with Excel + Python

**20-day Python + Data Analyst plan — Day 5 of 20**

## What I did

I took the **same sales data as Day 1** (`sales_data.csv`, 20 rows, 1 missing Sales value) and analysed it in **Excel** — then compared the Excel result with the Python (Pandas) result from Day 1.

Steps:
1. Loaded the same CSV with Pandas and cleaned it exactly like Day 1: filled the missing Sales (7 Nov, Keyboard, South) with the median, Rs 14,500, and removed duplicates.
2. Built `sales_analysis.xlsx` with Python + openpyxl, with 4 sheets:
   - **Cleaned_Data** — the cleaned 20 rows (the filled cell is highlighted yellow).
   - **Pivot_Product** — total sales + units by product, using live Excel `SUMIF` formulas over Cleaned_Data, plus a bar chart.
   - **Pivot_Region** — total sales + units by region, same `SUMIF` method, plus a bar chart.
   - **Comparison** — Python totals vs Excel totals, with a Difference column.
3. Saved 2 charts with Matplotlib as PNGs.

## How to make a real PivotTable in Excel (same numbers)

The `SUMIF` tables in the workbook give exactly the same result as a PivotTable. To do it by clicks in Excel:
1. Open `sales_analysis.xlsx` → **Cleaned_Data** → select A1:E21 → **Insert → PivotTable**.
2. Drag **Product** to Rows, **Sales** to Values (Sum) — you get the Pivot_Product table.
3. Repeat with **Region** in Rows for the Pivot_Region table.
4. Insert → Bar Chart on either pivot for the chart.

## Results — Python and Excel agree exactly

| Finding | Python (Pandas) | Excel (SUMIF / Pivot) | Difference |
|---|---:|---:|---:|
| Total sales | Rs 369,700 | Rs 369,700 | 0 |
| Total units | 53 | 53 | 0 |
| Laptop | Rs 280,500 | Rs 280,500 | 0 |
| Monitor | Rs 59,500 | Rs 59,500 | 0 |
| Keyboard | Rs 24,550 | Rs 24,550 | 0 |
| Mouse | Rs 5,150 | Rs 5,150 | 0 |
| West (top region) | Rs 115,500 | Rs 115,500 | 0 |
| North | Rs 108,800 | Rs 108,800 | 0 |
| South | Rs 77,150 | Rs 77,150 | 0 |
| East | Rs 68,250 | Rs 68,250 | 0 |

Verified by opening the workbook in LibreOffice and recalculating: every Excel formula returns the Python number, and all 4 checks in the Comparison sheet show a difference of 0.

## Skills used

- Python, Pandas — `read_csv`, `isnull`, `fillna` (median), `drop_duplicates`, `groupby`
- Excel — `SUMIF` / `SUMIFS` logic, PivotTable steps, bar charts, SUM totals
- openpyxl — building a formatted workbook with formulas and charts from Python
- Matplotlib — bar charts, saving charts as PNG

## Files

- `sales_data.csv` — the same raw sales data as Day 1 (20 rows)
- `analysis.py` — the full script: cleans the data, builds the Excel workbook, prints the comparison (run it with `python3 analysis.py`)
- `sales_analysis.xlsx` — the workbook: Cleaned_Data, Pivot_Product, Pivot_Region, Comparison (with charts on the pivot sheets)
- `sales_by_product.png` — chart: total sales by product
- `sales_by_region.png` — chart: total sales by region

## How to run

```bash
pip install pandas matplotlib openpyxl
python3 analysis.py
```

## What I learned

The same question — "how much did we sell, by product and by region?" — has the same answer in Python and in Excel, as long as the cleaning is the same. The median fill (Rs 14,500) matters in both: without it, the total would be Rs 14,500 short. Excel's `SUMIF` is the formula version of Pandas `groupby`, and a PivotTable is the click version of both.
