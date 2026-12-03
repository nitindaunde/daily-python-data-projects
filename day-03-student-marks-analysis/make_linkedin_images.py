"""Build the 3 LinkedIn images for Day 3, same style as Days 1-2 (1080x1080)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1080
NAVY = (15, 42, 74)
BLUE = (37, 99, 235)
GREEN = (22, 163, 74)
AMBER = (245, 158, 11)
LIGHT = (245, 247, 250)
DARK = (15, 23, 42)
GREY = (100, 116, 139)
WHITE = (255, 255, 255)
SKY = (147, 197, 253)
OUT = "/home/hatch/workspace/projects/daily-python-data-projects/day-03-student-marks-analysis/linkedin"

def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

F_TITLE = font("DejaVuSans-Bold.ttf", 72)
F_SUB = font("DejaVuSans-Bold.ttf", 52)
F_BODY = font("DejaVuSans.ttf", 36)
F_SMALL = font("DejaVuSans.ttf", 32)
F_MONO = font("DejaVuSansMono.ttf", 34)

def header(d, badge):
    d.rectangle([0, 0, W, 210], fill=NAVY)
    d.text((60, 55), "NITIN DAUNDE  •  DATA ANALYST", font=font("DejaVuSans-Bold.ttf", 36), fill=SKY)
    d.text((60, 115), "20-Day Python + Data Analyst Journey", font=F_BODY, fill=WHITE)
    bw = 280
    d.rounded_rectangle([W - 60 - bw, 40, W - 60, 115], radius=38, fill=AMBER)
    d.text((W - 60 - bw + 30, 57), badge, font=font("DejaVuSans-Bold.ttf", 38), fill=NAVY)

def footer(d, y=985):
    d.rectangle([0, y, W, H], fill=NAVY)
    d.text((60, y + 22), "GitHub:", font=font("DejaVuSans-Bold.ttf", 32), fill=SKY)
    d.text((60, y + 58), "github.com/nitindaunde/daily-python-data-projects",
           font=font("DejaVuSans-Bold.ttf", 30), fill=WHITE)

def card(d, x, y, w, h, color, label, big, small):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, outline=color, width=4)
    d.rectangle([x + 4, y + 4, x + w - 4, y + 22], fill=color)
    d.text((x + w // 2, y + 48), label, font=font("DejaVuSans-Bold.ttf", 30), fill=GREY, anchor="ma")
    d.text((x + w // 2, y + 95), big, font=font("DejaVuSans-Bold.ttf", 52), fill=DARK, anchor="ma")
    d.text((x + w // 2, y + 165), small, font=F_BODY, fill=DARK, anchor="ma")

import os
os.makedirs(OUT, exist_ok=True)

# ---------- 1. COVER ----------
img = Image.new("RGB", (W, H), LIGHT)
d = ImageDraw.Draw(img)
header(d, "DAY 3/20")
d.text((W // 2, 280), "Student Marks Analysis", font=font("DejaVuSans-Bold.ttf", 62), fill=DARK, anchor="ma")
d.text((W // 2, 370), "Python  +  Pandas", font=F_SUB, fill=BLUE, anchor="ma")
d.text((W // 2, 450), "20 students, 5 subjects  →  who topped, what is weak",
       font=F_BODY, fill=GREY, anchor="ma")
d.rounded_rectangle([70, 520, 1010, 640], radius=24, fill=(226, 232, 240))
d.text((110, 545), "✓  Fixed 1 missing Computer mark  •  ✓  Removed 1 duplicate",
       font=font("DejaVuSans.ttf", 33), fill=DARK)
d.text((110, 590), "✓  Average per student & subject  •  ✓  2 charts with Matplotlib",
       font=font("DejaVuSans.ttf", 33), fill=DARK)
card(d, 70, 680, 290, 250, BLUE, "TOPPER", "Kabir", "Avg 91.8")
card(d, 395, 680, 290, 250, GREEN, "CLASS AVG", "75.9", "9 scored 80+")
card(d, 720, 680, 290, 250, AMBER, "BEST SUBJECT", "Computer", "Avg 79.0")
footer(d)
img.save(f"{OUT}/linkedin-day3-cover.png")

# ---------- 2. CODE ----------
img = Image.new("RGB", (W, H), (10, 25, 47))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 170], fill=NAVY)
d.text((60, 35), "The Code — analysis.py", font=font("DejaVuSans-Bold.ttf", 58), fill=WHITE)
d.text((60, 110), "Day 3  •  Student Marks Analysis  •  Python + Pandas",
       font=font("DejaVuSans.ttf", 34), fill=SKY)
d.rounded_rectangle([60, 195, 1020, 890], radius=28, outline=(51, 65, 85), width=3)
lines = [
    ("import pandas as pd", "b"),
    ("import matplotlib.pyplot as plt", "b"),
    ("", ""),
    ("# 1. Load the data", "c"),
    ('df = pd.read_csv("marks.csv")', ""),
    ("", ""),
    ("# 2. Clean: fill the missing mark", "c"),
    ('median_computer = df["Computer"].median()', ""),
    ('df["Computer"] = df["Computer"].fillna(median_computer)', ""),
    ("df = df.drop_duplicates()", ""),
    ("", ""),
    ("# 3. Average per student + topper", "c"),
    ('df["Average"] = df[SUBJECTS].mean(axis=1).round(1)', ""),
    ('topper = df.loc[df["Average"].idxmax()]', ""),
    ("", ""),
    ("# 4. Subject-wise averages", "c"),
    ('subject_avg = df[SUBJECTS].mean().round(1)', ""),
    ("", ""),
    ("# Output: Topper Kabir — avg 91.8", "c"),
]
y = 210
for text, kind in lines:
    col = (147, 197, 253) if kind == "b" else (148, 163, 184) if kind == "c" else WHITE
    f = font("DejaVuSansMono-Bold.ttf", 26) if kind == "b" else font("DejaVuSansMono.ttf", 26)
    d.text((95, y), text, font=f, fill=col)
    y += 33
d.text((60, 920), "Run:  python3 analysis.py", font=font("DejaVuSansMono-Bold.ttf", 32), fill=(74, 222, 128))
d.text((60, 962), "Needs:  pip install pandas matplotlib", font=font("DejaVuSansMono.ttf", 30), fill=(203, 213, 225))
d.text((60, 1005), "github.com/nitindaunde/daily-python-data-projects",
       font=font("DejaVuSansMono.ttf", 26), fill=SKY)
img.save(f"{OUT}/linkedin-day3-code.png")

# ---------- 3. DATA ----------
img = Image.new("RGB", (W, H), LIGHT)
d = ImageDraw.Draw(img)
header(d, "DAY 3/20")
d.text((W // 2, 250), "The Data — marks.csv", font=font("DejaVuSans-Bold.ttf", 54), fill=DARK, anchor="ma")
d.text((W // 2, 320), "21 rows  •  1 missing Computer mark  •  1 duplicate row",
       font=F_BODY, fill=GREY, anchor="ma")
x0, y0 = 70, 390
col_w = [180, 130, 130, 130, 150, 150]
headers = ["Student", "Maths", "Science", "English", "Computer", "History"]
rows = [
    ("Kabir", "95", "92", "90", "94", "88"),
    ("Ananya", "90", "85", "88", "92", "84"),
    ("Pooja", "89", "86", "88", "90", "85"),
    ("Priya", "92", "88", "90", "85", "80"),
    ("Kavya", "88", "90", "84", "86", "82"),
    ("Karan", "74", "72", "76", "MISSING", "70"),
    ("Aarav", "85", "78", "82", "90", "74 x2"),
]
d.rectangle([x0, y0, x0 + sum(col_w), y0 + 60], fill=NAVY)
cx = x0
for h, w in zip(headers, col_w):
    d.text((cx + 14, y0 + 12), h, font=font("DejaVuSans-Bold.ttf", 28), fill=WHITE)
    cx += w
y = y0 + 60
for i, row in enumerate(rows):
    bg = WHITE if i % 2 == 0 else (226, 232, 240)
    d.rectangle([x0, y, x0 + sum(col_w), y + 52], fill=bg)
    cx = x0
    for j, (cell, w) in enumerate(zip(row, col_w)):
        col = (220, 38, 38) if cell == "MISSING" else DARK
        f = font("DejaVuSans-Bold.ttf", 27) if cell in ("MISSING", "74 x2") else font("DejaVuSans.ttf", 27)
        d.text((cx + 14, y + 10), cell, font=f, fill=col)
        cx += w
    y += 52
d.text((W // 2, y + 20), "After cleaning: 20 students  •  Class average 75.9",
       font=font("DejaVuSans-Bold.ttf", 34), fill=DARK, anchor="ma")
d.text((W // 2, y + 65), "Computer 79.0  •  Maths 77.4  •  Science 76.6",
       font=F_BODY, fill=GREY, anchor="ma")
d.text((W // 2, y + 105), "English 75.8  •  History 70.7 (weakest subject)",
       font=font("DejaVuSans.ttf", 30), fill=GREY, anchor="ma")
footer(d)
img.save(f"{OUT}/linkedin-day3-data.png")
print("saved 3 images")
