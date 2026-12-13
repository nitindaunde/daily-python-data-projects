"""Day 13 - Sales Dashboard in Excel.

Builds a one-page Excel dashboard (sales_dashboard.xlsx) from the same
20-order sales data as Days 1/5/8. KPI cells and summary tables use live
Excel formulas (SUM / AVERAGE / MAX / SUMIF) over the Cleaned_Data sheet,
so the dashboard updates if the data changes. Python totals are printed
as a cross-check - they must match the Excel formulas exactly.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

# --- Clean (same rule as Days 1/5: missing Sales -> median) ---
df = pd.read_csv("sales_data.csv")
raw_rows = len(df)
median_sales = df["Sales"].median()
df["Sales"] = df["Sales"].fillna(median_sales)
df = df.drop_duplicates().reset_index(drop=True)

total_sales = int(df["Sales"].sum())
total_units = int(df["Quantity"].sum())
orders = len(df)
avg_order = df["Sales"].mean()
top_order = int(df["Sales"].max())
by_product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
by_region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
units_product = df.groupby("Product")["Quantity"].sum()

print(f"Raw rows: {raw_rows}, clean orders: {orders}, median fill: Rs {median_sales:,.0f}")
print(f"Total sales: Rs {total_sales:,} | Units: {total_units} | Avg order: Rs {avg_order:,.0f} | Top order: Rs {top_order:,}")
print("By product:"); print(by_product.to_string())
print("By region:"); print(by_region.to_string())
print(f"Laptop share: {by_product['Laptop']/total_sales*100:.1f}% | West share: {by_region['West']/total_sales*100:.1f}%")

# --- Charts (PNG) ---
for series, title, fname, color in [
    (by_product, "Sales by product (Rs)", "sales_by_product.png", "#2563eb"),
    (by_region, "Sales by region (Rs)", "sales_by_region.png", "#16a34a"),
]:
    fig, ax = plt.subplots(figsize=(7, 4.2))
    series.plot(kind="bar", ax=ax, color=color)
    ax.set_title(title); ax.set_ylabel("Rs"); ax.set_xlabel("")
    for i, v in enumerate(series):
        ax.text(i, v, f"{v:,.0f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout(); plt.savefig(fname, dpi=150); plt.close()
print("Saved sales_by_product.png, sales_by_region.png")

# --- Excel dashboard ---
NAVY = "0F2A4A"; BLUE = "2563EB"; LIGHT = "E2E8F0"; YELLOW = "FFF3B0"
thin = Side(style="thin", color="CBD5E1")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook()

data = wb.active; data.title = "Cleaned_Data"
data.append(list(df.columns))
for _, row in df.iterrows():
    data.append([row["Date"], row["Product"], row["Region"], int(row["Sales"]), int(row["Quantity"])])
for c in data[1]:
    c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=NAVY)
# highlight the median-filled cell (Keyboard, South, 2026-11-07)
for r in range(2, orders + 2):
    if data.cell(r, 1).value == "2026-11-07":
        data.cell(r, 4).fill = PatternFill("solid", fgColor=YELLOW)
data.auto_filter.ref = f"A1:E{orders+1}"
for i, w in enumerate([13, 12, 10, 12, 10], 1):
    data.column_dimensions[get_column_letter(i)].width = w
last = orders + 1

dash = wb.create_sheet("Dashboard", 0)
dash.sheet_properties.pageSetUpPr.fitToPage = True
dash.page_setup.orientation = "landscape"; dash.page_setup.fitToWidth = 1; dash.page_setup.fitToHeight = 1
for col, w in zip("ABCDEFGH", [22, 16, 22, 16, 22, 16, 22, 16]):
    dash.column_dimensions[col].width = w
dash.merge_cells("A1:H1")
dash["A1"] = "SALES DASHBOARD  —  Day 13  (20 orders, Nov 2026, sample data)"
dash["A1"].font = Font(bold=True, size=15, color="FFFFFF")
dash["A1"].fill = PatternFill("solid", fgColor=NAVY)
dash["A1"].alignment = Alignment(horizontal="center", vertical="center")
dash.row_dimensions[1].height = 34

kpis = [
    ("Total Sales", f"=SUM(Cleaned_Data!D2:D{last})", '#,##0'),
    ("Total Units", f"=SUM(Cleaned_Data!E2:E{last})", '#,##0'),
    ("Avg Order (Rs)", f"=AVERAGE(Cleaned_Data!D2:D{last})", '#,##0'),
    ("Top Order (Rs)", f"=MAX(Cleaned_Data!D2:D{last})", '#,##0'),
]
for i, (label, formula, fmt) in enumerate(kpis):
    c1, c2 = 2 * i + 1, 2 * i + 2
    lab = dash.cell(3, c1, label); val = dash.cell(4, c1, formula)
    dash.merge_cells(start_row=3, start_column=c1, end_row=3, end_column=c2)
    dash.merge_cells(start_row=4, start_column=c1, end_row=4, end_column=c2)
    lab.font = Font(bold=True, color="FFFFFF"); lab.fill = PatternFill("solid", fgColor=BLUE)
    lab.alignment = Alignment(horizontal="center")
    val.font = Font(bold=True, size=16); val.number_format = fmt
    val.fill = PatternFill("solid", fgColor=LIGHT); val.alignment = Alignment(horizontal="center")
    val.border = border
dash.row_dimensions[4].height = 30

def summary_table(title, items, key_col, start_col):
    """items: list of names; Sales + Share via SUMIF over Cleaned_Data."""
    r = 6
    dash.merge_cells(start_row=r, start_column=start_col, end_row=r, end_column=start_col + 2)
    h = dash.cell(r, start_col, title)
    h.font = Font(bold=True, color="FFFFFF"); h.fill = PatternFill("solid", fgColor=NAVY)
    h.alignment = Alignment(horizontal="center")
    for j, head in enumerate([title.split()[-1], "Sales (Rs)", "Share"]):
        c = dash.cell(r + 1, start_col + j, head)
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor=LIGHT); c.border = border
    for i, name in enumerate(items):
        row = r + 2 + i
        dash.cell(row, start_col, name).border = border
        s = dash.cell(row, start_col + 1,
                      f'=SUMIF(Cleaned_Data!{key_col}2:{key_col}{last},'
                      f'{get_column_letter(start_col)}{row},Cleaned_Data!D2:D{last})')
        s.number_format = '#,##0'; s.border = border
        sh = dash.cell(row, start_col + 2,
                       f'={get_column_letter(start_col+1)}{row}/$A$4')
        sh.number_format = '0.0%'; sh.border = border
    return r + 1, r + 1 + len(items)  # header row, last data row

p_head, p_last = summary_table("Sales by Product", list(by_product.index), "B", 1)
r_head, r_last = summary_table("Sales by Region", list(by_region.index), "C", 5)

for title, head, last_row, col, anchor in [
    ("Sales by Product", p_head, p_last, 2, "A13"),
    ("Sales by Region", r_head, r_last, 6, "E13"),
]:
    chart = BarChart(); chart.type = "col"; chart.title = title
    chart.y_axis.title = "Rs"; chart.legend = None
    chart.height = 7; chart.width = 12
    chart.add_data(Reference(dash, min_col=col, min_row=head, max_row=last_row), titles_from_data=True)
    chart.set_categories(Reference(dash, min_col=col - 1, min_row=head + 1, max_row=last_row))
    dash.add_chart(chart, anchor)

dash.merge_cells("A29:H31")
dash["A29"] = ("How to read: every number above is a live Excel formula over Cleaned_Data "
               "(SUM / AVERAGE / MAX / SUMIF) - change a sale and the dashboard updates. "
               "Yellow cell in Cleaned_Data = 1 missing Sales filled with the median Rs 14,500. "
               "To add slicers in Excel: click any cell in Cleaned_Data > Insert > Slicer > Product / Region. "
               "Sample data created for practice.")
dash["A29"].alignment = Alignment(wrap_text=True, vertical="top")

wb.save("sales_dashboard.xlsx")
print("Saved sales_dashboard.xlsx (Dashboard + Cleaned_Data)")
print(f"CHECK Python total Rs {total_sales:,} must equal Dashboard A4 formula result")
