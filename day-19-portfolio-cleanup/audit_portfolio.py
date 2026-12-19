"""Day 19 portfolio audit: every day folder 1-18 has a README, and
the root README links to each one. Prints a simple pass/fail report."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
root_readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
folders = sorted(d for d in os.listdir(ROOT) if re.match(r"day-\d\d-", d))
rows, problems = [], []
for day in range(1, 19):
    match = [f for f in folders if f.startswith(f"day-{day:02d}-")]
    if not match:
        problems.append(f"Day {day}: folder missing"); continue
    folder = match[0]
    has_readme = os.path.exists(os.path.join(ROOT, folder, "README.md"))
    linked = f"({folder})" in root_readme
    files = len([f for f in os.listdir(os.path.join(ROOT, folder)) if os.path.isfile(os.path.join(ROOT, folder, f))])
    rows.append((day, folder, has_readme, linked, files))
    if not has_readme: problems.append(f"Day {day}: README missing")
    if not linked: problems.append(f"Day {day}: not linked in root README")
for day, folder, has_readme, linked, files in rows:
    print(f"Day {day:2d}  {folder:45s} README={'yes' if has_readme else 'NO'}  linked={'yes' if linked else 'NO'}  files={files}")
print(f"\nDays checked: {len(rows)}/18 | Problems: {len(problems)}")
for p in problems: print(" -", p)
sys.exit(1 if problems else 0)
