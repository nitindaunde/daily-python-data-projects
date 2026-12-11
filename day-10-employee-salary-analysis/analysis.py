"""
Day 10 — Employee Salary Analysis (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science, fresher.

What this does:
1. Loads employees.csv — 25 raw rows of sample employee salary data
   (24 employees + 1 duplicate, 1 missing salary). Sample data created
   for practice, not a real company.
2. Cleans it: drops the duplicate EmployeeID, fills the missing salary
   with the median salary — same cleaning rule as Days 1, 5 and 9.
3. Answers the plan questions: salary by department and by role,
   average / median / range, and salary vs experience.
4. Saves 2 charts: avg_salary_by_department.png, salary_vs_experience.png.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")
print(f"Loaded {len(df)} raw employee rows")

# --- Clean ---
n_dupes = df.duplicated(subset=["EmployeeID"]).sum()
df = df.drop_duplicates(subset=["EmployeeID"])
print(f"Removed {n_dupes} duplicate employee(s)")

n_missing = df["MonthlySalary"].isna().sum()
median_salary = df["MonthlySalary"].median()
df["MonthlySalary"] = df["MonthlySalary"].fillna(median_salary)
print(f"Filled {n_missing} missing salary value(s) with median Rs {median_salary:,.0f}")
print(f"Clean employees: {len(df)}")

# --- Overall ---
print(f"\nAverage monthly salary: Rs {df['MonthlySalary'].mean():,.0f}")
print(f"Median monthly salary: Rs {df['MonthlySalary'].median():,.0f}")
print(f"Salary range: Rs {df['MonthlySalary'].min():,.0f} - Rs {df['MonthlySalary'].max():,.0f}")
print(f"Total monthly salary cost: Rs {df['MonthlySalary'].sum():,.0f}")

# --- By department ---
by_dept = df.groupby("Department").agg(
    employees=("EmployeeID", "count"),
    avg_salary=("MonthlySalary", "mean"),
    median_salary=("MonthlySalary", "median"),
    total_cost=("MonthlySalary", "sum"),
).reset_index().sort_values("avg_salary", ascending=False)
print("\nSalary by department:")
print(by_dept.to_string(index=False))
top = by_dept.iloc[0]
print(f"Highest average salary: {top['Department']} — Rs {top['avg_salary']:,.0f}/month")

# --- By role (roles with 2+ employees) ---
by_role = df.groupby("Role").agg(
    employees=("EmployeeID", "count"),
    avg_salary=("MonthlySalary", "mean"),
).reset_index()
by_role = by_role[by_role["employees"] >= 2].sort_values("avg_salary", ascending=False)
print("\nAverage salary by role (2+ employees):")
print(by_role.to_string(index=False))

# --- Experience bands ---
def band(years):
    if years == 0:
        return "Fresher (0 yr)"
    if years <= 2:
        return "1-2 years"
    if years <= 4:
        return "3-4 years"
    return "5+ years"

df["ExperienceBand"] = df["ExperienceYears"].apply(band)
order = ["Fresher (0 yr)", "1-2 years", "3-4 years", "5+ years"]
by_exp = df.groupby("ExperienceBand").agg(
    employees=("EmployeeID", "count"),
    avg_salary=("MonthlySalary", "mean"),
).reindex(order).reset_index()
print("\nAverage salary by experience:")
print(by_exp.to_string(index=False))

# --- Charts ---
plt.figure(figsize=(8, 5))
plt.bar(by_dept["Department"], by_dept["avg_salary"], color="#2563eb")
plt.title("Average Monthly Salary by Department")
plt.ylabel("Rs per month")
plt.tight_layout()
plt.savefig("avg_salary_by_department.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.scatter(df["ExperienceYears"], df["MonthlySalary"], color="#16a34a")
plt.title("Monthly Salary vs Experience")
plt.xlabel("Experience (years)")
plt.ylabel("Rs per month")
plt.tight_layout()
plt.savefig("salary_vs_experience.png", dpi=150)
plt.close()

print("\nCharts saved: avg_salary_by_department.png, salary_vs_experience.png")
