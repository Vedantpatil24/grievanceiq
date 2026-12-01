"""
GrievanceIQ — Palette Preview Generator
Shows all 3 options applied to the SAME screen layout (Dashboard)
so the user can compare apples-to-apples.
"""
from PIL import Image, ImageDraw
import os

OUT = "G:/Mini_project/generated_images"
os.makedirs(OUT, exist_ok=True)
W, H = 1100, 660

# ── Font helper ──────────────────────────────────────────────────────────────
def fnt(size, bold=False):
    from PIL import ImageFont
    names = (["arialbd.ttf","Arial Bold.ttf"] if bold else []) + ["arial.ttf","Arial.ttf","DejaVuSans.ttf"]
    for n in names:
        try: return ImageFont.truetype(n, size)
        except: pass
    return ImageFont.load_default()

def t(d, xy, text, fill, size=12, bold=False):
    d.text(xy, str(text), fill=fill, font=fnt(size, bold))

def rr(d, box, fill, r=8, outline=None, ow=1):
    d.rounded_rectangle(box, radius=r, fill=fill,
                         outline=outline, width=ow if outline else 0)

def grad(img, x1,y1,x2,y2, c1, c2, vertical=True):
    d = ImageDraw.Draw(img)
    steps = (y2-y1) if vertical else (x2-x1)
    for i in range(max(steps,1)):
        ratio = i/max(steps,1)
        col = tuple(int(c1[j]*(1-ratio)+c2[j]*ratio) for j in range(3))
        if vertical: d.line([(x1,y1+i),(x2,y1+i)], fill=col)
        else:        d.line([(x1+i,y1),(x1+i,y2)], fill=col)

