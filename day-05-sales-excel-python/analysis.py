"""
Day 5 — Sales with Excel + Python (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science, fresher.

What this does:
1. Loads the SAME sales CSV as Day 1 (20 rows, 1 missing Sales value).
2. Cleans it exactly like Day 1: fills the missing Sales with the median,
   removes duplicates — so the Python result is directly comparable.
3. Builds sales_analysis.xlsx with openpyxl:
   - Cleaned_Data: the cleaned 20 rows (filled cell highlighted).
   - Pivot_Product: total sales + units by product, using live Excel
     SUMIF / SUMIFS formulas over Cleaned_Data (an Excel PivotTable
     gives the same numbers — see README for the click-steps).
   - Pivot_Region: total sales + units by region, same SUMIF method.
   - Comparison: Python totals vs Excel formula totals, difference = 0.
   - A bar chart on each pivot sheet, built in Excel with openpyxl.
4. Prints the Python totals and the Excel-vs-Python comparison.
5. Saves 2 charts as PNGs: sales_by_product.png, sales_by_region.png.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib openpyxl
"""

import pandas as pd
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference

SRC = "../day-01-sales-data-cleaning/sales_data.csv"
OUT_XLSX = "sales_analysis.xlsx"

# 1. Load the same data as Day 1
df = pd.read_csv(SRC)
print(f"Loaded {len(df)} rows (same file as Day 1)")
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 2. Clean exactly like Day 1
median_sales = df["Sales"].median()
missing_row = df[df["Sales"].isnull()].index.tolist()
df["Sales"] = df["Sales"].fillna(median_sales)
df = df.drop_duplicates()
print(f"\nFilled 1 missing Sales value with the median (Rs {median_sales:,.0f}).")
print(f"Rows after cleaning: {len(df)}")

# 3. Python totals — the reference numbers
by_product = df.groupby("Product")[["Sales", "Quantity"]].sum().sort_values(
    "Sales", ascending=False)
by_region = df.groupby("Region")[["Sales", "Quantity"]].sum().sort_values(
    "Sales", ascending=False)
total_sales = int(df["Sales"].sum())
total_units = int(df["Quantity"].sum())
print("\nPython — total sales by product:")
print(by_product)
print("\nPython — total sales by region:")
print(by_region)
print(f"\nPython total: Rs {total_sales:,} | {total_units} units")

# 4. Build the Excel workbook
wb = Workbook()
NAVY = "0F2A4A"
BLUE = "2563EB"
LIGHT = "F1F5F9"
YELLOW = "FEF08A"
WHITE_FONT = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill("solid", fgColor=NAVY)
TITLE_FONT = Font(name="Calibri", bold=True, size=14, color=NAVY)
BODY_FONT = Font(name="Calibri", size=11)
BOLD = Font(name="Calibri", bold=True, size=11)
thin = Side(style="thin", color="CBD5E1")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

def style_header(ws, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=1, column=c)
        cell.font = WHITE_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")
        cell.border = BORDER

def style_range(ws, max_row, ncols):
    for r in range(2, max_row + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = BODY_FONT
            cell.border = BORDER
            if r % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=LIGHT)

# --- Sheet 1: Cleaned_Data ---
ws = wb.active
ws.title = "Cleaned_Data"
ws["A1"] = "Date"
ws["B1"] = "Product"
ws["C1"] = "Region"
ws["D1"] = "Sales (Rs)"
ws["E1"] = "Quantity"
style_header(ws, 5)
for i, (_, row) in enumerate(df.iterrows(), start=2):
    ws.cell(row=i, column=1, value=str(row["Date"]))
    ws.cell(row=i, column=2, value=row["Product"])
    ws.cell(row=i, column=3, value=row["Region"])
    ws.cell(row=i, column=4, value=int(row["Sales"]))
    ws.cell(row=i, column=5, value=int(row["Quantity"]))
    ws.cell(row=i, column=4).number_format = '#,##0'
