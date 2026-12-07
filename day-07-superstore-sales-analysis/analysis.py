"""Day 7 - Week 1 BIG PROJECT: Superstore Sales Analysis (Superstore-style dataset).

Dataset: superstore.csv, 182 rows (180 orders + 2 duplicates), Jan-Nov 2026,
synthetic Superstore-style data generated for this project (seed 7).
Run: python3 analysis.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("superstore.csv")
print(f"Raw rows: {len(df)}")
print(f"Missing Sales: {df['Sales'].isna().sum()}, Missing Profit: {df['Profit'].isna().sum()}")
print(f"Duplicate rows: {df.duplicated().sum()}")

# Clean: fill missing Sales / Profit with median, drop duplicates
df["Sales"] = df["Sales"].fillna(df["Sales"].median())
df["Profit"] = df["Profit"].fillna(df["Profit"].median())
df = df.drop_duplicates().reset_index(drop=True)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
print(f"Cleaned rows: {len(df)}")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_qty = df["Quantity"].sum()
margin = total_profit / total_sales * 100
print(f"\nTotal sales: Rs {total_sales:,.0f} | Total profit: Rs {total_profit:,.0f} | Margin: {margin:.1f}% | Units: {total_qty}")
print(f"Loss-making orders: {(df['Profit'] < 0).sum()} of {len(df)}")

by_region = df.groupby("Region").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "count")).sort_values("Sales", ascending=False)
by_category = df.groupby("Category").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "count")).sort_values("Sales", ascending=False)
by_product = df.groupby("Product").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Quantity=("Quantity", "sum")).sort_values("Sales", ascending=False)
by_month = df.groupby("Month").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")).sort_index()
print("\nBy region:\n", by_region)
print("\nBy category:\n", by_category)
print("\nTop 10 products:\n", by_product.head(10))
print("\nBy month:\n", by_month)

plt.rcParams["figure.figsize"] = (10, 6)
by_region["Sales"].plot(kind="bar", color="#2563eb", title="Total Sales by Region")
plt.ylabel("Sales (Rs)"); plt.tight_layout(); plt.savefig("sales_by_region.png"); plt.close()
by_category["Sales"].plot(kind="bar", color="#16a34a", title="Total Sales by Category")
plt.ylabel("Sales (Rs)"); plt.tight_layout(); plt.savefig("sales_by_category.png"); plt.close()
by_category["Profit"].plot(kind="bar", color="#f59e0b", title="Total Profit by Category")
plt.ylabel("Profit (Rs)"); plt.tight_layout(); plt.savefig("profit_by_category.png"); plt.close()
by_month["Sales"].plot(kind="line", marker="o", color="#2563eb", title="Monthly Sales Trend (Jan-Nov 2026)")
plt.ylabel("Sales (Rs)"); plt.xticks(rotation=45); plt.tight_layout(); plt.savefig("monthly_sales.png"); plt.close()
print("\nSaved charts: sales_by_region.png, sales_by_category.png, profit_by_category.png, monthly_sales.png")
print("Done - Day 7 complete.")
