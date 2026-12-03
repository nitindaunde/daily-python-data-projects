"""
Day 2 — Expense Tracker in Python (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science, Marathwada Institute of
Technology, Aurangabad (per LinkedIn profile) — fresher.

What this does:
1. Loads daily expenses from a CSV (21 rows, with 1 missing Amount
   on purpose and 1 duplicate row on purpose).
2. Cleans it: fills the missing Amount with the median, removes
   the duplicate row.
3. Calculates total spend by category and the average spend per day.
4. Saves 2 charts as PNGs: total spend by category, daily spend.
5. Prints a short summary.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv("expenses.csv")
print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 2. Clean: fill missing Amount with the median Amount, drop exact duplicates
median_amount = df["Amount"].median()
df["Amount"] = df["Amount"].fillna(median_amount)
before = len(df)
df = df.drop_duplicates()
print(f"\nFilled 1 missing Amount with the median (Rs {median_amount:,.0f}).")
print(f"Removed {before - len(df)} duplicate row(s).")
print(f"Rows after cleaning: {len(df)}")

# 3. Total spend by category
spend_by_category = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
print("\nTotal spend by category:")
print(spend_by_category)

# 4. Spend per day
spend_by_day = df.groupby("Date")["Amount"].sum()
print("\nTotal spend by day:")
print(spend_by_day)

total = df["Amount"].sum()
days = df["Date"].nunique()
print(f"\nTotal spend overall: Rs {total:,.0f}")
print(f"Days tracked: {days} — average spend per day: Rs {total / days:,.0f}")
print(f"Biggest category: {spend_by_category.index[0]} (Rs {spend_by_category.iloc[0]:,.0f})")
print(f"Highest-spend day: {spend_by_day.idxmax()} (Rs {spend_by_day.max():,.0f})")

# 5. Chart 1 — Total spend by category
plt.figure(figsize=(8, 5))
spend_by_category.plot(
    kind="bar",
    color=["#2563eb", "#16a34a", "#f59e0b", "#dc2626", "#7c3aed", "#0891b2", "#db2777"],
)
plt.title("Total Spend by Category")
plt.ylabel("Spend (Rs)")
plt.xlabel("Category")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("spend_by_category.png")
plt.close()
print("\nSaved chart: spend_by_category.png")

# 6. Chart 2 — Daily spend
plt.figure(figsize=(8, 5))
spend_by_day.plot(kind="bar", color="#2563eb")
plt.title("Spend per Day")
plt.ylabel("Spend (Rs)")
plt.xlabel("Date")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("spend_by_day.png")
plt.close()
print("Saved chart: spend_by_day.png")
print("\nDone — Day 2 complete.")
