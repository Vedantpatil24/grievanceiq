"""
GrievanceIQ – Warm Palette UI Mockup Generator
Palette: Amber / Sand / Charcoal / Copper  (NO teal or green)
"""
from PIL import Image, ImageDraw, ImageFilter
import math, random

OUT = "G:/Mini_project/generated_images"

# ── Palette ─────────────────────────────────────────────────────────────────
SAND        = (250, 245, 239)   # main page bg
SAND_DARK   = (240, 232, 220)   # slightly deeper sand
CARD_BG     = (255, 255, 255)
CHARCOAL    = ( 30,  30,  30)   # deep text
CHARCOAL_MID= ( 70,  70,  70)
MUTED       = (160, 150, 140)
AMBER       = (255, 160,   0)   # primary accent
AMBER_DARK  = (200, 120,   0)
AMBER_LIGHT = (255, 220, 130)
COPPER      = (180,  80,  20)   # secondary accent
WARM_RED    = (210,  55,  40)   # danger / high priority
GOLD        = (212, 170,   0)   # warning
DARK_BG     = ( 28,  22,  18)   # dark sidebar / hero bg
DARK_CARD   = ( 42,  34,  26)
OFF_WHITE   = (240, 235, 225)
ORANGE      = (255, 105,  40)   # CTA buttons

W, H = 960, 600

# ── Helpers ──────────────────────────────────────────────────────────────────
def font(size=12):
    from PIL import ImageFont
    for name in ["arialbd.ttf","arial.ttf","Arial Bold.ttf","Arial.ttf"]:
        try: return ImageFont.truetype(name, size)
        except: pass
    return ImageFont.load_default()

def font_r(size=12):
    from PIL import ImageFont
    for name in ["arial.ttf","Arial.ttf","DejaVuSans.ttf"]:
        try: return ImageFont.truetype(name, size)
        except: pass
    return ImageFont.load_default()

def txt(draw, xy, text, fill=CHARCOAL, size=13, bold=False):
    f = font(size) if bold else font_r(size)
    draw.text(xy, text, fill=fill, font=f)

def rr(draw, box, fill, radius=10, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                            outline=outline, width=width if outline else 0)

def shadow_card(draw, x, y, w, h, r=12):
    draw.rounded_rectangle([x+4,y+4,x+w+4,y+h+4], radius=r,
                            fill=(200,190,180))
    draw.rounded_rectangle([x,y,x+w,y+h], radius=r, fill=CARD_BG)

def gradient_rect(img, x1, y1, x2, y2, col_top, col_bot):
    """Vertical gradient fill."""
    d = ImageDraw.Draw(img)
    for row in range(y1, y2):
        t = (row - y1) / max(y2 - y1, 1)
        r = int(col_top[0]*(1-t) + col_bot[0]*t)
        g = int(col_top[1]*(1-t) + col_bot[1]*t)
        b = int(col_top[2]*(1-t) + col_bot[2]*t)
        d.line([(x1,row),(x2,row)], fill=(r,g,b))

def progress_ring(draw, cx, cy, r, pct, fg, bg=(220,210,200), thickness=14):
    draw.arc([cx-r, cy-r, cx+r, cy+r], start=-90, end=270, fill=bg, width=thickness)
    end_angle = -90 + pct*360
    draw.arc([cx-r, cy-r, cx+r, cy+r], start=-90, end=end_angle, fill=fg, width=thickness)

