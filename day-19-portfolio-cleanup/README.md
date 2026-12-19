# Day 19 — Portfolio Clean-up Day

Part of my 20-day Python + Data Analyst plan.

## Question
After 18 daily projects, is my portfolio actually easy to explore?
Can a recruiter open the main page and reach every project?

## What I did
- `audit_portfolio.py` — a small Python script that checks every
  Day 1–18 folder: does it exist, does it have a README, and is it
  linked from the main portfolio README?
- First run found **5 problems**: Days 12, 13, 15, 16 and 17 were
  live projects but had no link in the main README table, and the
  main page still said "Days 1–11 are live" with Days 14 and 18
  marked "Planned".
- Fixed the main README: Days 1–18 live, one row per project with
  its real verified result, showcase projects marked done.
- Second run: **18/18 folders checked, 0 problems.**

## Learning
Building projects is only half the work. If the main page does not
link to a project, a recruiter may never see it. A 30-line audit
script catches what my eyes missed.

Run: `python3 audit_portfolio.py` (plain Python, no libraries)

Tomorrow: Day 20 — End-to-End Customer Churn Analysis, the final
showcase project, then a summary post.
