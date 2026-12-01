"""
Generates 5 meaningful fintech UI mockup images for the GrievanceIQ dashboard.
"""
from PIL import Image, ImageDraw, ImageFont
import math

OUT = "G:/Mini_project/generated_images"

# ── Color palette ──────────────────────────────────────────────────────────────
TEAL       = (0, 150, 136)
TEAL_LIGHT = (178, 223, 219)
TEAL_DARK  = (0, 105, 92)
NAVY       = (20, 30, 58)
WHITE      = (255, 255, 255)
LIGHT_GRAY = (240, 244, 248)
MID_GRAY   = (180, 190, 205)
RED        = (229, 57, 53)
AMBER      = (255, 179, 0)
GREEN      = (67, 160, 71)
CARD_BG    = (255, 255, 255)
SIDEBAR_BG = (20, 30, 58)

W, H = 900, 560   # canvas size for all images

def rect(draw, x, y, w, h, fill, radius=8):
    """Draw a rounded rectangle."""
    draw.rounded_rectangle([x, y, x+w, y+h], radius=radius, fill=fill)

def card(draw, x, y, w, h, shadow=True):
    if shadow:
        draw.rounded_rectangle([x+3, y+3, x+w+3, y+h+3], radius=10, fill=(200, 210, 220))
    draw.rounded_rectangle([x, y, x+w, y+h], radius=10, fill=CARD_BG)

def bar_h(draw, x, y, value, max_val, bar_w, bar_h_, color):
    filled = int((value / max_val) * bar_w)
    draw.rounded_rectangle([x, y, x+bar_w, y+bar_h_], radius=4, fill=LIGHT_GRAY)
    draw.rounded_rectangle([x, y, x+filled, y+bar_h_], radius=4, fill=color)

def text_safe(draw, xy, text, fill=(30,40,60), size=14):
    try:
        font = ImageFont.truetype("arial.ttf", size)
    except:
        font = ImageFont.load_default()
    draw.text(xy, text, fill=fill, font=font)

def text_bold(draw, xy, text, fill=(30,40,60), size=16):
    try:
        font = ImageFont.truetype("arialbd.ttf", size)
    except:
        try:
            font = ImageFont.truetype("arial.ttf", size)
        except:
            font = ImageFont.load_default()
    draw.text(xy, text, fill=fill, font=font)