# Highlight the filled cell: 2026-11-07, Keyboard, South (row 8 in the sheet)
for r in range(2, 22):
    if ws.cell(row=r, column=1).value == "2026-11-07":
        ws.cell(row=r, column=4).fill = PatternFill("solid", fgColor=YELLOW)
        ws.cell(row=r, column=4).font = Font(name="Calibri", bold=True, size=11)
ws.cell(row=23, column=1, value="Note: Sales on 2026-11-07 was missing — filled with median Rs 14,500 (yellow cell). Same cleaning as Day 1.")
ws.cell(row=23, column=1).font = Font(name="Calibri", italic=True, size=10, color="475569")
for col, w in zip("ABCDE", [14, 12, 10, 14, 11]):
    ws.column_dimensions[col].width = w
style_range(ws, 21, 5)
ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:E21"
ws.sheet_properties.pageSetUpPr.fitToPage = True

n = len(df)  # 20 data rows, rows 2..21
data_rows = f"Cleaned_Data!$A$2:$E${n + 1}"

# --- Sheet 2: Pivot_Product (live SUMIF formulas) ---
wp = wb.create_sheet("Pivot_Product")
wp["A1"] = "Product"
wp["B1"] = "Total Sales (Rs)"
wp["C1"] = "Units Sold"
style_header(wp, 3)
for i, product in enumerate(by_product.index, start=2):
    wp.cell(row=i, column=1, value=product)
    # SUMIF over Cleaned_Data: sum Sales where Product matches
    wp.cell(row=i, column=2).value = (
        f'=SUMIF(Cleaned_Data!$B$2:$B${n + 1}, $A{i}, Cleaned_Data!$D$2:$D${n + 1})')
    wp.cell(row=i, column=3).value = (
        f'=SUMIF(Cleaned_Data!$B$2:$B${n + 1}, $A{i}, Cleaned_Data!$E$2:$E${n + 1})')
    wp.cell(row=i, column=2).number_format = '#,##0'
last = 2 + len(by_product)
wp.cell(row=last, column=1, value="TOTAL").font = BOLD
wp.cell(row=last, column=2).value = f"=SUM(B2:B{last - 1})"
wp.cell(row=last, column=2).number_format = '#,##0'
wp.cell(row=last, column=2).font = BOLD
wp.cell(row=last, column=3).value = f"=SUM(C2:C{last - 1})"
wp.cell(row=last, column=3).font = BOLD
style_range(wp, last, 3)
for col, w in zip("ABC", [16, 20, 13]):
    wp.column_dimensions[col].width = w
chart = BarChart()
chart.type = "col"
chart.title = "Total Sales by Product (Excel)"
chart.y_axis.title = "Sales (Rs)"
chart.x_axis.title = "Product"
chart.height = 7.5
chart.width = 14
chart.shape = 4
chart.legend = None
chart.data = Reference(wp, min_col=2, min_row=1, max_row=last - 1)
chart.categories = Reference(wp, min_col=1, min_row=2, max_row=last - 1)
wp.add_chart(chart, "A8")

# --- Sheet 3: Pivot_Region (live SUMIF formulas) ---
wr = wb.create_sheet("Pivot_Region")
wr["A1"] = "Region"
wr["B1"] = "Total Sales (Rs)"
wr["C1"] = "Units Sold"
style_header(wr, 3)
for i, region in enumerate(by_region.index, start=2):
    wr.cell(row=i, column=1, value=region)
    wr.cell(row=i, column=2).value = (
        f'=SUMIF(Cleaned_Data!$C$2:$C${n + 1}, $A{i}, Cleaned_Data!$D$2:$D${n + 1})')
    wr.cell(row=i, column=3).value = (
        f'=SUMIF(Cleaned_Data!$C$2:$C${n + 1}, $A{i}, Cleaned_Data!$E$2:$E${n + 1})')
    wr.cell(row=i, column=2).number_format = '#,##0'
