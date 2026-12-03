"""
Day 1 — Sales Data Cleaning (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science, fresher.

What this does:
1. Loads a small sales CSV (20 rows, with 1 missing Sales value on purpose).
2. Cleans it: fills the missing Sales value, removes duplicates.
3. Calculates total sales by product and by region.
4. Saves 2 charts as PNGs: total sales by product, total sales by region.
5. Prints a short summary.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv("sales_data.csv")
print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 2. Clean: fill missing Sales with the median Sales, drop exact duplicates
median_sales = df["Sales"].median()
df["Sales"] = df["Sales"].fillna(median_sales)
df = df.drop_duplicates()
print(f"\nFilled 1 missing Sales value with the median (Rs {median_sales:,.0f}).")
print(f"Rows after cleaning: {len(df)}")

# 3. Total sales by product
sales_by_product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
print("\nTotal sales by product:")
print(sales_by_product)

# 4. Total sales by region
sales_by_region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nTotal sales by region:")
print(sales_by_region)

print(f"\nTotal sales overall: Rs {df['Sales'].sum():,.0f}")
print(f"Total quantity sold: {int(df['Quantity'].sum())} units")
print(f"Best-selling product: {sales_by_product.index[0]} (Rs {sales_by_product.iloc[0]:,.0f})")
print(f"Top region: {sales_by_region.index[0]} (Rs {sales_by_region.iloc[0]:,.0f})")

# 5. Chart 1 — Total sales by product
plt.figure(figsize=(8, 5))
sales_by_product.plot(kind="bar", color=["#2563eb", "#16a34a", "#f59e0b", "#dc2626"])
plt.title("Total Sales by Product")
plt.ylabel("Sales (Rs)")
plt.xlabel("Product")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.close()
print("\nSaved chart: sales_by_product.png")

# 6. Chart 2 — Total sales by region
plt.figure(figsize=(8, 5))
sales_by_region.plot(kind="bar", color="#2563eb")
plt.title("Total Sales by Region")
plt.ylabel("Sales (Rs)")
plt.xlabel("Region")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_region.png")
plt.close()
print("Saved chart: sales_by_region.png")
print("\nDone — Day 1 complete.")