# ══════════════════════════════════════════════════════════════════════════════
# IMAGE 1 — Admin Dashboard Overview
# ══════════════════════════════════════════════════════════════════════════════
def img_01():
    img = Image.new("RGB", (W, H), LIGHT_GRAY)
    d = ImageDraw.Draw(img)

    # Sidebar
    d.rectangle([0, 0, 200, H], fill=SIDEBAR_BG)
    # Sidebar logo area
    d.rounded_rectangle([16, 16, 184, 56], radius=8, fill=TEAL)
    text_bold(d, (32, 28), "GrievanceIQ", fill=WHITE, size=16)
    # Sidebar menu items
    menus = ["Dashboard", "Complaints", "Officers", "Analytics", "Settings"]
    for i, m in enumerate(menus):
        y = 80 + i * 44
        if i == 0:
            d.rounded_rectangle([8, y-4, 192, y+30], radius=6, fill=TEAL)
            text_safe(d, (24, y+4), m, fill=WHITE, size=13)
        else:
            text_safe(d, (24, y+4), m, fill=MID_GRAY, size=13)

    # Top header
    d.rectangle([200, 0, W, 52], fill=WHITE)
    text_bold(d, (224, 14), "Admin Dashboard", fill=NAVY, size=20)
    # Notification dot
    d.ellipse([820, 14, 836, 30], fill=RED)
    text_safe(d, (822, 14), "3", fill=WHITE, size=10)

    # KPI cards row
    kpis = [
        ("Total Complaints", "2,847", "+12%", GREEN),
        ("Pending",          "341",   "-5%",  AMBER),
        ("Resolved Today",   "128",   "+28%", TEAL),
        ("Avg TAT",          "3.2d",  "-0.4", GREEN),
    ]
    for i, (label, val, change, clr) in enumerate(kpis):
        cx = 220 + i * 168
        card(d, cx, 68, 152, 88)
        text_safe(d, (cx+12, 80), label, fill=MID_GRAY, size=10)
        text_bold(d, (cx+12, 100), val, fill=NAVY, size=22)
        d.rounded_rectangle([cx+12, 135, cx+80, 148], radius=4, fill=clr)
        text_safe(d, (cx+18, 136), change + " this week", fill=WHITE, size=8)

    # Bar chart area
    card(d, 220, 172, 420, 200)
    text_bold(d, (236, 184), "Monthly Complaints", fill=NAVY, size=12)
    bar_data = [120, 185, 160, 220, 195, 240, 210]
    months   = ["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    for i, (v, m) in enumerate(zip(bar_data, months)):
        bx = 240 + i * 54
        bh = int((v / 240) * 120)
        d.rounded_rectangle([bx, 330-bh, bx+36, 330], radius=4,
                            fill=TEAL if i < 6 else TEAL_DARK)
        text_safe(d, (bx+8, 335), m, fill=MID_GRAY, size=8)

    # Donut chart (fake)
    card(d, 652, 172, 220, 200)
    text_bold(d, (668, 184), "Status Split", fill=NAVY, size=12)
    cx2, cy2, r = 762, 285, 60
    # slices
    slices = [(0.45, TEAL), (0.30, AMBER), (0.15, RED), (0.10, GREEN)]
    start = -90
    for pct, clr in slices:
        end = start + pct * 360
        d.pieslice([cx2-r, cy2-r, cx2+r, cy2+r], start=start, end=end, fill=clr)
        start = end
    d.ellipse([cx2-30, cy2-30, cx2+30, cy2+30], fill=CARD_BG)

    # Recent table
    card(d, 220, 385, 652, 155)
    text_bold(d, (236, 397), "Recent Complaints", fill=NAVY, size=12)
    rows = [
        ("GRV-2026-00128", "HDFC Bank", "UPI Failure",    "Pending",  AMBER),
        ("GRV-2026-00127", "SBI",       "ATM Withdrawal", "Resolved", GREEN),
        ("GRV-2026-00126", "ICICI",     "Card Block",     "Pending",  AMBER),
    ]
    for i, (tok, bank, cat, status, sc) in enumerate(rows):
        y = 422 + i * 36
        d.line([236, y, 856, y], fill=LIGHT_GRAY, width=1)
        text_safe(d, (240, y+8), tok,    fill=TEAL_DARK, size=10)
        text_safe(d, (390, y+8), bank,   fill=NAVY,      size=10)
        text_safe(d, (510, y+8), cat,    fill=NAVY,      size=10)
        d.rounded_rectangle([680, y+5, 760, y+23], radius=6, fill=sc)
        text_safe(d, (695, y+7), status, fill=WHITE,     size=9)

    img.save(f"{OUT}/img_01_dashboard.png")
    print("img_01 saved")

# ══════════════════════════════════════════════════════════════════════════════
# IMAGE 2 — Complaint Submit Form
# ══════════════════════════════════════════════════════════════════════════════
def img_02():
    img = Image.new("RGB", (W, H), LIGHT_GRAY)
    d = ImageDraw.Draw(img)

    # Header bar
    d.rectangle([0, 0, W, 56], fill=NAVY)
    text_bold(d, (32, 16), "GrievanceIQ", fill=WHITE, size=20)
    for i, nav in enumerate(["Home","Submit","Track","About"]):
        d.text((200+i*100, 18), nav, fill=(180,200,220), font=ImageFont.load_default())

    # Hero area
    d.rectangle([0, 56, W, 200], fill=TEAL)
    text_bold(d, (60, 90), "File Your Banking Complaint", fill=WHITE, size=28)
    text_safe(d, (60, 136), "Fast, Secure, AI-Powered Resolution in 30 Seconds", fill=TEAL_LIGHT, size=14)

    # Form card
    card(d, 60, 180, 500, 350)
    text_bold(d, (80, 200), "Submit Complaint", fill=NAVY, size=16)

    # Form fields
    fields = [
        ("Select Your Bank",       220),
        ("Service Type",           278),
        ("Disputed Amount (₹)",    336),
        ("Transaction Date",       394),
    ]
    for label, fy in fields:
        text_safe(d, (80, fy), label, fill=MID_GRAY, size=10)
        d.rounded_rectangle([80, fy+14, 540, fy+38], radius=6, fill=LIGHT_GRAY, )
        d.rounded_rectangle([80, fy+14, 540, fy+38], radius=6, outline=MID_GRAY, width=1)

    # Description field
    text_safe(d, (80, 452), "Describe Your Issue", fill=MID_GRAY, size=10)
    d.rounded_rectangle([80, 466, 540, 510], radius=6, fill=LIGHT_GRAY)
    d.rounded_rectangle([80, 466, 540, 510], radius=6, outline=MID_GRAY, width=1)

    # Submit button
    d.rounded_rectangle([80, 520, 280, 548], radius=8, fill=TEAL)
    text_bold(d, (130, 527), "Submit Complaint", fill=WHITE, size=13)

    # Right info cards
    tips = [
        ("🔒", "100% Secure", "Bank-grade encrypted"),
        ("⚡", "30 sec AI Review", "Instant categorization"),
        ("📋", "RBI Compliant", "Statutory tracking ID"),
    ]
    for i, (ico, title, sub) in enumerate(tips):
        cy = 190 + i * 100
        card(d, 580, cy, 290, 80)
        text_bold(d, (600, cy+12), ico + "  " + title, fill=NAVY, size=13)
        text_safe(d, (600, cy+40), sub, fill=MID_GRAY, size=11)

    img.save(f"{OUT}/img_02_submitform.png")
    print("img_02 saved")

# ══════════════════════════════════════════════════════════════════════════════
# IMAGE 3 — Complaint Tracker / Timeline
# ══════════════════════════════════════════════════════════════════════════════
def img_03():
    img = Image.new("RGB", (W, H), LIGHT_GRAY)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 56], fill=NAVY)
    text_bold(d, (32, 16), "GrievanceIQ  —  Track Complaint", fill=WHITE, size=18)

    # Token lookup bar
    card(d, 40, 72, W-80, 60)
    d.rounded_rectangle([60, 86, 580, 116], radius=8, fill=LIGHT_GRAY)
    text_safe(d, (74, 96), "GRV-2026-00128", fill=NAVY, size=14)
    d.rounded_rectangle([600, 86, 780, 116], radius=8, fill=TEAL)
    text_bold(d, (660, 96), "Track Now", fill=WHITE, size=13)

    # Complaint info card
    card(d, 40, 148, 520, 100)
    text_bold(d, (60, 164), "GRV-2026-00128", fill=TEAL_DARK, size=16)
    text_safe(d, (60, 192), "HDFC Bank  •  UPI Payment Failure  •  ₹4,500", fill=NAVY, size=12)
    text_safe(d, (60, 214), "Filed: 25 Oct 2026   |   Officer: Pooja Sharma", fill=MID_GRAY, size=11)
    # Status badge
    d.rounded_rectangle([380, 164, 520, 192], radius=8, fill=AMBER)
    text_bold(d, (400, 170), "⏳  Pending", fill=WHITE, size=12)

    # SLA card
    card(d, 580, 148, 290, 100)
    text_safe(d, (600, 164), "SLA Deadline", fill=MID_GRAY, size=11)
    text_bold(d, (600, 184), "29 Oct 2026", fill=RED, size=18)
    text_safe(d, (600, 212), "2 days remaining", fill=AMBER, size=11)
    # Progress bar
    d.rounded_rectangle([600, 232, 850, 244], radius=4, fill=LIGHT_GRAY)
    d.rounded_rectangle([600, 232, 730, 244], radius=4, fill=AMBER)

    # Timeline
    card(d, 40, 264, 830, 270)
    text_bold(d, (60, 280), "Milestone Timeline", fill=NAVY, size=14)

    milestones = [
        ("Submitted",        "25 Oct 2026", GREEN,  True),
        ("Validity Check",   "25 Oct 2026", GREEN,  True),
        ("AI Categorized",   "25 Oct 2026", GREEN,  True),
        ("Assigned Officer", "25 Oct 2026", GREEN,  True),
        ("Under Review",     "26 Oct 2026", AMBER,  True),
        ("Resolution",       "—",           MID_GRAY, False),
        ("Closed",           "—",           MID_GRAY, False),
    ]
    for i, (label, date, clr, done) in enumerate(milestones):
        cx = 80 + i * 110
        # connector line
        if i > 0:
            d.line([cx-98, 330, cx-2, 330], fill=clr if done else MID_GRAY, width=2)
        # circle
        d.ellipse([cx-14, 316, cx+14, 344], fill=clr)
        if done:
            text_safe(d, (cx-4, 322), "✓", fill=WHITE, size=12)
        text_safe(d, (cx-30, 354), label, fill=NAVY if done else MID_GRAY, size=9)
        text_safe(d, (cx-20, 370), date,  fill=MID_GRAY,               size=8)

    # Messages
    card(d, 40, 448, 830, 90)
    text_bold(d, (60, 460), "Officer Message", fill=NAVY, size=12)
    text_safe(d,  (60, 482), "Your complaint is under review. We have raised a dispute with NPCI and expect resolution within 48 hrs.", fill=(60,70,90), size=11)
    text_safe(d,  (60, 506), "— Pooja Sharma, Card Disputes Team  •  26 Oct 2026 10:32 AM", fill=MID_GRAY, size=10)

    img.save(f"{OUT}/img_03_tracker.png")
    print("img_03 saved")

