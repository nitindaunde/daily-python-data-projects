# Day 20 — Customer Churn Analysis (End-to-End)

Part of my 20-day Python + Data Analyst plan. This is the final day
and the showcase project: clean, analyse, chart, and explain.

## Question
Which customers are most likely to leave (churn), and what should
the business watch first?

## Data
Sample data, created for practice (not a real business): 300
customers in `churn_data.csv` — tenure, contract type, monthly
charges, support tickets, and whether they churned.

## What I built
- `churn_analysis.py` — full pipeline: checks the data (unique IDs,
  no missing values), calculates churn rate by contract, tenure and
  support tickets, builds a simple transparent risk score, and saves
  the results and chart.
- `churn_results.csv` — churn rate for every segment
- `churn_chart.png` — churn by contract and by tenure

## Findings (verified by the script's cross-check)
- Overall churn: **98 of 300 customers (32.7%)**
- **Month-to-month contract: 44.1% churn**, vs One year 21.9% and
  Two year 22.0% — contract type is the biggest signal here
- **First 6 months: 46.1% churn**, vs 21.4% for 25+ months —
  new customers need the most attention
- More support tickets, more churn: 29.1% with 0 tickets,
  rising to 46.2% with 4 tickets
- Monthly charges were almost the same for churned (Rs 884) and
  stayed (Rs 896) customers — price alone does not explain churn
  in this sample
- Simple risk score (month-to-month + new + many tickets):
  high-risk customers churned at **51.0%**, low-risk at **15.0%**
- Cross-check: every segment adds back to 300 customers and
  98 churned, difference = 0

## What I would tell the business
1. Focus retention offers on month-to-month customers in their
   first 6 months — that is where churn is highest.
2. Treat repeated support tickets as an early warning, not just
   a support cost.
3. Do not start with a price cut — charges did not separate
   churned from stayed customers in this data.

Honest limit: this is sample data with a built-in pattern, so the
exact percentages will not match a real business. The method —
segment, compare, cross-check — is the real skill.

Run: `python3 churn_analysis.py` (needs pandas + matplotlib)

20 days complete. Next: summary post with all 20 project links.
