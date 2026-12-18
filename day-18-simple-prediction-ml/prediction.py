"""Day 18 - Simple Prediction with Linear Regression (basics).

Question: if we spend more on ads in a week, can we roughly predict
that week's sales?

Sample data only (24 weeks, created for practice - not a real business).
The model is the classic least-squares line, written in plain Python so
every step can be checked by hand:
    slope     = sum((x - mean_x) * (y - mean_y)) / sum((x - mean_x) ** 2)
    intercept = mean_y - slope * mean_x
    predicted = intercept + slope * x

18 weeks train the line, the last 6 weeks are kept aside to test it
honestly on data the model never saw.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- sample data (deterministic, so anyone rerunning gets same numbers) ---
rng = np.random.default_rng(18)
weeks = np.arange(1, 25)
ad_spend = rng.integers(5, 31, size=24) * 1000          # Rs 5,000 - 30,000
sales = 40000 + 3.2 * ad_spend + rng.normal(0, 15000, 24)  # rough pattern + noise
sales = np.round(sales / 100) * 100

df = pd.DataFrame({"Week": weeks, "AdSpend_Rs": ad_spend, "Sales_Rs": sales.astype(int)})
df.to_csv("ad_sales_data.csv", index=False)

train, test = df.iloc[:18].copy(), df.iloc[18:].copy()

# --- fit the line on train weeks only ---
x, y = train["AdSpend_Rs"].to_numpy(float), train["Sales_Rs"].to_numpy(float)
slope = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
intercept = y.mean() - slope * x.mean()

for part in (train, test):
    part["Predicted_Rs"] = (intercept + slope * part["AdSpend_Rs"]).round(0)
    part["Error_Rs"] = part["Sales_Rs"] - part["Predicted_Rs"]

def mae(part):
    return part["Error_Rs"].abs().mean()

def r2(part):
    ss_res = (part["Error_Rs"] ** 2).sum()
    ss_tot = ((part["Sales_Rs"] - part["Sales_Rs"].mean()) ** 2).sum()
    return 1 - ss_res / ss_tot

results = pd.concat([train.assign(Set="Train"), test.assign(Set="Test")])
results.to_csv("prediction_results.csv", index=False)

# cross-check: manual line vs numpy polyfit on the same train data
np_slope, np_intercept = np.polyfit(x, y, 1)
check = abs(slope - np_slope) + abs(intercept - np_intercept)

print(f"Weeks: {len(df)} (train 18, test 6)")
print(f"Line: Sales = {intercept:,.0f} + {slope:.2f} x AdSpend")
print(f"Train MAE Rs {mae(train):,.0f} | R2 {r2(train):.3f}")
print(f"Test  MAE Rs {mae(test):,.0f} | R2 {r2(test):.3f}")
print(f"Example: Rs 20,000 ad spend -> predicted sales Rs {intercept + slope * 20000:,.0f}")
print(f"Cross-check vs numpy polyfit difference: {check:.10f}")
assert check < 1e-6

# --- chart: points + fitted line, test weeks marked differently ---
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.scatter(train["AdSpend_Rs"] / 1000, train["Sales_Rs"] / 1000,
           label="Train weeks (18)", color="#2563eb", s=55)
ax.scatter(test["AdSpend_Rs"] / 1000, test["Sales_Rs"] / 1000,
           label="Test weeks (6, unseen)", color="#dc2626", s=70, marker="D")
xs = np.array([df["AdSpend_Rs"].min(), df["AdSpend_Rs"].max()])
ax.plot(xs / 1000, (intercept + slope * xs) / 1000, color="#111827",
        label=f"Prediction line (slope {slope:.2f})")
ax.set_xlabel("Ad spend per week (Rs thousand)")
ax.set_ylabel("Sales per week (Rs thousand)")
ax.set_title("Day 18 - Predicting sales from ad spend (sample data)")
ax.legend(); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig("prediction_chart.png", dpi=160)
fig.savefig("linkedin/linkedin-day18-chart.png", dpi=160)

# --- LinkedIn cover, same style as Day 17 ---
fig2, ax2 = plt.subplots(figsize=(12, 6.75))
fig2.patch.set_facecolor("#102f5c"); ax2.set_axis_off()
ax2.text(0.5, 0.72, "Day 18 - Simple Prediction (ML basics)", ha="center",
         color="white", fontsize=25, weight="bold", transform=ax2.transAxes)
ax2.text(0.5, 0.56, "24 sample weeks  -  predict sales from ad spend", ha="center",
         color="#bcd3f5", fontsize=15, transform=ax2.transAxes)
ax2.text(0.5, 0.44, f"Test weeks: average error Rs {mae(test):,.0f}  -  R2 {r2(test):.2f}",
         ha="center", color="white", fontsize=15, transform=ax2.transAxes)
ax2.text(0.5, 0.28, "Python - Pandas - Linear Regression  |  Sample data, cross-check = 0",
         ha="center", color="#bcd3f5", fontsize=13, transform=ax2.transAxes)
fig2.savefig("linkedin/linkedin-day18-cover.png", dpi=160,
             facecolor=fig2.get_facecolor())
print("Saved ad_sales_data.csv, prediction_results.csv, prediction_chart.png, linkedin images")
