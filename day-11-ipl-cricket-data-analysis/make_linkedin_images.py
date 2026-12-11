"""Build the 3 LinkedIn images for Day 11, same style as Days 1-10 (1080x1080)."""
from PIL import Image, ImageDraw, ImageFont
import os
W = H = 1080
NAVY = (15, 42, 74); BLUE = (37, 99, 235); GREEN = (22, 163, 74); AMBER = (245, 158, 11)
LIGHT = (245, 247, 250); DARK = (15, 23, 42); GREY = (100, 116, 139); WHITE = (255, 255, 255); SKY = (147, 197, 253)
OUT = "/home/hatch/workspace/projects/daily-python-data-projects/day-11-ipl-cricket-data-analysis/linkedin"
def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)
F_SUB = font("DejaVuSans-Bold.ttf", 52); F_BODY = font("DejaVuSans.ttf", 36); F_SMALL = font("DejaVuSans.ttf", 32); F_MONO = font("DejaVuSansMono.ttf", 30)
def header(d, badge):
    d.rectangle([0, 0, W, 210], fill=NAVY)
    d.text((60, 55), "NITIN DAUNDE  •  DATA ANALYST", font=font("DejaVuSans-Bold.ttf", 36), fill=SKY)
    d.text((60, 115), "20-Day Python + Data Analyst Journey", font=F_BODY, fill=WHITE)
    bw = 300
    d.rounded_rectangle([W - 60 - bw, 40, W - 60, 115], radius=38, fill=AMBER)
    d.text((W - 60 - bw + 30, 57), badge, font=font("DejaVuSans-Bold.ttf", 38), fill=NAVY)
def footer(d, y=985):
    d.rectangle([0, y, W, H], fill=NAVY)
    d.text((60, y + 22), "GitHub:", font=font("DejaVuSans-Bold.ttf", 32), fill=SKY)
    d.text((60, y + 58), "github.com/nitindaunde/daily-python-data-projects", font=font("DejaVuSans-Bold.ttf", 30), fill=WHITE)
def card(d, x, y, w, h, color, label, big, small):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, outline=color, width=4)
    d.rectangle([x + 4, y + 4, x + w - 4, y + 22], fill=color)
    d.text((x + w // 2, y + 48), label, font=font("DejaVuSans-Bold.ttf", 30), fill=GREY, anchor="ma")
    d.text((x + w // 2, y + 95), big, font=font("DejaVuSans-Bold.ttf", 52), fill=DARK, anchor="ma")
    d.text((x + w // 2, y + 165), small, font=F_BODY, fill=DARK, anchor="ma")
os.makedirs(OUT, exist_ok=True)
# 1 COVER
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d, "DAY 11/20")
d.text((W // 2, 280), "IPL / Cricket Data", font=font("DejaVuSans-Bold.ttf", 58), fill=DARK, anchor="ma")
d.text((W // 2, 370), "Analysis", font=F_SUB, fill=BLUE, anchor="ma")
d.text((W // 2, 450), "20 sample players, 7 teams — who scores most?", font=F_BODY, fill=GREY, anchor="ma")
d.rounded_rectangle([70, 520, 1010, 640], radius=24, fill=(226, 232, 240))
d.text((110, 545), "✓  Cleaned — 1 duplicate out, 1 missing filled (440)", font=font("DejaVuSans.ttf", 33), fill=DARK)
d.text((110, 590), "✓  Strike rate  •  ✓  Runs by team  •  ✓  Boundaries", font=font("DejaVuSans.ttf", 33), fill=DARK)
card(d, 70, 680, 440, 240, BLUE, "TOP SCORER", "Player G", "RCB  •  660 runs")
card(d, 570, 680, 440, 240, GREEN, "BEST STRIKE RATE", "152.4", "Player M (SRH) 640")
footer(d); img.save(f"{OUT}/linkedin-day11-cover.png"); print("saved cover")
# 2 CODE
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d, "DAY 11/20")
d.text((60, 250), "The code — analysis.py", font=font("DejaVuSans-Bold.ttf", 52), fill=DARK)
lines = ['df = pd.read_csv("batting_sample.csv")', '', 'df = df.drop_duplicates(', '        subset=["Player"])  # 1 out', 'df["Runs"] = df["Runs"].fillna(', '        df["Runs"].median())  # 440', '', 'df["StrikeRate"] = (df["Runs"]', '        / df["Balls"] * 100).round(1)', '', 'by_team = df.groupby("Team")["Runs"].sum()', '', '# SRH 1,435  •  RCB 1,420  •  CSK 1,415', '# 59.2% of runs from boundaries']
y = 340
for ln in lines:
    d.text((60, y), ln, font=F_MONO, fill=DARK); y += 44
footer(d); img.save(f"{OUT}/linkedin-day11-code.png"); print("saved code")
# 3 DATA
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d, "DAY 11/20")
d.text((60, 250), "The result — top 5 scorers (sample)", font=font("DejaVuSans-Bold.ttf", 50), fill=DARK)
rows = [("Player", "Team", "Runs", "SR"), ("Player G", "RCB", "660", "148.3"), ("Player M", "SRH", "640", "152.4"), ("Player A", "CSK", "620", "144.2"), ("Player D", "MI", "595", "146.9"), ("Player J", "KKR", "575", "147.4")]
col_x = [60, 420, 620, 820]; y = 330
for i, row in enumerate(rows):
    if i == 0:
        d.rectangle([40, y - 8, 1040, y + 40], fill=NAVY)
        for x, val in zip(col_x, row): d.text((x, y), val, font=font("DejaVuSans-Bold.ttf", 30), fill=WHITE)
    else:
        if i % 2 == 0: d.rectangle([40, y - 8, 1040, y + 40], fill=(226, 232, 240))
        for x, val in zip(col_x, row): d.text((x, y), val, font=font("DejaVuSans.ttf", 30), fill=DARK)
    y += 52
d.text((60, 700), "Total 8,860 runs  •  Average 443 per player", font=F_SMALL, fill=GREY)
d.text((60, 745), "59.2% of all runs came from boundaries.", font=F_SMALL, fill=GREY)
d.text((60, 790), "Sample data, created for practice.", font=F_SMALL, fill=GREY)
footer(d); img.save(f"{OUT}/linkedin-day11-data.png"); print("saved data")
print("Done — 3 LinkedIn images ready.")