# ═══════════════════════════════════════════════════════════════════════════════
# IMG 01 — Admin Dashboard (Warm Data Hub style)
# ═══════════════════════════════════════════════════════════════════════════════
def img_01():
    img = Image.new("RGB", (W,H), SAND)
    d   = ImageDraw.Draw(img)

    # ── Sidebar (dark charcoal) ──────────────────────────────────────────────
    d.rectangle([0,0,200,H], fill=DARK_BG)
    # logo strip
    gradient_rect(img, 0,0,200,64, AMBER_DARK, COPPER)
    WHITE = OFF_WHITE
    txt(d,(18,10),"⚖", fill=WHITE, size=32, bold=True)
    txt(d,(58,14),"Grievance", fill=OFF_WHITE, size=14, bold=True)
    txt(d,(58,32),"IQ", fill=AMBER, size=14, bold=True)

    menu_items = [("⊞","Dashboard",True),("📋","Complaints",False),
                  ("👮","Officers",False),("📊","Analytics",False),
                  ("⚙","Settings",False)]
    for i,(ico,label,active) in enumerate(menu_items):
        y = 80 + i*52
        if active:
            rr(d,[4,y-4,196,y+36], fill=AMBER_DARK, radius=8)
            txt(d,(18,y+4), ico+" "+label, fill=OFF_WHITE, size=13, bold=True)
        else:
            txt(d,(18,y+4), ico+" "+label, fill=MUTED, size=12)

    # version tag bottom
    txt(d,(14,H-22), "v2.0  GrievanceIQ", fill=MUTED, size=9)

    # ── Top header ──────────────────────────────────────────────────────────
    d.rectangle([200,0,W,56], fill=CARD_BG)
    d.line([(200,56),(W,56)], fill=SAND_DARK, width=1)
    txt(d,(220,14), "Admin Dashboard", fill=CHARCOAL, size=22, bold=True)
    txt(d,(220,38), "Tuesday, 27 Oct 2026", fill=MUTED, size=11)
    # Notification & avatar
    rr(d,[W-120,12,W-70,44], fill=SAND_DARK, radius=8)
    txt(d,(W-112,20), "🔔 3", fill=CHARCOAL, size=13)
    rr(d,[W-56,10,W-10,46], fill=AMBER, radius=18)
    txt(d,(W-46,18), "A", fill=CARD_BG, size=18, bold=True)

    # ── KPI Cards ───────────────────────────────────────────────────────────
    kpis = [
        ("Total Complaints","2,847","+12% ↑",AMBER),
        ("Pending Review",  "341",  "-5% ↓", COPPER),
        ("Resolved Today",  "128",  "+28% ↑",AMBER_DARK),
        ("Avg Resolution",  "3.2d", "-0.4 ↓",GOLD),
    ]
    for i,(label,val,trend,clr) in enumerate(kpis):
        cx = 216 + i*184
        shadow_card(d, cx, 68, 172, 96)
        # color accent bar on left
        d.rectangle([cx,68,cx+5,68+96], fill=clr)
        txt(d,(cx+16,82),  label, fill=MUTED,     size=10)
        txt(d,(cx+16,102), val,   fill=CHARCOAL,  size=26, bold=True)
        rr(d,[cx+16,144,cx+80,158], fill=clr, radius=6)
        txt(d,(cx+22,146), trend, fill=CARD_BG, size=9, bold=True)

    # ── Bar chart ───────────────────────────────────────────────────────────
    shadow_card(d, 216, 180, 445, 215)
    txt(d,(234,194), "Monthly Complaint Volume", fill=CHARCOAL, size=13, bold=True)
    bars   = [110,155,140,200,180,230,195]
    months = ["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    for i,(v,m) in enumerate(zip(bars,months)):
        bx  = 240 + i*56
        bh  = int((v/230)*140)
        clr = AMBER if i<6 else COPPER
        rr(d,[bx,370-bh,bx+38,370], fill=SAND_DARK, radius=4)
        rr(d,[bx,370-bh,bx+38,370], fill=clr,       radius=4)
        txt(d,(bx+6,374), m, fill=MUTED, size=8)
    # y-axis labels
    for v,y in [(200,232),(100,301),(0,370)]:
        txt(d,(218,y-6), str(v), fill=MUTED, size=8)
        d.line([(236,y),(650,y)], fill=SAND_DARK, width=1)

    # ── Progress rings (donut style) ────────────────────────────────────────
    shadow_card(d, 672, 180, 262, 215)
    txt(d,(690,194), "Status Distribution", fill=CHARCOAL, size=13, bold=True)
    rings_data = [
        (0.45, AMBER,     "Open",     172, 285),
        (0.35, COPPER,    "Resolved", 752, 285),
        (0.20, WARM_RED,  "Breached", 462, 340),
    ]
    # single donut at center
    cx2,cy2,r2 = 800, 290, 56
    start=-90
    for pct,clr,_,_,_ in rings_data:
        end=start+pct*360
        d.pieslice([cx2-r2,cy2-r2,cx2+r2,cy2+r2], start=start, end=end, fill=clr)
        start=end
    d.ellipse([cx2-26,cy2-26,cx2+26,cy2+26], fill=CARD_BG)
    txt(d,(cx2-18,cy2-10), "2847", fill=CHARCOAL, size=11, bold=True)
    # legend
    for i,(pct,clr,label,_,_) in enumerate(rings_data):
        ly = 228 + i*26
        d.rectangle([690,ly,700,ly+10], fill=clr)
        txt(d,(706,ly), f"{label}  {int(pct*100)}%", fill=CHARCOAL, size=10)

    # ── Recent Complaints table ──────────────────────────────────────────────
    shadow_card(d, 216, 410, 718, 170)
    txt(d,(234,424), "Recent Complaints", fill=CHARCOAL, size=13, bold=True)
    headers = ["Token","Bank","Category","Priority","Status"]
    hx      = [240,370,490,620,700]
    for hdr,hxx in zip(headers,hx):
        txt(d,(hxx,444), hdr, fill=MUTED, size=9, bold=True)
    d.line([(234,458),(920,458)], fill=SAND_DARK, width=1)
    rows = [
        ("GRV-2026-00128","HDFC","UPI Failure",  "High",    "Pending",  COPPER, GOLD),
        ("GRV-2026-00127","SBI", "ATM Failure",  "Medium",  "Resolved", AMBER,  AMBER_DARK),
        ("GRV-2026-00126","ICICI","Card Block",  "Critical","Escalated",WARM_RED,WARM_RED),
    ]
    for i,(tok,bank,cat,pri,status,pc,sc) in enumerate(rows):
        ry = 468 + i*38
        d.line([(234,ry+36),(920,ry+36)], fill=SAND_DARK, width=1)
        txt(d,(240,ry+10), tok,    fill=AMBER_DARK, size=10, bold=True)
        txt(d,(370,ry+10), bank,   fill=CHARCOAL,   size=10)
        txt(d,(490,ry+10), cat,    fill=CHARCOAL,   size=10)
        rr(d,[620,ry+8,690,ry+26], fill=pc, radius=6)
        txt(d,(628,ry+10), pri,    fill=CARD_BG,    size=9,  bold=True)
        rr(d,[700,ry+8,800,ry+26], fill=sc, radius=6)
        txt(d,(710,ry+10), status, fill=CARD_BG,    size=9,  bold=True)

    img.save(f"{OUT}/warm_01_dashboard.png")
    print("✓ warm_01_dashboard.png")

# ═══════════════════════════════════════════════════════════════════════════════
# IMG 02 — Submit Complaint Form
# ═══════════════════════════════════════════════════════════════════════════════
def img_02():
    img = Image.new("RGB", (W,H), SAND)
    d   = ImageDraw.Draw(img)

    # header
    gradient_rect(img, 0,0,W,64, DARK_BG, (50,38,28))
    txt(d,(28,18), "⚖ GrievanceIQ", fill=OFF_WHITE, size=20, bold=True)
    for i,nav in enumerate(["Home","Submit Complaint","Track","About"]):
        nx = 240 + i*140
        if i==1:
            d.line([(nx,54),(nx+len(nav)*8,54)], fill=AMBER, width=2)
            txt(d,(nx,22), nav, fill=AMBER, size=13, bold=True)
        else:
            txt(d,(nx,22), nav, fill=MUTED, size=13)

    # hero banner
    gradient_rect(img, 0,64,W,200, AMBER_DARK, COPPER)
    txt(d,(52,90),  "File Your Banking Complaint", fill=OFF_WHITE,  size=30, bold=True)
    txt(d,(52,136), "AI-powered · RBI-compliant · Resolved in under 24 hours", fill=AMBER_LIGHT, size=14)

    # form card
    shadow_card(d, 40, 188, 520, 390)
    txt(d,(60,206), "Submit Complaint", fill=CHARCOAL, size=17, bold=True)
    d.line([(60,228),(540,228)], fill=SAND_DARK, width=1)

    # form fields
    fields = [
        ("Select Your Bank",        248, True),
        ("Service / Complaint Type",308, True),
        ("Disputed Amount (₹)",     368, False),
        ("Transaction Date",        428, False),
    ]
    for label,fy,dropdown in fields:
        txt(d,(60,fy), label, fill=MUTED, size=10)
        rr(d,[60,fy+14,540,fy+42], fill=SAND, radius=8, outline=SAND_DARK, width=1)
        if dropdown:
            txt(d,(510,fy+22), "▾", fill=MUTED, size=14)

    # description box
    txt(d,(60,488), "Describe Your Issue", fill=MUTED, size=10)
    rr(d,[60,502,540,548], fill=SAND, radius=8, outline=SAND_DARK, width=1)

    # submit button
    rr(d,[60,558,300,586], fill=AMBER_DARK, radius=10)
    txt(d,(120,565), "Submit Complaint →", fill=CARD_BG, size=14, bold=True)

    # trust badges (right side)
    badges = [
        ("🔒","100% Encrypted","Bank-grade SSL security"),
        ("⚡","30s AI Triage", "Instant category & priority"),
        ("📋","Tracking Token","RBI-compliant grievance ID"),
        ("📞","24/7 Support",  "Dedicated helpdesk team"),
    ]
    for i,(ico,title,sub) in enumerate(badges):
        by = 200 + i*96
        shadow_card(d, 580, by, 360, 80)
        d.rectangle([580,by,586,by+80], fill=AMBER)
        txt(d,(600,by+14), ico+" "+title, fill=CHARCOAL, size=14, bold=True)
        txt(d,(600,by+44), sub,           fill=MUTED,    size=11)

    img.save(f"{OUT}/warm_02_submit.png")
    print("✓ warm_02_submit.png")

# ═══════════════════════════════════════════════════════════════════════════════
# IMG 03 — Complaint Tracker
# ═══════════════════════════════════════════════════════════════════════════════
def img_03():
    img = Image.new("RGB", (W,H), SAND)
    d   = ImageDraw.Draw(img)

    gradient_rect(img, 0,0,W,64, DARK_BG,(50,38,28))
    txt(d,(28,18), "⚖ GrievanceIQ  —  Track Complaint", fill=OFF_WHITE, size=18, bold=True)

    # search bar
    shadow_card(d, 36, 72, W-72, 60)
    rr(d,[56,84,610,112], fill=SAND, radius=8, outline=SAND_DARK, width=1)
    txt(d,(70,92), "Enter Token:  GRV-2026-00128", fill=MUTED, size=13)
    rr(d,[626,84,830,112], fill=AMBER_DARK, radius=8)
    txt(d,(680,92), "🔍  Track Now", fill=CARD_BG, size=14, bold=True)

    # complaint info card
    shadow_card(d, 36, 148, 560, 110)
    d.rectangle([36,148,44,258], fill=AMBER)
    txt(d,(56,160), "GRV-2026-00128", fill=AMBER_DARK, size=18, bold=True)
    txt(d,(56,192), "HDFC Bank  ·  UPI Payment Failure  ·  ₹ 4,500.00", fill=CHARCOAL, size=12)
    txt(d,(56,216), "Filed: 25 Oct 2026   Officer: Pooja Sharma, Card Disputes", fill=MUTED, size=11)
    rr(d,[380,160,540,186], fill=GOLD, radius=8)
    txt(d,(404,165), "⏳  Under Review", fill=CARD_BG, size=11, bold=True)

    # SLA card
    shadow_card(d, 612, 148, 322, 110)
    d.rectangle([612,148,620,258], fill=WARM_RED)
    txt(d,(632,162), "SLA Deadline", fill=MUTED, size=11)
    txt(d,(632,182), "29 Oct 2026", fill=WARM_RED, size=22, bold=True)
    txt(d,(632,216), "2 days remaining", fill=GOLD, size=12)
    rr(d,[632,236,900,248], fill=SAND_DARK, radius=4)
    rr(d,[632,236,760,248], fill=GOLD,      radius=4)

    # Timeline
    shadow_card(d, 36, 272, 898, 90)
    txt(d,(56,284), "Milestone Timeline", fill=CHARCOAL, size=13, bold=True)
    milestones = [
        ("Submitted",       "25 Oct","done"),
        ("AI Validated",    "25 Oct","done"),
        ("Categorized",     "25 Oct","done"),
        ("Assigned",        "25 Oct","done"),
        ("Under Review",    "26 Oct","active"),
        ("Resolution",      "—",     "pending"),
        ("Closed",          "—",     "pending"),
    ]
    for i,(label,date,state) in enumerate(milestones):
        cx = 76 + i*120
        clr = AMBER_DARK if state=="done" else (GOLD if state=="active" else SAND_DARK)
        if i>0:
            lclr = AMBER_DARK if milestones[i-1][2]=="done" else SAND_DARK
            d.line([(cx-108,316),(cx-12,316)], fill=lclr, width=2)
        d.ellipse([cx-14,302,cx+14,330], fill=clr)
        mark = "✓" if state=="done" else ("●" if state=="active" else "")
        if mark: txt(d,(cx-5,308), mark, fill=CARD_BG, size=11, bold=True)
        txt(d,(cx-28,336), label, fill=CHARCOAL if state!="pending" else MUTED, size=8)
        txt(d,(cx-12,350), date,  fill=MUTED, size=8)

    # Activity log
    shadow_card(d, 36, 374, 898, 82)
    txt(d,(56,388), "Latest Update", fill=CHARCOAL, size=13, bold=True)
    txt(d,(56,412), "Dispute raised with NPCI. Expected resolution within 48 hrs. Provisional credit of ₹4,500 initiated.", fill=CHARCOAL, size=11)
    txt(d,(56,438), "— Pooja Sharma  ·  26 Oct 2026, 10:32 AM", fill=MUTED, size=10)
    rr(d,[770,386,920,408], fill=AMBER, radius=6)
    txt(d,(788,390), "Download PDF", fill=CARD_BG, size=10, bold=True)

    # Message composer
    shadow_card(d, 36, 468, 898, 118)
    txt(d,(56,480), "Send Message to Officer", fill=CHARCOAL, size=13, bold=True)
    rr(d,[56,500,800,548], fill=SAND, radius=8, outline=SAND_DARK, width=1)
    txt(d,(72,518), "Type your message...", fill=MUTED, size=12)
    rr(d,[816,500,930,548], fill=AMBER_DARK, radius=8)
    txt(d,(828,516), "Send →", fill=CARD_BG, size=12, bold=True)

    img.save(f"{OUT}/warm_03_tracker.png")
    print("✓ warm_03_tracker.png")

# ═══════════════════════════════════════════════════════════════════════════════
# IMG 04 — Predictive Intelligence
# ═══════════════════════════════════════════════════════════════════════════════
def img_04():
    img = Image.new("RGB", (W,H), SAND)
    d   = ImageDraw.Draw(img)

    gradient_rect(img, 0,0,W,64, DARK_BG,(50,38,28))
    txt(d,(28,18), "⚖ GrievanceIQ  —  Predictive Intelligence", fill=OFF_WHITE, size=18, bold=True)

    # ── Health score ─────────────────────────────────────────────────────────
    shadow_card(d, 36, 72, 280, 220)
    txt(d,(56,88), "Overall Bank Health", fill=MUTED, size=11)
    progress_ring(d, 176, 178, 76, 0.785, fg=AMBER_DARK, bg=SAND_DARK, thickness=18)
    txt(d,(152,160), "78.5", fill=CHARCOAL, size=28, bold=True)
    txt(d,(154,196), "/ 100", fill=MUTED,   size=12)
    txt(d,(56,262), "▲ +2.3 vs last month", fill=AMBER_DARK, size=11, bold=True)

    # ── Rate cards ───────────────────────────────────────────────────────────
    rates = [
        ("Resolution Rate", "85%", 0.85, AMBER_DARK),
        ("SLA Compliance",  "92%", 0.92, COPPER),
        ("Reopen Rate",     "7%",  0.07, WARM_RED),
    ]
    for i,(label,val,pct,clr) in enumerate(rates):
        cx = 332 + i*212
        shadow_card(d, cx, 72, 196, 100)
        d.rectangle([cx,72,cx+6,172], fill=clr)
        txt(d,(cx+18,88),  label, fill=MUTED,    size=10)
        txt(d,(cx+18,108), val,   fill=clr,      size=32, bold=True)
        # mini progress bar
        rr(d,[cx+18,158,cx+172,168], fill=SAND_DARK, radius=4)
        rr(d,[cx+18,158,cx+18+int(pct*154),168], fill=clr, radius=4)

    # ── Trend line chart ─────────────────────────────────────────────────────
    shadow_card(d, 36, 308, 560, 220)
    txt(d,(56,324), "Complaint Volume Trend", fill=CHARCOAL, size=13, bold=True)
    series_open = [120,135,115,140,125,110,98]
    series_res  = [95, 88, 100,110,98, 95, 82]
    months      = ["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    chart_y_top, chart_y_bot = 348, 490
    for series,clr,label in [(series_open,AMBER_DARK,"Open"),(series_res,COPPER,"Resolved")]:
        pts=[]
        for j,v in enumerate(series):
            px = 60 + j*72
            py = chart_y_bot - int((v/150)*(chart_y_bot-chart_y_top))
            pts.append((px,py))
        for j in range(len(pts)-1):
            d.line([pts[j],pts[j+1]], fill=clr, width=2)
        for p in pts:
            d.ellipse([p[0]-5,p[1]-5,p[0]+5,p[1]+5], fill=clr, outline=CARD_BG, width=2)
    for j,m in enumerate(months):
        txt(d,(52+j*72,494), m, fill=MUTED, size=8)
    # grid lines
    for v,py in [(150,chart_y_top),(100,chart_y_top+int((50/150)*(chart_y_bot-chart_y_top))),(50,chart_y_top+int((100/150)*(chart_y_bot-chart_y_top)))]:
        d.line([(46,py),(580,py)], fill=SAND_DARK, width=1)
        txt(d,(36,py-6), str(v), fill=MUTED, size=8)
    # legend
    d.rectangle([60,510,76,520], fill=AMBER_DARK); txt(d,(80,510),"Open", fill=MUTED, size=9)
    d.rectangle([140,510,156,520], fill=COPPER);   txt(d,(160,510),"Resolved", fill=MUTED, size=9)

    # ── Early Warnings ────────────────────────────────────────────────────────
    shadow_card(d, 612, 308, 322, 220)
    txt(d,(632,324), "Early Warnings", fill=CHARCOAL, size=13, bold=True)
    warnings = [
        ("⚠  High reopen in ATM dept",   WARM_RED),
        ("⏰  SLA breach risk: 12 tickets",GOLD),
        ("📈  Volume surge incoming",      COPPER),
        ("✔  UPI dept on track",          AMBER_DARK),
    ]
    for i,(msg,clr) in enumerate(warnings):
        wy = 348 + i*46
        rr(d,[630,wy,920,wy+38], fill=SAND_DARK, radius=8)
        d.rectangle([630,wy,636,wy+38], fill=clr)
        txt(d,(646,wy+12), msg, fill=CHARCOAL, size=10, bold=False)

    # ── AI Recommendation ────────────────────────────────────────────────────
    shadow_card(d, 36, 540, 898, 50)
    d.rectangle([36,540,46,590], fill=AMBER_DARK)
    txt(d,(58,548), "🤖 AI Recommendation:", fill=CHARCOAL, size=12, bold=True)
    txt(d,(58,568), "Deploy 2 officers to ATM Disputes. Predicted resolution drops from 4.1 → 1.8 days, avoiding 12 SLA breaches.", fill=CHARCOAL, size=11)

    img.save(f"{OUT}/warm_04_intelligence.png")
    print("✓ warm_04_intelligence.png")

# ═══════════════════════════════════════════════════════════════════════════════
# IMG 05 — Hero Landing Page (Dark Warm)
# ═══════════════════════════════════════════════════════════════════════════════
def img_05():
    img = Image.new("RGB", (W,H), DARK_BG)
    d   = ImageDraw.Draw(img)

    # warm bg gradient
    gradient_rect(img, 0,0,W,H, (28,22,14), (48,30,12))

    # glow circles (decorative, warm tones)
    for (cx,cy,r,clr) in [(720,120,180,(180,80,20)),(100,500,130,(200,140,0)),(900,480,100,(160,60,10))]:
        for dr in range(0,r,6):
            fade = max(0, 20-dr//8)
            d.ellipse([cx-dr,cy-dr,cx+dr,cy+dr], outline=(*clr,fade), width=1)

    # nav bar
    rr(d,[0,0,W,58], fill=(20,15,10), radius=0)
    txt(d,(28,14), "⚖", fill=AMBER, size=24, bold=True)
    txt(d,(62,16), "GrievanceIQ", fill=OFF_WHITE, size=20, bold=True)
    for i,nav in enumerate(["Home","Submit","Track","Admin"]):
        txt(d,(320+i*110,20), nav, fill=MUTED, size=13)
    rr(d,[W-140,12,W-12,46], fill=AMBER_DARK, radius=8)
    txt(d,(W-120,20), "Get Started →", fill=CARD_BG, size=12, bold=True)

    # headline
    txt(d,(60,100), "India's Most Intelligent", fill=OFF_WHITE, size=38, bold=True)
    txt(d,(60,148), "Banking Complaint Portal", fill=AMBER, size=38, bold=True)
    txt(d,(60,210), "AI triage · RBI-compliant SLA · Multilingual · Real-time resolution", fill=MUTED, size=15)

    # CTA buttons
    rr(d,[60,260,310,306], fill=AMBER_DARK, radius=10)
    txt(d,(88,273), "Submit a Complaint  →", fill=CARD_BG, size=15, bold=True)
    rr(d,[328,260,530,306], fill=DARK_BG, radius=10, outline=OFF_WHITE, width=2)
    txt(d,(360,273), "Track Ticket", fill=OFF_WHITE, size=15)

    # stat bar
    gradient_rect(img, 0,H-96,W,H, (40,28,12),(28,18,8))
    d.line([(0,H-96),(W,H-96)], fill=(80,60,30), width=1)
    stats = [("2,847+","Complaints Filed"),("94%","Resolution Rate"),("30 sec","AI Review Time"),("5","Partner Banks")]
    for i,(val,label) in enumerate(stats):
        sx = 80+i*220
        txt(d,(sx,H-78), val,   fill=AMBER, size=26, bold=True)
        txt(d,(sx,H-44), label, fill=MUTED, size=12)

    # phone mockup (right side)
    rr(d,[620,68,920,510], fill=(38,28,18), radius=20)
    rr(d,[628,76,912,502], fill=SAND_DARK,  radius=16)
    # mini header
    gradient_rect(img, 628,76,912,118, DARK_BG,(40,28,12))
    txt(d,(648,88), "⚖ GrievanceIQ Admin", fill=OFF_WHITE, size=9, bold=True)
    # mini KPI cards
    for i,(v,c) in enumerate([("2847",AMBER_DARK),("341",COPPER),("128",GOLD)]):
        px = 638+i*92
        rr(d,[px,126,px+82,182], fill=c, radius=8)
        txt(d,(px+8,138), v, fill=CARD_BG, size=18, bold=True)
        txt(d,(px+8,164), ["Total","Pending","Resolved"][i], fill=CARD_BG, size=8)
    # mini bar chart
    mini_bars=[38,55,44,70,60,78,66]
    for j,v in enumerate(mini_bars):
        bx=638+j*40
        bh=int(v*0.9)
        rr(d,[bx,290-bh,bx+30,290], fill=AMBER_DARK if j<6 else COPPER, radius=3)
    txt(d,(642,298),"Monthly Volume", fill=MUTED, size=8)
    # mini progress rings
    progress_ring(d, 690, 380, 38, 0.85, AMBER_DARK, (180,170,150), thickness=10)
    txt(d,(676,372), "85%", fill=CHARCOAL, size=11, bold=True)
    txt(d,(670,395), "Resolved", fill=MUTED, size=8)
    progress_ring(d, 800, 380, 38, 0.92, COPPER, (180,170,150), thickness=10)
    txt(d,(786,372), "92%", fill=CHARCOAL, size=11, bold=True)
    txt(d,(786,395), "SLA OK", fill=MUTED, size=8)

    img.save(f"{OUT}/warm_05_hero.png")
    print("✓ warm_05_hero.png")


if __name__ == "__main__":
    img_01()
    img_02()
    img_03()
    img_04()
    img_05()
    print("\nAll 5 warm-palette mockups generated!")
