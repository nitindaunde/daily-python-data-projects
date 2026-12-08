"""Day 8 — SQL Basics with Python (sqlite3)
Nitin Daunde — 20-day Python + Data Analyst plan.
Same sales data as Day 1 / Day 5 (20 orders). Load it into SQLite,
answer the same questions with SQL, and check SQL == Python.
Phone-only: paste this into Google Colab and run it — no install needed.
"""
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CSV = "sales_data.csv"
DB = "sales.db"

# 1. Load + clean (same as Day 1/5: 1 missing Sales -> median Rs 14,500)
df = pd.read_csv(CSV)
df["Sales"] = df["Sales"].fillna(14500)
print(f"Orders: {len(df)}  |  Total sales: Rs {df['Sales'].sum():,.0f}  |  Units: {df['Quantity'].sum()}")

# 2. Put it in SQLite — one table, no server needed
conn = sqlite3.connect(DB)
df.to_sql("sales", conn, if_exists="replace", index=False)

def q(sql):
    out = pd.read_sql_query(sql, conn)
    print("\n--", sql.strip().replace("\n", " "))
    print(out.to_string(index=False))
    return out

# Q1: total sales + total units + average order value
q("SELECT COUNT(*) AS orders, SUM(Sales) AS total_sales, SUM(Quantity) AS total_units, ROUND(AVG(Sales), 2) AS avg_sale FROM sales;")
# Q2: sales by region (the Day 1 question, now in SQL)
by_region = q("SELECT Region, COUNT(*) AS orders, SUM(Sales) AS total_sales FROM sales GROUP BY Region ORDER BY total_sales DESC;")
# Q3: sales by product
by_product = q("SELECT Product, COUNT(*) AS orders, SUM(Sales) AS total_sales FROM sales GROUP BY Product ORDER BY total_sales DESC;")
# Q4: WHERE — only West region
q("SELECT COUNT(*) AS west_orders, SUM(Sales) AS west_sales FROM sales WHERE Region = 'West';")
# Q5: WHERE + AND — big Laptop orders
q("SELECT Date, Product, Region, Sales FROM sales WHERE Product = 'Laptop' AND Sales > 46000 ORDER BY Sales DESC;")
# Q6: HAVING — regions with total sales over Rs 70,000
q("SELECT Region, SUM(Sales) AS total_sales FROM sales GROUP BY Region HAVING SUM(Sales) > 70000 ORDER BY total_sales DESC;")
# Q7: top 3 biggest single orders
q("SELECT Date, Product, Region, Sales FROM sales ORDER BY Sales DESC LIMIT 3;")

# 3. Check: SQL total == Python total (must be 0 difference, like Day 5)
sql_total = pd.read_sql_query("SELECT SUM(Sales) AS t FROM sales;", conn)["t"][0]
py_total = df["Sales"].sum()
print(f"\nCHECK — SQL total Rs {sql_total:,.0f} vs Python total Rs {py_total:,.0f} — difference Rs {sql_total - py_total:,.0f}")

# 4. Chart from the SQL result (not from pandas groupby)
plt.figure(figsize=(8, 4.5))
plt.bar(by_region["Region"], by_region["total_sales"], color="#2563eb")
plt.title("Total Sales by Region — from a SQL GROUP BY query")
plt.ylabel("Sales (Rs)")
for i, v in enumerate(by_region["total_sales"]):
    plt.text(i, v + 2000, f"Rs {v:,.0f}", ha="center", fontsize=9)
plt.tight_layout()
plt.savefig("sales_by_region_sql.png", dpi=150)
print("Saved sales_by_region_sql.png")
conn.close()
print("Done — Day 8. SQL answered every Day 1 question, same numbers.")
