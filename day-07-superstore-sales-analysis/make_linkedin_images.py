"""Build the 3 LinkedIn images for Day 7, same style as Days 1-6 (1080x1080)."""
from PIL import Image, ImageDraw, ImageFont
import os
W = H = 1080
NAVY = (15, 42, 74); BLUE = (37, 99, 235); GREEN = (22, 163, 74); AMBER = (245, 158, 11)
LIGHT = (245, 247, 250); DARK = (15, 23, 42); GREY = (100, 116, 139); WHITE = (255, 255, 255); SKY = (147, 197, 253)
OUT = "/home/hatch/workspace/projects/daily-python-data-projects/day-07-superstore-sales-analysis/linkedin"
def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)
F_SUB = font("DejaVuSans-Bold.ttf", 52); F_BODY = font("DejaVuSans.ttf", 36); F_SMALL = font("DejaVuSans.ttf", 32); F_MONO = font("DejaVuSansMono.ttf", 30)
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
    d.text((60, y + 58), "github.com/nitindaunde/daily-python-data-projects", font=font("DejaVuSans-Bold.ttf", 30), fill=WHITE)
def card(d, x, y, w, h, color, label, big, small):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, outline=color, width=4)
    d.rectangle([x + 4, y + 4, x + w - 4, y + 22], fill=color)
    d.text((x + w // 2, y + 48), label, font=font("DejaVuSans-Bold.ttf", 30), fill=GREY, anchor="ma")
    d.text((x + w // 2, y + 95), big, font=font("DejaVuSans-Bold.ttf", 52), fill=DARK, anchor="ma")
    d.text((x + w // 2, y + 165), small, font=F_BODY, fill=DARK, anchor="ma")
os.makedirs(OUT, exist_ok=True)
# 1 COVER
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d, "DAY 7/20")
d.text((W // 2, 280), "Superstore Sales Analysis", font=font("DejaVuSans-Bold.ttf", 58), fill=DARK, anchor="ma")
d.text((W // 2, 370), "Week 1 Big Project ⭐", font=F_SUB, fill=BLUE, anchor="ma")
d.text((W // 2, 450), "Full EDA — 180 orders, Jan–Nov 2026", font=F_BODY, fill=GREY, anchor="ma")
d.rounded_rectangle([70, 520, 1010, 640], radius=24, fill=(226, 232, 240))
d.text((110, 545), "✓  Cleaned: median fill + 2 duplicates removed", font=font("DejaVuSans.ttf", 33), fill=DARK)
d.text((110, 590), "✓  Sales + profit by region / category / month", font=font("DejaVuSans.ttf", 33), fill=DARK)
card(d, 70, 680, 440, 240, BLUE, "TOTAL SALES", "Rs 46,80,219", "180 orders  •  549 units")
card(d, 570, 680, 440, 240, GREEN, "TOTAL PROFIT", "Rs 6,63,257", "Margin 14.2%")
footer(d); img.save(f"{OUT}/linkedin-day7-cover.png"); print("saved cover")
# 2 CODE
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d, "DAY 7/20")
d.text((60, 250), "The code — analysis.py", font=font("DejaVuSans-Bold.ttf", 52), fill=DARK)
lines = ['df = pd.read_csv("superstore.csv")', "", 'df["Sales"] = df["Sales"].fillna(', '    df["Sales"].median())  # 2 missing', 'df = df.drop_duplicates()  # 180 rows', "", 'by_region = df.groupby("Region")', '    ["Sales"].sum()   # West top', "", 'by_category = df.groupby("Category")', '    ["Profit"].sum()  # Tech top', "", '# 8 orders with Profit < 0 —', '# profit leaks there']
y = 340
for ln in lines:
    d.text((60, y), ln, font=F_MONO, fill=DARK); y += 44
footer(d); img.save(f"{OUT}/linkedin-day7-code.png"); print("saved code")
# 3 DATA
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d, "DAY 7/20")
d.text((60, 250), "The result — sales & profit", font=font("DejaVuSans-Bold.ttf", 50), fill=DARK)
rows = [("Region", "Sales", "Profit", "Orders"), ("West", "Rs 18,71,794", "Rs 2,30,287", "54"), ("North", "Rs 9,76,660", "Rs 1,36,283", "44"), ("East", "Rs 9,46,926", "Rs 98,084", "39"), ("South", "Rs 8,84,839", "Rs 1,98,603", "43"), ("Technology", "Rs 24,96,242", "Rs 4,35,642", "63"), ("Furniture", "Rs 21,01,860", "Rs 2,11,504", "60"), ("Office Suppl.", "Rs 82,117", "Rs 16,111", "57"), ("Laptop (top)", "Rs 14,19,227", "Rs 2,38,485", "31"), ("Best month", "July: Rs 12,53,600", "", "")]
col_x = [60, 330, 620, 900]; y = 330
for i, row in enumerate(rows):
    if i == 0:
        d.rectangle([40, y - 8, 1040, y + 40], fill=NAVY)
        for x, val in zip(col_x, row): d.text((x, y), val, font=font("DejaVuSans-Bold.ttf", 28), fill=WHITE)
    else:
        if i % 2 == 0: d.rectangle([40, y - 8, 1040, y + 40], fill=(226, 232, 240))
        for x, val in zip(col_x, row): d.text((x, y), val, font=font("DejaVuSans.ttf", 28), fill=DARK)
    y += 52
d.text((60, 900), "8 of 180 orders lost money — check discounts there", font=F_SMALL, fill=GREY)
d.text((60, 940), "Office Supplies: 57 orders, only Rs 82,117 sales", font=F_SMALL, fill=GREY)
footer(d); img.save(f"{OUT}/linkedin-day7-data.png"); print("saved data")
print("Done — 3 LinkedIn images ready.")
