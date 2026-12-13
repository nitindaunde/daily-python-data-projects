# Day 13 — Sales Dashboard in Excel

Part of my 20-day Python + Data Analyst plan — one small project every day.

## Question
Can the whole sales story fit on one Excel page — KPIs, product and
region breakdowns, and charts — with numbers that update themselves?

## Data
`sales_data.csv` — the same 20 sample orders as Days 1/5/8 (Nov 2026,
created for practice). 1 missing Sales value filled with the median,
Rs 14,500 (highlighted yellow in the workbook).

## What I built
`sales_dashboard.xlsx` with 2 sheets:
- **Dashboard** — one page: 4 KPI cards (Total Sales, Total Units,
  Avg Order, Top Order), Sales-by-Product and Sales-by-Region tables
  with share %, and 2 bar charts.
- **Cleaned_Data** — the cleaned 20 rows, with filters on.

Every dashboard number is a **live Excel formula** over Cleaned_Data
(`SUM`, `AVERAGE`, `MAX`, `SUMIF`) — change a sale and the dashboard
updates. The workbook is built by `analysis.py` (Python + openpyxl),
and the Python totals were cross-checked against the Excel formulas
by recalculating in LibreOffice: exact match, difference 0.

To add slicers in Excel: click any cell in Cleaned_Data →
Insert → Slicer → Product / Region.

## Findings
- Total sales Rs 3,69,700 from 20 orders / 53 units; average order
  Rs 18,485; top single order Rs 49,000
- Laptop dominates: Rs 2,80,500 = 75.9% of all sales
- West is the top region: Rs 1,15,500 = 31.2%; East is lowest at
  Rs 68,250 (18.5%)

## Files
- `analysis.py` — cleaning + dashboard builder + charts
- `sales_data.csv` — sample data
- `sales_dashboard.xlsx` — the dashboard workbook
- `sales_by_product.png`, `sales_by_region.png` — charts

Run: `python3 analysis.py` (needs pandas + matplotlib + openpyxl)

Tomorrow: Day 14 — Week 2 big project: E-commerce SQL + Python Analysis.
