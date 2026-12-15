"""Day 15 - Power BI Sales Dashboard (data + KPI layer).

Builds one clean, dashboard-ready sales table from the Day 14 sample
orders/products/customers, computes every KPI card the Power BI
dashboard shows, and saves chart images. The DAX for each KPI is in
dax_measures.txt, so the same dashboard can be rebuilt in Power BI
Desktop in minutes: import sales_data.csv, add the measures, add
slicers for Category / Segment / Region.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "..", "day-14-ecommerce-sql-python")

orders = pd.read_csv(os.path.join(SRC, "orders.csv"), parse_dates=["Date"])
products = pd.read_csv(os.path.join(SRC, "products.csv"))
customers = pd.read_csv(os.path.join(SRC, "customers.csv"))

df = orders.merge(products, on="ProductID").merge(customers, on="CustomerID")
df["Month"] = df["Date"].dt.strftime("%Y-%m")
df = df.sort_values("Date")
df.to_csv(os.path.join(BASE, "sales_data.csv"), index=False)

total_revenue = int(df["Amount"].sum())
total_orders = len(df)
total_units = int(df["Quantity"].sum())
avg_order = total_revenue / total_orders
customers_count = df["CustomerID"].nunique()
by_category = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
by_month = df.groupby("Month")["Amount"].sum()
by_segment = df.groupby("Segment")["Amount"].sum().sort_values(ascending=False)
by_region = df.groupby("Region")["Amount"].sum().sort_values(ascending=False)
top_product = df.groupby("Product")["Amount"].sum().idxmax()
top_product_rev = int(df.groupby("Product")["Amount"].sum().max())

print(f"Total revenue : Rs {total_revenue:,}")
print(f"Orders        : {total_orders}  Units: {total_units}  Customers: {customers_count}")
print(f"Average order : Rs {avg_order:,.0f}")
print("By category:"); print(by_category)
print("By month:"); print(by_month)
print("By segment:"); print(by_segment)
print("By region:"); print(by_region)
print(f"Top product   : {top_product} Rs {top_product_rev:,} ({top_product_rev/total_revenue:.1%})")
# Cross-check: category total must equal grand total
assert int(by_category.sum()) == total_revenue
assert int(by_month.sum()) == total_revenue
print("Cross-check   : category and month totals = grand total, difference 0")

# Charts (dashboard visuals)
plt.figure(figsize=(8, 4.5))
by_month.plot(kind="bar", color="#2563eb")
plt.title("Revenue by Month (Rs)"); plt.ylabel("Rs"); plt.tight_layout()
plt.savefig(os.path.join(BASE, "revenue_by_month.png"), dpi=150); plt.close()

plt.figure(figsize=(8, 4.5))
by_category.plot(kind="barh", color="#16a34a")
plt.title("Revenue by Category (Rs)"); plt.xlabel("Rs"); plt.tight_layout()
plt.savefig(os.path.join(BASE, "revenue_by_category.png"), dpi=150); plt.close()
print("Saved sales_data.csv + 2 charts")
