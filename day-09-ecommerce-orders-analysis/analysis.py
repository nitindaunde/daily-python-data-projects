"""
Day 9 — E-commerce Orders Analysis (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science, fresher.

What this does:
1. Loads orders.csv — 31 raw rows of e-commerce orders, Jan-Jun 2026
   (30 real orders + 1 duplicate, 2 missing Amount values).
2. Cleans it: drops the duplicate OrderID, fills the 2 missing Amount
   values with the median Amount — same cleaning rule as Days 1 and 5.
3. Answers the plan questions: total revenue, orders by month,
   best-selling products (by revenue and by units), revenue by
   category and by region, average order value.
4. Saves 2 charts: revenue_by_month.png, revenue_by_product.png.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("orders.csv", parse_dates=["Date"])
print(f"Loaded {len(df)} raw order rows")

# --- Clean ---
n_dupes = df.duplicated(subset=["OrderID"]).sum()
df = df.drop_duplicates(subset=["OrderID"])
print(f"Removed {n_dupes} duplicate order(s)")

n_missing = df["Amount"].isna().sum()
median_amount = df["Amount"].median()
df["Amount"] = df["Amount"].fillna(median_amount)
print(f"Filled {n_missing} missing Amount value(s) with median Rs {median_amount:,.0f}")
print(f"Clean orders: {len(df)}")

# --- Totals ---
total_revenue = df["Amount"].sum()
total_units = df["Quantity"].sum()
avg_order = df["Amount"].mean()
print(f"\nTotal revenue: Rs {total_revenue:,.0f}")
print(f"Total orders: {len(df)}")
print(f"Total units sold: {total_units}")
print(f"Average order value: Rs {avg_order:,.0f}")

# --- Orders / revenue by month ---
df["Month"] = df["Date"].dt.strftime("%Y-%m")
by_month = df.groupby("Month").agg(orders=("OrderID", "count"),
                                   revenue=("Amount", "sum")).reset_index()
print("\nRevenue by month:")
print(by_month.to_string(index=False))
best_month = by_month.loc[by_month["revenue"].idxmax()]
weak_month = by_month.loc[by_month["revenue"].idxmin()]
print(f"Best month: {best_month['Month']} — Rs {best_month['revenue']:,.0f} "
      f"({int(best_month['orders'])} orders)")
print(f"Weakest month: {weak_month['Month']} — Rs {weak_month['revenue']:,.0f} "
      f"({int(weak_month['orders'])} orders)")

# --- Best-selling products ---
by_product = df.groupby("Product").agg(orders=("OrderID", "count"),
                                       units=("Quantity", "sum"),
                                       revenue=("Amount", "sum")
                                       ).sort_values("revenue", ascending=False)
print("\nBest-selling products (by revenue):")
print(by_product.to_string())
top_product = by_product.index[0]
print(f"Top product by revenue: {top_product} — "
      f"Rs {by_product.loc[top_product, 'revenue']:,.0f}")
top_units = by_product["units"].idxmax()
print(f"Top product by units: {top_units} — "
      f"{int(by_product.loc[top_units, 'units'])} units")

# --- Revenue by category and region ---
by_category = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
print("\nRevenue by category:")
print(by_category.to_string())
by_region = df.groupby("Region")["Amount"].sum().sort_values(ascending=False)
print("\nRevenue by region:")
print(by_region.to_string())
print(f"Top region: {by_region.index[0]} — Rs {by_region.iloc[0]:,.0f}")

# --- Charts ---
plt.figure(figsize=(10, 6))
plt.bar(by_month["Month"], by_month["revenue"], color="#2563eb")
plt.ylabel("Revenue (Rs)")
plt.title("Revenue by month — Jan to Jun 2026 (30 orders)")
plt.tight_layout()
plt.savefig("revenue_by_month.png")
print("\nSaved chart: revenue_by_month.png")

plt.figure(figsize=(10, 6))
prod = by_product.sort_values("revenue")
plt.barh(prod.index, prod["revenue"], color="#16a34a")
plt.xlabel("Revenue (Rs)")
plt.title("Revenue by product — 30 orders")
plt.tight_layout()
plt.savefig("revenue_by_product.png")
print("Saved chart: revenue_by_product.png")

print("\nDone — Day 9 complete.")
