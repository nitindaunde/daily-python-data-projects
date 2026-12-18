# Day 18 — Simple Prediction with Machine Learning (basics)

Part of my 20-day Python + Data Analyst plan.

## Question
If we spend more on ads in a week, can we roughly predict that
week's sales? This is my first small prediction model: one input
(ad spend), one output (sales), one straight line.

## Data
Sample data, created for practice (not a real business): 24 weeks
of ad spend (Rs 5,000–30,000) and sales, in `ad_sales_data.csv`.
18 weeks train the model, the last 6 weeks are kept aside and used
only to test it on data it never saw.

## What I built
- `prediction.py` — fits a Linear Regression line with the classic
  least-squares formula written in plain Python (slope and intercept
  from means), predicts every week, and saves the results and chart.
  Writing the formula myself first, before using a library, so I
  understand what the model is actually doing.
- `prediction_results.csv` — actual vs predicted, with the error,
  for train and test weeks
- `prediction_chart.png` — train points, test points, prediction line

## Findings (verified by the script's cross-check)
- Fitted line: **Sales = Rs 44,924 + 3.08 x Ad Spend**
  (in this sample, every extra Rs 1,000 of ads goes with roughly
  Rs 3,080 more sales — correlation in sample data, not proof that
  ads alone cause the sales)
- Train weeks: average error (MAE) Rs 6,217, R2 0.87
- **Test weeks (unseen): average error Rs 5,790, R2 0.90**
- Example: Rs 20,000 ad spend -> predicted sales about Rs 1,06,531
- Honest limit: this sample pattern is clean. Real sales also move
  with price, season, stock and competitors, so a real model would
  need those inputs and would usually be less accurate.
- Cross-check: my hand-written slope/intercept vs NumPy `polyfit`
  difference = 0

Run: `python3 prediction.py` (needs pandas + numpy + matplotlib)

Tomorrow: Day 19 — Portfolio Clean-up Day.
