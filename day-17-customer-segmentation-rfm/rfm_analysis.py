"""Day 17 - Customer Segmentation (RFM basics).

Groups sample customers by Recency (days since last order),
Frequency (number of orders) and Monetary (total spend), then
puts each customer into a simple, explainable segment.
Sample data only - not real customers.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv", parse_dates=["Date"])
snapshot = df["Date"].max() + pd.Timedelta(days=1)  # day after last order

rfm = df.groupby(["CustomerID", "Customer"]).agg(
    last_order=("Date", "max"),
    frequency=("OrderID", "count"),
    monetary=("Amount", "sum"),
).reset_index()
rfm["recency_days"] = (snapshot - rfm["last_order"]).dt.days

def segment(row):
    if row.frequency >= 4 and row.monetary >= 50000:
        return "Champions"
    if row.recency_days <= 60 and row.frequency >= 2:
        return "Loyal / Recent"
    if row.recency_days > 120:
        return "At Risk (inactive)"
    return "Regular"

rfm["segment"] = rfm.apply(segment, axis=1)
rfm = rfm.sort_values("monetary", ascending=False)

summary = rfm.groupby("segment").agg(
    customers=("CustomerID", "count"),
    revenue=("monetary", "sum"),
    avg_orders=("frequency", "mean"),
).reset_index().sort_values("revenue", ascending=False)
summary["revenue_share_%"] = (summary["revenue"] / summary["revenue"].sum() * 100).round(1)

# Cross-checks: RFM totals must match the raw data exactly.
assert rfm["monetary"].sum() == df["Amount"].sum()
assert rfm["frequency"].sum() == len(df)
print(f"Snapshot date: {snapshot.date()} (day after last sample order)")
print(f"Customers: {len(rfm)}  Orders: {len(df)}  Revenue: Rs {df['Amount'].sum():,}")
print(f"Cross-check difference: {rfm['monetary'].sum() - df['Amount'].sum()}")
print("\nSegment summary:")
print(summary.to_string(index=False))
print("\nTop 5 customers by spend:")
print(rfm.head(5)[["Customer", "recency_days", "frequency", "monetary", "segment"]].to_string(index=False))

rfm.to_csv("rfm_customers.csv", index=False)
summary.to_csv("segment_summary.csv", index=False)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
axes[0].bar(summary["segment"], summary["revenue"], color="#2563eb")
axes[0].set_title("Revenue by customer segment (sample data)")
axes[0].set_ylabel("Revenue (Rs)")
axes[0].tick_params(axis="x", rotation=20)
for x, v in enumerate(summary["revenue"]):
    axes[0].text(x, v, f"Rs {v:,}", ha="center", va="bottom", fontsize=9)
axes[1].scatter(rfm["recency_days"], rfm["monetary"], s=rfm["frequency"] * 35, alpha=0.7, color="#059669")
axes[1].set_title("Recency vs spend (bubble = order count)")
axes[1].set_xlabel("Days since last order")
axes[1].set_ylabel("Total spend (Rs)")
plt.tight_layout()
plt.savefig("rfm_segments.png", dpi=200)
plt.savefig("linkedin/linkedin-day17-chart.png", dpi=200)

# Simple cover image for LinkedIn
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.axis("off")
ax.set_facecolor("#0f2a5c"); fig.patch.set_facecolor("#0f2a5c")
champ = summary.iloc[0]
ax.text(0.5, 0.78, "Day 17 — Customer Segmentation (RFM)", ha="center", color="white", fontsize=22, weight="bold")
ax.text(0.5, 0.58, f"{len(rfm)} sample customers  •  Rs {df['Amount'].sum():,} revenue", ha="center", color="#bfdbfe", fontsize=15)
ax.text(0.5, 0.42, f"Top segment: {champ['segment']} — Rs {int(champ['revenue']):,} ({champ['revenue_share_%']}%)", ha="center", color="white", fontsize=15)
ax.text(0.5, 0.22, "Python • Pandas • RFM basics  |  Sample data, cross-check = 0", ha="center", color="#bfdbfe", fontsize=13)
plt.savefig("linkedin/linkedin-day17-cover.png", dpi=200, facecolor=fig.get_facecolor())
print("\nSaved: rfm_customers.csv, segment_summary.csv, rfm_segments.png, linkedin images")
