"""Build dashboard preview + 3 LinkedIn images for Day 15 (1080x1080)."""
from PIL import Image, ImageDraw, ImageFont
import os
W = H = 1080
NAVY = (15, 42, 74); BLUE = (37, 99, 235); GREEN = (22, 163, 74); AMBER = (245, 158, 11)
LIGHT = (245, 247, 250); DARK = (15, 23, 42); GREY = (100, 116, 139); WHITE = (255, 255, 255); SKY = (147, 197, 253)
BASE = "/home/hatch/workspace/projects/daily-python-data-projects/day-15-power-bi-sales-dashboard"
OUT = BASE + "/linkedin"
def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)
F_BODY = font("DejaVuSans.ttf", 36); F_SMALL = font("DejaVuSans.ttf", 32); F_MONO = font("DejaVuSansMono.ttf", 30)
def header(d, badge="DAY 15/20"):
    d.rectangle([0, 0, W, 210], fill=NAVY)
    d.text((60, 58), "NITIN DAUNDE  •  DATA ANALYST", font=font("DejaVuSans-Bold.ttf", 31), fill=SKY)
    d.text((60, 115), "20-Day Python + Data Analyst Journey", font=F_BODY, fill=WHITE)
    bw = 285
    d.rounded_rectangle([W - 60 - bw, 40, W - 60, 115], radius=38, fill=AMBER)
    d.text((W - 60 - bw + 30, 57), badge, font=font("DejaVuSans-Bold.ttf", 38), fill=NAVY)
def footer(d, y=985):
    d.rectangle([0, y, W, H], fill=NAVY)
    d.text((60, y + 22), "GitHub:", font=font("DejaVuSans-Bold.ttf", 32), fill=SKY)
    d.text((60, y + 58), "github.com/nitindaunde/daily-python-data-projects", font=font("DejaVuSans-Bold.ttf", 30), fill=WHITE)
def card(d, x, y, w, h, color, label, big, small):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, outline=color, width=4, fill=WHITE)
    d.rectangle([x + 4, y + 4, x + w - 4, y + 22], fill=color)
    d.text((x + w // 2, y + 48), label, font=font("DejaVuSans-Bold.ttf", 30), fill=GREY, anchor="ma")
    d.text((x + w // 2, y + 95), big, font=font("DejaVuSans-Bold.ttf", 52), fill=DARK, anchor="ma")
    d.text((x + w // 2, y + 165), small, font=F_BODY, fill=DARK, anchor="ma")
os.makedirs(OUT, exist_ok=True)

# Dashboard preview (also used as LinkedIn image 3 base layout)
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d)
d.text((60, 245), "Sales Dashboard — KPI cards", font=font("DejaVuSans-Bold.ttf", 50), fill=DARK)
card(d, 60, 330, 460, 230, BLUE, "TOTAL REVENUE", "Rs 6,76,800", "60 orders")
card(d, 560, 330, 460, 230, GREEN, "AVG ORDER", "Rs 11,280", "79 units")
card(d, 60, 590, 460, 230, AMBER, "CUSTOMERS", "16", "Jan-Jun 2026")
card(d, 560, 590, 460, 230, BLUE, "ELECTRONICS", "84.3%", "Rs 5,70,500")
d.text((60, 860), "Slicers: Category  •  Segment  •  Region  •  Month", font=F_SMALL, fill=GREY)
d.text((60, 905), "South top region Rs 2,05,100  •  West Rs 85,700", font=F_SMALL, fill=GREY)
footer(d); img.save(f"{BASE}/dashboard_preview.png"); img.save(f"{OUT}/linkedin-day15-dashboard.png"); print("saved dashboard")

# 1 COVER
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d)
d.text((W // 2, 280), "Power BI Sales", font=font("DejaVuSans-Bold.ttf", 64), fill=DARK, anchor="ma")
d.text((W // 2, 375), "Dashboard", font=font("DejaVuSans-Bold.ttf", 64), fill=BLUE, anchor="ma")
d.text((W // 2, 475), "KPI cards + DAX measures + slicers", font=F_BODY, fill=GREY, anchor="ma")
d.rounded_rectangle([70, 540, 1010, 660], radius=24, fill=(226, 232, 240))
d.text((110, 565), "✓  Dashboard data + DAX in GitHub folder", font=font("DejaVuSans.ttf", 33), fill=DARK)
d.text((110, 610), "✓  Every KPI checked in Python first", font=font("DejaVuSans.ttf", 33), fill=DARK)
card(d, 70, 700, 440, 230, BLUE, "TOTAL REVENUE", "Rs 6,76,800", "60 orders")
card(d, 570, 700, 440, 230, GREEN, "ELECTRONICS", "84.3%", "Laptop 49.6%")
footer(d); img.save(f"{OUT}/linkedin-day15-cover.png"); print("saved cover")

# 2 DAX
img = Image.new("RGB", (W, H), LIGHT); d = ImageDraw.Draw(img); header(d)
d.text((60, 250), "The DAX measures", font=font("DejaVuSans-Bold.ttf", 52), fill=DARK)
lines = ["Total Revenue =", "  SUM(sales_data[Amount])", "", "Average Order Value =", "  DIVIDE([Total Revenue],", "         [Total Orders])", "", "Electronics Share % =", "  DIVIDE([Electronics Revenue],", "         [Total Revenue])", "", "-- Python cross-check:", "-- difference 0"]
y = 340
for ln in lines:
    d.text((60, y), ln, font=F_MONO, fill=DARK); y += 46
footer(d); img.save(f"{OUT}/linkedin-day15-dax.png"); print("saved dax")
print("Done — dashboard preview + 3 LinkedIn images ready.")
