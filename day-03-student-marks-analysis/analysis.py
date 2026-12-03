"""
Day 3 — Student Marks Analysis (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science — fresher.

What this does:
1. Loads student marks from a CSV (21 rows, with 1 missing Computer
   mark on purpose and 1 duplicate row on purpose).
2. Cleans it: fills the missing mark with the median, removes
   the duplicate row.
3. Calculates average marks per student, the class topper,
   and subject-wise averages.
4. Saves 2 charts as PNGs: average marks by subject,
   top 5 students by average.
5. Prints a short summary.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

SUBJECTS = ["Maths", "Science", "English", "Computer", "History"]

# 1. Load the data
df = pd.read_csv("marks.csv")
print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 2. Clean: fill the missing Computer mark with the median, drop exact duplicates
median_computer = df["Computer"].median()
df["Computer"] = df["Computer"].fillna(median_computer)
before = len(df)
df = df.drop_duplicates()
print(f"\nFilled 1 missing Computer mark with the median ({median_computer:,.0f}).")
print(f"Removed {before - len(df)} duplicate row(s).")
print(f"Students after cleaning: {len(df)}")

# 3. Average per student + topper
df["Average"] = df[SUBJECTS].mean(axis=1).round(1)
df["Total"] = df[SUBJECTS].sum(axis=1)
topper = df.loc[df["Average"].idxmax()]
print("\nTop 5 students by average:")
print(df.sort_values("Average", ascending=False)[["Student", "Average", "Total"]].head(5).to_string(index=False))
print(f"\nTopper: {topper['Student']} — average {topper['Average']:.1f}, total {int(topper['Total'])}/500")

# 4. Subject-wise averages
subject_avg = df[SUBJECTS].mean().round(1).sort_values(ascending=False)
print("\nAverage marks by subject:")
print(subject_avg)
print(f"\nHighest-scoring subject: {subject_avg.index[0]} ({subject_avg.iloc[0]:.1f})")
print(f"Lowest-scoring subject: {subject_avg.index[-1]} ({subject_avg.iloc[-1]:.1f})")
class_avg = df["Average"].mean()
print(f"\nClass average: {class_avg:.1f}")
print(f"Students with average 80 or more: {(df['Average'] >= 80).sum()} out of {len(df)}")

# 5. Chart 1 — Average marks by subject
plt.figure(figsize=(8, 5))
subject_avg.plot(
    kind="bar",
    color=["#2563eb", "#16a34a", "#f59e0b", "#dc2626", "#7c3aed"],
)
plt.title("Average Marks by Subject")
plt.ylabel("Average marks (out of 100)")
plt.xlabel("Subject")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("avg_by_subject.png")
plt.close()
print("\nSaved chart: avg_by_subject.png")

# 6. Chart 2 — Top 5 students by average
top5 = df.sort_values("Average", ascending=False).head(5)
plt.figure(figsize=(8, 5))
plt.bar(top5["Student"], top5["Average"], color="#2563eb")
plt.title("Top 5 Students by Average Marks")
plt.ylabel("Average marks (out of 100)")
plt.xlabel("Student")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("top5_students.png")
plt.close()
print("Saved chart: top5_students.png")
print("\nDone — Day 3 complete.")
