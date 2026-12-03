# Day 3 — Student Marks Analysis

**20-day Python + Data Analyst plan — Day 3 of 20**

## What I did

I analysed a student marks file (`marks.csv`, 21 rows: Student, Maths, Science, English, Computer, History) with Python and Pandas — the same cleaning habit as Days 1 and 2, on a new kind of data.

Steps:
1. Loaded the CSV with Pandas.
2. Found 1 missing Computer mark (Karan) and filled it with the median Computer mark, 83 — so no student is lost.
3. Removed 1 duplicate row (Aarav, entered twice).
4. Calculated **average marks per student** and **subject-wise averages** using `groupby`-style aggregation and `mean`.
5. Made 2 charts with Matplotlib and saved them as PNGs.

## Results

| Finding | Value |
|---|---|
| Students after cleaning | 20 |
| Class average | 75.9 |
| Topper | Kabir — average 91.8, total 459/500 |
| Top 5 | Kabir 91.8 · Ananya 87.8 · Pooja 87.6 · Priya 87.0 · Kavya 86.0 |
| Highest-scoring subject | Computer — 79.0 |
| Lowest-scoring subject | History — 70.7 |
| Students with average 80+ | 9 out of 20 |

Average marks by subject: Computer 79.0 · Maths 77.4 · Science 76.6 · English 75.8 · History 70.7.

## Skills used

- Python, Pandas — `read_csv`, `isnull`, `fillna`, `drop_duplicates`, `mean`, `sort_values`, `idxmax`
- Data cleaning — handling missing values, removing duplicates
- Matplotlib — bar charts, saving charts as PNG

## Files

- `marks.csv` — the raw marks data (21 rows)
- `analysis.py` — the full cleaning + analysis script (run it with `python3 analysis.py`)
- `avg_by_subject.png` — chart: average marks by subject
- `top5_students.png` — chart: top 5 students by average

## How to run

```bash
pip install pandas matplotlib
python3 analysis.py
```

## What I learned

Averages turn a table of marks into a story fast — one topper, one weak subject (History at 70.7), and 9 out of 20 students at 80 or more. The same cleaning steps from Days 1 and 2 worked again on a completely different dataset.