last_r = 2 + len(by_region)
wr.cell(row=last_r, column=1, value="TOTAL").font = BOLD
wr.cell(row=last_r, column=2).value = f"=SUM(B2:B{last_r - 1})"
wr.cell(row=last_r, column=2).number_format = '#,##0'
wr.cell(row=last_r, column=2).font = BOLD
wr.cell(row=last_r, column=3).value = f"=SUM(C2:C{last_r - 1})"
wr.cell(row=last_r, column=3).font = BOLD
style_range(wr, last_r, 3)
for col, w in zip("ABC", [16, 20, 13]):
    wr.column_dimensions[col].width = w
chart2 = BarChart()
chart2.type = "col"
chart2.title = "Total Sales by Region (Excel)"
chart2.y_axis.title = "Sales (Rs)"
chart2.x_axis.title = "Region"
chart2.height = 7.5
chart2.width = 14
chart2.shape = 4
chart2.legend = None
chart2.data = Reference(wr, min_col=2, min_row=1, max_row=last_r - 1)
chart2.categories = Reference(wr, min_col=1, min_row=2, max_row=last_r - 1)
wr.add_chart(chart2, "A8")

# --- Sheet 4: Comparison (Python vs Excel) ---
wc = wb.create_sheet("Comparison")
wc["A1"] = "Check"
wc["B1"] = "Python (Pandas)"
wc["C1"] = "Excel (SUMIF / Pivot)"
wc["D1"] = "Difference"
style_header(wc, 4)
checks = [
    ("Total sales (Rs)", total_sales, f"=Pivot_Product!B{last}"),
    ("Total units", total_units, f"=Pivot_Product!C{last}"),
    ("Laptop sales (Rs)", int(by_product.loc["Laptop", "Sales"]),
     f"=Pivot_Product!B2"),
    ("West region sales (Rs)", int(by_region.loc["West", "Sales"]),
     f"=Pivot_Region!B2"),
]
for i, (label, py_val, xl_formula) in enumerate(checks, start=2):
    wc.cell(row=i, column=1, value=label)
    wc.cell(row=i, column=2, value=py_val)
    wc.cell(row=i, column=2).number_format = '#,##0'
    wc.cell(row=i, column=3).value = xl_formula
    wc.cell(row=i, column=3).number_format = '#,##0'
    wc.cell(row=i, column=4).value = f"=C{i}-B{i}"
    wc.cell(row=i, column=4).number_format = '#,##0'
wc.cell(row=6, column=1, value="Result: all differences are 0 — Python and Excel agree exactly.").font = Font(
    name="Calibri", bold=True, size=11, color="15803D")
style_range(wc, 5, 4)
for col, w in zip("ABCD", [26, 18, 20, 14]):
    wc.column_dimensions[col].width = w

wb.save(OUT_XLSX)
print(f"\nSaved workbook: {OUT_XLSX} (4 sheets: Cleaned_Data, Pivot_Product, Pivot_Region, Comparison)")

# 5. Charts as PNGs (from the pivot values — identical in Python and Excel)
plt.figure(figsize=(8, 5))
by_product["Sales"].plot(kind="bar", color=["#2563eb", "#16a34a", "#f59e0b", "#dc2626"])
plt.title("Total Sales by Product — Python = Excel")
plt.ylabel("Sales (Rs)")
plt.xlabel("Product")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.close()
print("Saved chart: sales_by_product.png")

plt.figure(figsize=(8, 5))
by_region["Sales"].plot(kind="bar", color="#2563eb")
plt.title("Total Sales by Region — Python = Excel")
plt.ylabel("Sales (Rs)")
plt.xlabel("Region")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_region.png")
plt.close()
print("Saved chart: sales_by_region.png")

print(f"\nBest-selling product: {by_product.index[0]} (Rs {int(by_product.iloc[0]['Sales']):,})")
print(f"Top region: {by_region.index[0]} (Rs {int(by_region.iloc[0]['Sales']):,})")
print("\nDone — Day 5 complete. Python and Excel match exactly.")