# ── Draw a full dashboard in any theme ──────────────────────────────────────
def draw_dashboard(theme, filename, title):
    BG        = theme["bg"]
    CARD      = theme["card"]
    NAV       = theme["nav"]
    ACCENT    = theme["accent"]
    ACC_DK    = theme["accent_dark"]
    TEXT      = theme["text"]
    MUTED     = theme["muted"]
    BORDER    = theme["border"]
    BADGE_OK  = theme["badge_ok"]
    BADGE_WRN = theme["badge_warn"]
    BADGE_ALT = theme["badge_alt"]
    SIDEBAR   = theme["sidebar"]
    SIDE_ACT  = theme["sidebar_active"]
    SIDE_TXT  = theme["sidebar_text"]

    img = Image.new("RGB", (W, H), BG)
    d   = ImageDraw.Draw(img)

    # ── SIDEBAR ──────────────────────────────────────────────────────────────
    d.rectangle([0, 0, 210, H], fill=SIDEBAR)
    # Logo
    rr(d, [14,14,196,52], fill=ACCENT, r=8)
    t(d, (22,22), "⚖  GrievanceIQ", fill=CARD, size=13, bold=True)

    menus = [("⊞  Dashboard", True), ("📋  Complaints", False),
             ("👮  Officers", False), ("📊  Analytics", False),
             ("⚙  Settings", False)]
    for i,(label,active) in enumerate(menus):
        y = 70 + i*52
        if active:
            rr(d, [8,y,202,y+38], fill=SIDE_ACT, r=7)
            t(d, (18,y+9), label, fill=CARD, size=12, bold=True)
        else:
            t(d, (18,y+9), label, fill=SIDE_TXT, size=12)

    t(d, (16,H-22), "v2.0  GrievanceIQ", fill=SIDE_TXT, size=9)

    # ── TOPBAR ───────────────────────────────────────────────────────────────
    d.rectangle([210,0,W,54], fill=CARD)
    d.line([(210,54),(W,54)], fill=BORDER, width=1)
    t(d, (228,10), "Admin Dashboard", fill=TEXT, size=20, bold=True)
    t(d, (228,36), "Tuesday, 28 Oct 2026", fill=MUTED, size=10)
    rr(d, [W-130,12,W-72,42], fill=BG, r=7, outline=BORDER, ow=1)
    t(d, (W-122,19), "🔔  3 alerts", fill=TEXT, size=10)
    rr(d, [W-58,10,W-10,44], fill=ACCENT, r=17)
    t(d, (W-47,16), "A", fill=CARD, size=18, bold=True)

    # ── KPI CARDS ────────────────────────────────────────────────────────────
    kpis = [
        ("Total Complaints", "2,847", "+12%",  BADGE_OK),
        ("Pending Review",   "341",   "-5%",   BADGE_WRN),
        ("Resolved Today",   "128",   "+28%",  BADGE_OK),
        ("Avg Resolution",   "3.2d",  "-0.4",  BADGE_ALT),
    ]
    for i,(label,val,chg,bc) in enumerate(kpis):
        x = 226 + i*220
        # shadow
        rr(d,[x+3,70,x+207,163], fill=BORDER, r=9)
        rr(d,[x,67,x+204,160], fill=CARD, r=9, outline=BORDER, ow=1)
        # left accent stripe
        d.rectangle([x,67,x+5,160], fill=ACCENT)
        t(d,(x+14,79),  label, fill=MUTED,  size=9)
        t(d,(x+14,98),  val,   fill=TEXT,   size=26, bold=True)
        rr(d,[x+14,138,x+80,154], fill=bc, r=5)
        t(d,(x+20,140), chg+" this wk", fill=CARD, size=8, bold=True)

    # ── BAR CHART ────────────────────────────────────────────────────────────
    rr(d,[222,175,680,395], fill=CARD, r=9, outline=BORDER, ow=1)
    t(d,(240,190), "Monthly Complaint Volume", fill=TEXT, size=13, bold=True)
    bars   = [110,155,140,200,175,230,195]
    months = ["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    for i,(v,m) in enumerate(zip(bars,months)):
        bx = 246 + i*58
        bh = int((v/230)*150)
        rr(d,[bx,370-bh,bx+42,370], fill=ACCENT if i<6 else ACC_DK, r=4)
        t(d,(bx+6,374), m, fill=MUTED, size=8)
    for v,py in [(200,225),(100,298),(0,370)]:
        d.line([(236,py),(666,py)], fill=BORDER, width=1)
        t(d,(218,py-6), str(v), fill=MUTED, size=8)

    # ── STATUS DONUT ─────────────────────────────────────────────────────────
    rr(d,[692,175,1084,395], fill=CARD, r=9, outline=BORDER, ow=1)
    t(d,(710,190), "Status Breakdown", fill=TEXT, size=13, bold=True)
    slices = [(0.45,ACCENT),(0.32,BADGE_WRN),(0.23,BADGE_OK)]
    start=-90
    cx2,cy2,r2=850,295,70
    for pct,col in slices:
        end=start+pct*360
        d.pieslice([cx2-r2,cy2-r2,cx2+r2,cy2+r2],start=start,end=end,fill=col)
        start=end
    rr(d,[cx2-32,cy2-32,cx2+32,cy2+32], fill=CARD, r=32)
    t(d,(cx2-20,cy2-10),"2,847", fill=TEXT, size=11, bold=True)

    # Legend
    items=[("Open 45%",ACCENT),("Pending 32%",BADGE_WRN),("Resolved 23%",BADGE_OK)]
    for i,(lbl,col) in enumerate(items):
        ly=228+i*28
        rr(d,[710,ly,724,ly+12], fill=col, r=3)
        t(d,(730,ly), lbl, fill=TEXT, size=10)

    # ── COMPLAINTS TABLE ─────────────────────────────────────────────────────
    rr(d,[222,408,1084,640], fill=CARD, r=9, outline=BORDER, ow=1)
    t(d,(240,422), "Recent Complaints", fill=TEXT, size=13, bold=True)
    t(d,(W-110,422), "View all →", fill=ACCENT, size=10, bold=True)

    # header row
    d.rectangle([222,444,1084,464], fill=BG)
    for lbl,xx in [("Token",240),("Bank",390),("Category",510),("Priority",660),("Status",790),("Date",920)]:
        t(d,(xx,449), lbl, fill=MUTED, size=9, bold=True)

    rows=[
        ("GRV-2026-00128","HDFC","UPI Failure","High","Pending","25 Oct",BADGE_WRN),
        ("GRV-2026-00127","SBI","ATM Failure","Medium","Resolved","24 Oct",BADGE_OK),
        ("GRV-2026-00126","ICICI","Card Block","Critical","Escalated","24 Oct",BADGE_ALT),
        ("GRV-2026-00125","Axis","Loan Query","Low","Open","23 Oct",ACCENT),
    ]
    for i,(tok,bank,cat,pri,sts,date,sc) in enumerate(rows):
        ry=470+i*40
        if i%2==0: d.rectangle([223,ry,1083,ry+38], fill=BG)
        d.line([(223,ry+38),(1083,ry+38)], fill=BORDER, width=1)
        t(d,(240,ry+11), tok,  fill=ACC_DK, size=10, bold=True)
        t(d,(390,ry+11), bank, fill=TEXT,   size=10)
        t(d,(510,ry+11), cat,  fill=TEXT,   size=10)
        t(d,(660,ry+11), pri,  fill=MUTED,  size=10)
        rr(d,[790,ry+9,890,ry+29], fill=sc, r=5)
        t(d,(800,ry+12), sts,  fill=CARD,   size=9, bold=True)
        t(d,(920,ry+11), date, fill=MUTED,  size=10)

    # ── PALETTE LABEL (bottom watermark) ─────────────────────────────────────
    rr(d,[0,H-26,W,H], fill=NAV, r=0)
    t(d,(20,H-19), title, fill=CARD, size=11, bold=True)
    t(d,(W-300,H-19), f"bg:{BG}  accent:{ACCENT}  text:{TEXT}", fill=MUTED, size=9)

    img.save(f"{OUT}/{filename}")
    print(f"Saved {filename}")


# ════════════════════════════════════════════════════════════════════════════
# OPTION A — Warm Alabaster + Terracotta
# ════════════════════════════════════════════════════════════════════════════
THEME_A = dict(
    bg           = (251,249,245),   # #FBF9F5 warm alabaster
    card         = (255,255,255),   # white
    nav          = ( 44, 40, 37),   # #2C2825 espresso
    sidebar      = ( 44, 40, 37),   # espresso
    sidebar_active=(201,123, 99),   # terracotta
    sidebar_text  =(152,140,132),   # stone muted
    accent       = (201,123, 99),   # #C97B63 terracotta
    accent_dark  = (181, 90, 70),   # deeper terracotta
    text         = ( 44, 40, 37),   # espresso
    muted        = (120,113,108),   # warm stone
    border       = (230,223,213),   # #E6DFD5 soft clay
    badge_ok     = ( 91,138,114),   # muted sage
    badge_warn   = (217,160, 91),   # warm ochre
    badge_alt    = (181, 90, 70),   # deep terracotta
)

# ════════════════════════════════════════════════════════════════════════════
# OPTION B — Parchment & Bronze
# ════════════════════════════════════════════════════════════════════════════
THEME_B = dict(
    bg           = (247,242,234),   # #F7F2EA parchment
    card         = (255,255,255),
    nav          = ( 26, 22, 18),   # near-black espresso
    sidebar      = ( 26, 22, 18),
    sidebar_active=(122, 92, 58),   # vintage bronze
    sidebar_text  =(130,120,108),
    accent       = (122, 92, 58),   # #7A5C3A bronze
    accent_dark  = ( 96, 68, 36),
    text         = ( 26, 22, 18),
    muted        = (130,118,108),
    border       = (220,212,198),
    badge_ok     = ( 96,123,117),   # dusty teal-sage
    badge_warn   = (184,150, 58),   # warm brass
    badge_alt    = ( 96, 68, 36),   # dark bronze
)

# ════════════════════════════════════════════════════════════════════════════
# OPTION C — Champagne & Slate
# ════════════════════════════════════════════════════════════════════════════
THEME_C = dict(
    bg           = (249,247,243),   # #F9F7F3 champagne white
    card         = (255,255,255),
    nav          = ( 61, 56, 53),   # graphite
    sidebar      = ( 45, 40, 37),   # dark graphite
    sidebar_active=(139,125,110),   # slate tan
    sidebar_text  =(158,150,144),
    accent       = (139,125,110),   # #8B7D6E slate tan
    accent_dark  = (109, 95, 80),
    text         = ( 61, 56, 53),
    muted        = (158,150,144),
    border       = (232,226,216),   # warm linen
    badge_ok     = (122,139,106),   # dusty olive
    badge_warn   = (196,168,122),   # muted sand
    badge_alt    = (109, 95, 80),   # deeper slate
)

draw_dashboard(THEME_A, "preview_A_alabaster_terracotta.png",
               "Option A — Warm Alabaster + Terracotta  |  Calm, editorial, boutique banking")
draw_dashboard(THEME_B, "preview_B_parchment_bronze.png",
               "Option B — Parchment & Bronze  |  Dark executive, premium feel")
draw_dashboard(THEME_C, "preview_C_champagne_slate.png",
               "Option C — Champagne & Slate  |  Ultra-minimal, invisible chrome")

print("\nAll 3 palette previews done!")
