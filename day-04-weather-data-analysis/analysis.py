"""
Day 4 — Weather Data Analysis (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science — fresher.

What this does:
1. Loads daily weather data from a CSV (31 rows, Sep-Nov 2026,
   with 1 missing Temperature on purpose and 1 duplicate row).
2. Cleans it: fills the missing temperature with the median,
   removes the duplicate row.
3. Calculates average temperature by month, hottest/coldest
   month and day, average humidity and total rainfall by month.
4. Saves 2 charts as PNGs: daily temperature line chart,
   average temperature by month (bar).
5. Prints a short summary.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv("weather.csv", parse_dates=["Date"])
print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 2. Clean: fill the missing Temperature with the median, drop exact duplicates
median_temp = df["Temperature_C"].median()
df["Temperature_C"] = df["Temperature_C"].fillna(median_temp)
before = len(df)
df = df.drop_duplicates()
print(f"\nFilled 1 missing Temperature with the median ({median_temp:.1f} C).")
print(f"Removed {before - len(df)} duplicate row(s).")
print(f"Days after cleaning: {len(df)}")

# 3. Month column + monthly averages
df["Month"] = df["Date"].dt.strftime("%b %Y")
month_order = ["Sep 2026", "Oct 2026", "Nov 2026"]
monthly = df.groupby("Month")["Temperature_C"].mean().round(1).reindex(month_order)
print("\nAverage temperature by month (C):")
print(monthly)
print(f"\nHottest month: {monthly.idxmax()} ({monthly.max():.1f} C)")
print(f"Coldest month: {monthly.idxmin()} ({monthly.min():.1f} C)")
print(f"Temperature fell {monthly.iloc[0] - monthly.iloc[-1]:.1f} C from Sep to Nov")

hottest_day = df.loc[df["Temperature_C"].idxmax()]
coldest_day = df.loc[df["Temperature_C"].idxmin()]
print(f"\nHottest day: {hottest_day['Date'].date()} — {hottest_day['Temperature_C']:.1f} C")
print(f"Coldest day: {coldest_day['Date'].date()} — {coldest_day['Temperature_C']:.1f} C")
print(f"Overall average temperature: {df['Temperature_C'].mean():.1f} C")
print(f"Average humidity: {df['Humidity_%'].mean():.1f}%")

# 4. Rainfall by month + rainy days
rain = df.groupby("Month")["Rainfall_mm"].sum().round(1).reindex(month_order)
print("\nTotal rainfall by month (mm):")
print(rain)
print(f"Total rainfall (Sep-Nov): {df['Rainfall_mm'].sum():.1f} mm")
print(f"Rainy days: {(df['Rainfall_mm'] > 0).sum()} out of {len(df)}")
print("Days by condition:")
print(df["Condition"].value_counts().to_string())

# 5. Chart 1 — Daily temperature line chart
df_sorted = df.sort_values("Date")
plt.figure(figsize=(9, 5))
plt.plot(df_sorted["Date"], df_sorted["Temperature_C"], marker="o", color="#2563eb")
plt.title("Daily Temperature — Aurangabad (Sep–Nov 2026)")
plt.ylabel("Temperature (C)")
plt.xlabel("Date")
plt.xticks(rotation=25, ha="right")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("daily_temperature.png")
plt.close()
print("\nSaved chart: daily_temperature.png")

# 6. Chart 2 — Average temperature by month
plt.figure(figsize=(8, 5))
monthly.plot(
    kind="bar",
    color=["#dc2626", "#f59e0b", "#2563eb"],
)
plt.title("Average Temperature by Month")
plt.ylabel("Average temperature (C)")
plt.xlabel("Month")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("avg_temp_by_month.png")
plt.close()
print("Saved chart: avg_temp_by_month.png")
print("\nDone — Day 4 complete.")
