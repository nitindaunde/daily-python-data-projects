"""Day 14 - Week 2 big project: E-commerce SQL + Python Analysis.

Three sample tables (orders, products, customers) are loaded into SQLite.
Every question is answered with a SQL JOIN, then cross-checked with Pandas.
Sample data, created for practice - not real customer data.
"""
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

orders = pd.read_csv("orders.csv", parse_dates=["Date"])
products = pd.read_csv("products.csv")
customers = pd.read_csv("customers.csv")

con = sqlite3.connect("ecommerce.db")
orders.to_sql("orders", con, if_exists="replace", index=False)
products.to_sql("products", con, if_exists="replace", index=False)
customers.to_sql("customers", con, if_exists="replace", index=False)

def q(sql):
    return pd.read_sql(sql, con)

total = q("SELECT COUNT(*) AS orders, SUM(Quantity) AS units, "
          "SUM(Amount) AS revenue, ROUND(AVG(Amount)) AS avg_order FROM orders")
print(total.to_string(index=False))

by_month = q("""
    SELECT strftime('%Y-%m', Date) AS month, COUNT(*) AS orders,
           SUM(Amount) AS revenue
    FROM orders GROUP BY month ORDER BY month""")
print("\nRevenue by month (SQL):\n", by_month.to_string(index=False))

by_category = q("""
    SELECT p.Category, COUNT(*) AS orders, SUM(o.Quantity) AS units,
           SUM(o.Amount) AS revenue
    FROM orders o JOIN products p ON o.ProductID = p.ProductID
    GROUP BY p.Category ORDER BY revenue DESC""")
print("\nRevenue by category (SQL JOIN):\n", by_category.to_string(index=False))

by_segment = q("""
    SELECT c.Segment, COUNT(DISTINCT c.CustomerID) AS customers,
           COUNT(*) AS orders, SUM(o.Amount) AS revenue
    FROM orders o JOIN customers c ON o.CustomerID = c.CustomerID
    GROUP BY c.Segment ORDER BY revenue DESC""")
print("\nRevenue by customer segment (SQL JOIN):\n", by_segment.to_string(index=False))

top_products = q("""
    SELECT p.Product, SUM(o.Quantity) AS units, SUM(o.Amount) AS revenue
    FROM orders o JOIN products p ON o.ProductID = p.ProductID
    GROUP BY p.Product ORDER BY revenue DESC LIMIT 5""")
print("\nTop 5 products by revenue (SQL JOIN):\n", top_products.to_string(index=False))

repeat = q("""
    SELECT c.Customer, c.Segment, COUNT(*) AS orders, SUM(o.Amount) AS spent
    FROM orders o JOIN customers c ON o.CustomerID = c.CustomerID
    GROUP BY c.Customer HAVING COUNT(*) >= 3 ORDER BY spent DESC""")
print("\nRepeat customers, 3+ orders (SQL JOIN + HAVING):\n",
      repeat.to_string(index=False))

# Cross-check: SQL total vs Pandas total must match exactly.
sql_total = int(total["revenue"][0])
pandas_total = int(orders["Amount"].sum())
print(f"\nCHECK: SQL revenue Rs {sql_total:,} vs Pandas Rs {pandas_total:,} "
      f"- difference Rs {sql_total - pandas_total:,}")
assert sql_total == pandas_total

plt.figure(figsize=(8, 4.5))
plt.bar(by_month["month"], by_month["revenue"], color="#2563eb")
plt.title("Revenue by month (sample data)")
plt.ylabel("Revenue (Rs)"); plt.xticks(rotation=30); plt.tight_layout()
plt.savefig("revenue_by_month.png", dpi=150); plt.close()

plt.figure(figsize=(8, 4.5))
plt.barh(by_category["Category"][::-1], by_category["revenue"][::-1],
         color="#16a34a")
plt.title("Revenue by category (sample data)")
plt.xlabel("Revenue (Rs)"); plt.tight_layout()
plt.savefig("revenue_by_category.png", dpi=150); plt.close()
print("Saved revenue_by_month.png, revenue_by_category.png, ecommerce.db")
