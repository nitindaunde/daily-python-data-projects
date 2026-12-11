# Day 10 — Employee Salary Analysis

Part of my 20-day Python + Data Analyst plan — one small project every day.

## Question
How does salary differ by department, role and experience?

## Data
`employees.csv` — sample data created for practice (not a real company):
25 raw rows = 24 employees across Data, Engineering, Sales, HR and
Marketing, plus 1 duplicate row and 1 missing salary.

## Cleaning
- Removed 1 duplicate EmployeeID
- Filled 1 missing salary with the median, Rs 45,000 (same rule as Days 1, 5, 9)
- Clean data: 24 employees

## Findings
- Average monthly salary Rs 54,875; median Rs 45,000 — the average is
  pulled up by a few senior salaries (range Rs 28,000–Rs 1,30,000)
- Engineering has the highest average salary: Rs 72,000/month,
  then Data at Rs 52,400; HR is lowest at Rs 47,500
- Total monthly salary cost: Rs 13,17,000
- Experience matters most: freshers average Rs 37,000/month,
  1–2 years Rs 39,900, 3–4 years Rs 61,000, 5+ years Rs 93,000
- Among roles with 2+ employees, Software Engineer averages highest
  (Rs 63,333); Data Analyst averages Rs 35,667 in this sample

## Files
- `analysis.py` — cleaning + analysis + charts
- `employees.csv` — sample data
- `avg_salary_by_department.png`, `salary_vs_experience.png` — charts

Run: `python3 analysis.py` (needs pandas + matplotlib)

Tomorrow: Day 11 — IPL / Cricket Data Analysis.