# ══════════════════════════════════════════════════════════════════════════════
# IMAGE 4 — Predictive Intelligence / Analytics
# ══════════════════════════════════════════════════════════════════════════════
def img_04():
    img = Image.new("RGB", (W, H), LIGHT_GRAY)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 56], fill=NAVY)
    text_bold(d, (32, 16), "Predictive Intelligence  —  Bank Health Dashboard", fill=WHITE, size=18)

    # Score card big
    card(d, 40, 72, 260, 180)
    text_safe(d, (60, 88), "Overall Health Score", fill=MID_GRAY, size=11)
    text_bold(d, (60, 112), "78.5", fill=TEAL, size=52)
    text_safe(d, (60, 176), "/ 100   ▲ +2.3 vs last month", fill=GREEN, size=11)
    # Arc indicator
    for angle in range(220, 220 + int(78.5 / 100 * 280)):
        rad = math.radians(angle)
        r = 30
        x = 200 + r * math.cos(rad)
        y = 150 + r * math.sin(rad)
        d.ellipse([x-2, y-2, x+2, y+2], fill=TEAL)

    # Three rate cards
    rate_cards = [
        ("Resolution Rate", "85%", GREEN),
        ("Reopen Rate",     "7%",  RED),
        ("SLA Compliance",  "92%", TEAL),
    ]
    for i, (label, val, clr) in enumerate(rate_cards):
        cx = 320 + i * 196
        card(d, cx, 72, 176, 90)
        text_safe(d, (cx+16, 88), label, fill=MID_GRAY, size=10)
        text_bold(d, (cx+16, 110), val, fill=clr, size=28)
        bar_h(d, cx+16, 148, int(val.strip("%")), 100, 140, 8, clr)

    # Line chart
    card(d, 40, 268, 540, 200)
    text_bold(d, (56, 284), "Complaint Volume Trend", fill=NAVY, size=13)
    data_open     = [120, 135, 115, 140, 125, 110, 98]
    data_resolved = [95,  88,  100, 110, 98,  95,  82]
    labels = ["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    for series, clr in [(data_open, TEAL), (data_resolved, GREEN)]:
        pts = []
        for i, v in enumerate(series):
            px = 60 + i * 72
            py = 430 - int((v / 150) * 130)
            pts.append((px, py))
        for i in range(len(pts)-1):
            d.line([pts[i], pts[i+1]], fill=clr, width=2)
        for p in pts:
            d.ellipse([p[0]-4, p[1]-4, p[0]+4, p[1]+4], fill=clr)
    for i, lb in enumerate(labels):
        text_safe(d, (52 + i*72, 440), lb, fill=MID_GRAY, size=8)

    # Warnings panel
    card(d, 600, 268, 270, 200)
    text_bold(d, (618, 284), "Early Warnings", fill=NAVY, size=13)
    warnings = [
        ("⚠️ High reopen rate in ATM dept",  RED),
        ("⏰ SLA breach risk: 12 tickets",    AMBER),
        ("✅ UPI resolution on track",        GREEN),
    ]
    for i, (msg, clr) in enumerate(warnings):
        wy = 316 + i * 44
        d.rounded_rectangle([616, wy, 856, wy+34], radius=6, fill=(*clr[:3], 40) if len(clr)==3 else LIGHT_GRAY)
        d.rounded_rectangle([616, wy, 622, wy+34], radius=3, fill=clr)
        text_safe(d, (630, wy+10), msg, fill=NAVY, size=10)

    # Recommendations
    card(d, 40, 480, 830, 62)
    text_bold(d, (60, 492), "AI Recommendation: ", fill=NAVY, size=12)
    text_safe(d, (60, 514), "Assign 2 additional officers to ATM Disputes desk to prevent SLA breach this week. Predicted resolution time: 1.8 days.", fill=(60,70,90), size=11)

    img.save(f"{OUT}/img_04_intelligence.png")
    print("img_04 saved")

# ══════════════════════════════════════════════════════════════════════════════
# IMAGE 5 — Hero Landing Page Concept
# ══════════════════════════════════════════════════════════════════════════════
def img_05():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # Gradient-like background (horizontal bands)
    for i in range(H):
        ratio = i / H
        r = int(20 + ratio * 10)
        g = int(30 + ratio * 40)
        b = int(58 + ratio * 60)
        d.line([(0, i), (W, i)], fill=(r, g, b))

    # Decorative teal circles (background)
    for cx, cy, r, alpha in [(750,100,180,30),(820,450,120,20),(100,480,90,20)]:
        for dr in range(0, r, 8):
            opacity = max(0, alpha - dr//4)
            d.ellipse([cx-dr, cy-dr, cx+dr, cy+dr], outline=(*TEAL, opacity), width=1)

    # Logo placeholder
    d.rounded_rectangle([60, 20, 230, 55], radius=10, fill=TEAL)
    text_bold(d, (76, 30), "GrievanceIQ", fill=WHITE, size=18)

    # Nav items
    for i, nav in enumerate(["Home","Submit","Track","Admin"]):
        text_safe(d, (300 + i*100, 32), nav, fill=(160,200,220), size=13)

    # Hero text
    text_bold(d, (60, 120), "India's Smartest", fill=WHITE, size=40)
    text_bold(d, (60, 170), "Banking Complaint Portal", fill=TEAL_LIGHT, size=40)
    text_safe(d, (60, 230), "AI-powered triage · RBI-compliant SLA tracking", fill=(160,200,220), size=16)
    text_safe(d, (60, 258), "· Multilingual · Real-time resolution", fill=(160,200,220), size=16)

    # CTA buttons
    d.rounded_rectangle([60, 300, 260, 342], radius=10, fill=TEAL)
    text_bold(d, (100, 312), "Submit Complaint", fill=WHITE, size=14)
    d.rounded_rectangle([280, 300, 440, 342], radius=10, outline=WHITE, width=2)
    text_bold(d, (310, 312), "Track Ticket", fill=WHITE, size=14)

    # Stats bar
    d.rectangle([0, H-100, W, H], fill=(255,255,255,30))
    d.line([(0, H-100), (W, H-100)], fill=(100,130,160), width=1)
    stats = [("2,847+", "Complaints Filed"), ("94%", "Resolution Rate"), ("30 sec", "AI Review Time"), ("5 Banks", "Integrated")]
    for i, (val, label) in enumerate(stats):
        sx = 80 + i * 210
        text_bold(d, (sx, H-80), val,   fill=TEAL_LIGHT, size=22)
        text_safe(d, (sx, H-50), label, fill=(160,200,220), size=12)

    # Mock phone frame (right side)
    card(d, 600, 80, 240, 420)
    d.rectangle([600, 80, 840, 500], fill=(240,244,248))
    d.rounded_rectangle([600, 80, 840, 500], radius=16, fill=(240,244,248))
    # mini dashboard inside phone
    d.rounded_rectangle([620, 100, 820, 140], radius=6, fill=NAVY)
    text_safe(d, (636, 112), "GrievanceIQ Admin", fill=WHITE, size=9)
    for j, (val, clr) in enumerate([("2847",TEAL),("341",AMBER),("128",GREEN)]):
        jx = 624 + j*74
        d.rounded_rectangle([jx, 154, jx+64, 210], radius=6, fill=clr)
        text_bold(d, (jx+8, 168), val, fill=WHITE, size=14)
    # mini bar chart
    mini_data = [40, 60, 50, 75, 65, 80, 70]
    for j, v in enumerate(mini_data):
        bx = 624 + j*28
        bh2 = int(v * 0.6)
        d.rounded_rectangle([bx, 290-bh2, bx+20, 290], radius=3, fill=TEAL)
    text_safe(d, (628, 304), "Monthly Trend", fill=MID_GRAY, size=8)

    img.save(f"{OUT}/img_05_hero.png")
    print("img_05 saved")


if __name__ == "__main__":
    img_01()
    img_02()
    img_03()
    img_04()
    img_05()
    print("All 5 images generated successfully!")
