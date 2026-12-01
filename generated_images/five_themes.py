"""
GrievanceIQ — 5 Unique Light-Light Theme Previews
Each has a DIFFERENT color palette AND a DIFFERENT design layout.
No dark colors. No basic blue/red/green. Light + light combinations only.
"""
from PIL import Image, ImageDraw
import os, math

OUT = "G:/Mini_project/generated_images"
os.makedirs(OUT, exist_ok=True)
W, H = 1100, 680

def fnt(size, bold=False):
    from PIL import ImageFont
    names = (["arialbd.ttf","Arial Bold.ttf"] if bold else []) + ["arial.ttf","Arial.ttf","DejaVuSans.ttf"]
    for n in names:
        try: return ImageFont.truetype(n, size)
        except: pass
    return ImageFont.load_default()

def t(d, xy, text, fill, size=12, bold=False):
    d.text(xy, str(text), fill=fill, font=fnt(size, bold))

def rr(d, box, fill, r=10, outline=None, ow=1):
    d.rounded_rectangle(box, radius=r, fill=fill,
                         outline=outline, width=ow if outline else 0)

def grad(img, x1, y1, x2, y2, c1, c2):
    d = ImageDraw.Draw(img)
    steps = max(y2 - y1, 1)
    for i in range(steps):
        ratio = i / steps
        col = tuple(int(c1[j]*(1-ratio) + c2[j]*ratio) for j in range(3))
        d.line([(x1, y1+i), (x2, y1+i)], fill=col)


# ══════════════════════════════════════════════════════════════════════════════
# THEME 1 — "Morning Linen"
# Palette: Warm linen + biscuit + terracotta blush (very desaturated)
# Layout: Rounded pill sidebar, soft shadow cards, no hard borders
# ══════════════════════════════════════════════════════════════════════════════
def theme1():
    BG       = (250, 246, 240)   # warm linen
    CARD     = (255, 253, 249)   # near-white cream
    SIDE     = (245, 239, 230)   # biscuit sidebar (light!)
    ACCENT   = (196, 150, 120)   # muted terracotta blush
    ACC_L    = (230, 210, 195)   # light version
    TEXT     = ( 70,  58,  48)   # warm dark brown (not black)
    MUTED    = (160, 145, 132)   # warm taupe
    BORDER   = (236, 228, 216)   # barely-there border
    OK       = (150, 175, 148)   # sage green (muted)
    WARN     = (204, 170, 110)   # soft ochre
    ALT      = (180, 140, 120)   # dusty sienna

    img = Image.new("RGB", (W, H), BG)
    d   = ImageDraw.Draw(img)

    # Rounded pill sidebar
    rr(d, [12, 12, 196, H-12], fill=SIDE, r=20)

    # Logo inside sidebar
    rr(d, [22, 22, 186, 56], fill=ACCENT, r=12)
    t(d, (30, 31), "GrievanceIQ", fill=CARD, size=13, bold=True)

    # Pill nav items
    menus = [("Dashboard",True),("Complaints",False),("Officers",False),("Analytics",False),("Settings",False)]
    for i,(lbl,active) in enumerate(menus):
        y = 72 + i*56
        if active:
            rr(d, [20, y, 188, y+38], fill=ACCENT, r=19)
            t(d, (34, y+10), lbl, fill=CARD, size=12, bold=True)
        else:
            t(d, (34, y+10), lbl, fill=MUTED, size=12)

    # Top bar (no hard bg, just text)
    t(d, (220, 18), "Good Morning, Admin", fill=MUTED, size=11)
    t(d, (220, 38), "Admin Dashboard", fill=TEXT, size=22, bold=True)
    rr(d, [W-110, 20, W-16, 48], fill=ACC_L, r=14)
    t(d, (W-96, 28), "A  Admin", fill=TEXT, size=11, bold=True)

    # KPI cards — NO border, just soft shadow via layering
    kpis=[("Total","2,847","+12%",OK),("Pending","341","-5%",WARN),("Resolved","128","+28%",OK),("Avg TAT","3.2d","-0.4",ALT)]
    for i,(lbl,val,chg,bc) in enumerate(kpis):
        x = 216 + i*218
        rr(d,[x+4,74,x+208,172], fill=BORDER, r=16)  # shadow
        rr(d,[x,70,x+204,168],   fill=CARD,   r=16)
        rr(d,[x,70,x+204,78],    fill=ACC_L,  r=16)   # top accent strip
        t(d,(x+14,86),  lbl, fill=MUTED, size=9)
        t(d,(x+14,104), val, fill=TEXT,  size=28, bold=True)
        rr(d,[x+14,144,x+82,158], fill=bc, r=8)
        t(d,(x+20,146), chg, fill=CARD, size=9, bold=True)

    # Horizontal bar chart (rotated concept — thinner bars, more breathing room)
    rr(d,[214,184,680,410], fill=CARD, r=16)
    t(d,(234,200), "Complaint Trend", fill=TEXT, size=14, bold=True)
    months=["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    vals=[110,155,138,200,172,225,190]
    for i,(m,v) in enumerate(zip(months,vals)):
        bx=238+i*58
        bh=int((v/225)*150)
        rr(d,[bx,370-bh,bx+36,370], fill=ACC_L, r=5)
        rr(d,[bx,370-bh,bx+36,350-bh+20], fill=ACCENT, r=5)
        t(d,(bx+6,374), m, fill=MUTED, size=8)

    # Donut
    rr(d,[694,184,1082,410], fill=CARD, r=16)
    t(d,(714,200), "Case Status", fill=TEXT, size=14, bold=True)
    slices=[(0.45,ACCENT),(0.32,WARN),(0.23,OK)]
    s=-90; cx,cy,r=880,300,68
    for pct,c in slices:
        e=s+pct*360; d.pieslice([cx-r,cy-r,cx+r,cy+r],start=s,end=e,fill=c); s=e
    rr(d,[cx-30,cy-30,cx+30,cy+30],fill=CARD,r=30)
    t(d,(cx-18,cy-8),"2,847",fill=TEXT,size=10,bold=True)
    for j,(lbl,c) in enumerate([("Open",ACCENT),("Pending",WARN),("Resolved",OK)]):
        rr(d,[714,238+j*28,728,252+j*28],fill=c,r=4)
        t(d,(734,238+j*28), lbl, fill=TEXT, size=10)

    # Table
    rr(d,[214,422,1082,660], fill=CARD, r=16)
    t(d,(234,438), "Recent Complaints", fill=TEXT, size=14, bold=True)
    rows=[("GRV-00128","HDFC","UPI Failure","Pending",WARN),
          ("GRV-00127","SBI","ATM Failure","Resolved",OK),
          ("GRV-00126","ICICI","Card Block","Escalated",ALT),
          ("GRV-00125","Axis","Loan Query","Open",ACCENT)]
    d.line([(234,460),(1070,460)],fill=BORDER,width=1)
    for i,(tok,bank,cat,sts,sc) in enumerate(rows):
        ry=466+i*44
        t(d,(240,ry+10),tok,fill=ACCENT,size=10,bold=True)
        t(d,(410,ry+10),bank,fill=TEXT,size=10)
        t(d,(560,ry+10),cat,fill=TEXT,size=10)
        rr(d,[820,ry+8,930,ry+28],fill=sc,r=8)
        t(d,(832,ry+11),sts,fill=CARD,size=9,bold=True)
        d.line([(234,ry+40),(1070,ry+40)],fill=BORDER,width=1)

    # Label
    t(d,(220,H-18),"Theme 1 — Morning Linen  |  Warm linen + terracotta blush + sage  |  Rounded pill sidebar",fill=MUTED,size=9)
    img.save(f"{OUT}/theme1_morning_linen.png"); print("Saved theme1")


# ══════════════════════════════════════════════════════════════════════════════
# THEME 2 — "Soft Chalk & Oat"
# Palette: Chalk white + pale oat + warm sand accent (very low contrast)
# Layout: NO sidebar — horizontal top nav, full-width content, editorial feel
# ══════════════════════════════════════════════════════════════════════════════
def theme2():
    BG    = (252, 251, 248)   # chalk white
    CARD  = (255, 255, 255)
    NAV   = (248, 245, 238)   # oat bar
    ACCENT= (176, 152, 118)   # warm sand
    ACC_L = (234, 224, 208)   # pale sand
    TEXT  = ( 62,  54,  46)   # warm charcoal (not black)
    MUTED = (158, 148, 136)
    BORDER= (230, 224, 212)
    OK    = (140, 168, 138)   # desaturated sage
    WARN  = (196, 166, 104)   # soft wheat
    ALT   = (168, 140, 118)   # sand brown

    img = Image.new("RGB", (W, H), BG)
    d   = ImageDraw.Draw(img)

    # Top nav — oat colored, no sidebar
    d.rectangle([0,0,W,62], fill=NAV)
    d.line([(0,62),(W,62)], fill=BORDER, width=1)
    t(d,(24,18), "GrievanceIQ", fill=TEXT, size=18, bold=True)
    t(d,(24,40), "Banking Grievance Portal", fill=MUTED, size=10)
    nav_items=["Dashboard","Complaints","Officers","Analytics","Reports"]
    for i,n in enumerate(nav_items):
        nx=260+i*148
        if i==0:
            d.line([(nx,56),(nx+len(n)*7,56)], fill=ACCENT, width=2)
            t(d,(nx,22), n, fill=TEXT, size=13, bold=True)
        else:
            t(d,(nx,22), n, fill=MUTED, size=13)
    rr(d,[W-130,14,W-14,48], fill=ACC_L, r=10)
    t(d,(W-116,25), "Admin Profile", fill=TEXT, size=11, bold=True)

    # Page header with large editorial number
    t(d,(28,86), "Overview", fill=MUTED, size=11)
    t(d,(28,104), "2,847 Complaints This Month", fill=TEXT, size=28, bold=True)
    d.line([(28,148),(W-28,148)], fill=BORDER, width=1)

    # Horizontal KPI strip (not cards — inline stats)
    kpis=[("Total Filed","2,847"),("Pending","341"),("Resolved Today","128"),("Avg Resolution","3.2 days"),("SLA Breaches","12")]
    for i,(lbl,val) in enumerate(kpis):
        sx=28+i*210
        if i>0: d.line([(sx-10,156),(sx-10,196)],fill=BORDER,width=1)
        t(d,(sx,158), lbl, fill=MUTED, size=9)
        t(d,(sx,174), val, fill=TEXT,  size=18, bold=True)

    # Wide area chart (line chart across full width)
    rr(d,[20,210,W-20,410], fill=CARD, r=12, outline=BORDER, ow=1)
    t(d,(38,226), "Monthly Volume — 2026", fill=TEXT, size=13, bold=True)
    t(d,(38,244), "Complaints received per month across all banks", fill=MUTED, size=10)
    vals=[110,155,138,200,172,225,190,168,205,180,215,195]
    months=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    pts=[]
    for i,(m,v) in enumerate(zip(months,vals)):
        px=54+i*84; py=380-int((v/225)*130)
        pts.append((px,py))
        t(d,(px-8,388),m,fill=MUTED,size=8)
    # area fill
    poly=pts+[(pts[-1][0],382),(pts[0][0],382)]
    d.polygon(poly,fill=(*ACC_L,180))
    for i in range(len(pts)-1):
        d.line([pts[i],pts[i+1]],fill=ACCENT,width=2)
    for p in pts:
        d.ellipse([p[0]-4,p[1]-4,p[0]+4,p[1]+4],fill=CARD,outline=ACCENT,width=2)

    # Two-column cards below
    for col,data in enumerate([
        [("HDFC Bank","892 complaints","345 pending","Resolved 61%",WARN),
         ("SBI","756 complaints","198 pending","Resolved 74%",OK)],
        [("ICICI","634 complaints","287 pending","Resolved 55%",ALT),
         ("Axis Bank","565 complaints","101 pending","Resolved 82%",OK)]
    ]):
        for row,(bank,total,pend,res,c) in enumerate(data):
            x=20+col*550; y=420+row*118
            rr(d,[x,y,x+528,y+108],fill=CARD,r=12,outline=BORDER,ow=1)
            rr(d,[x,y,x+6,y+108],fill=c,r=3)
            t(d,(x+20,y+16),bank,fill=TEXT,size=14,bold=True)
            t(d,(x+20,y+38),total,fill=MUTED,size=10)
            t(d,(x+20,y+54),pend,fill=WARN,size=10)
            t(d,(x+20,y+70),res,fill=OK,size=10)

    t(d,(20,H-18),"Theme 2 — Soft Chalk & Oat  |  No sidebar, editorial top-nav, full-width line chart",fill=MUTED,size=9)
    img.save(f"{OUT}/theme2_soft_chalk.png"); print("Saved theme2")


# ══════════════════════════════════════════════════════════════════════════════
# THEME 3 — "Warm Pearl & Dust"
# Palette: Pearl white + dusty blush + antique rose (almost monochromatic)
# Layout: Two-panel split — left narrow info, right wide content
# ══════════════════════════════════════════════════════════════════════════════
def theme3():
    BG    = (253, 249, 246)   # pearl white (very faint blush)
    CARD  = (255, 252, 250)   # near-white
    PANEL = (247, 240, 234)   # slightly deeper pearl for left panel
    ACCENT= (186, 152, 138)   # antique rose / dusty blush
    ACC_L = (234, 220, 212)   # very pale rose
    TEXT  = ( 72,  56,  48)   # deep brown (warm, not harsh)
    MUTED = (162, 144, 132)
    BORDER= (230, 218, 210)
    OK    = (148, 172, 148)   # muted sage
    WARN  = (200, 170, 116)   # antique gold
    ALT   = (176, 148, 138)   # dusty rose

    img = Image.new("RGB", (W, H), BG)
    d   = ImageDraw.Draw(img)

    # Left info panel (not a sidebar — wider, more info-rich)
    d.rectangle([0,0,300,H], fill=PANEL)
    d.line([(300,0),(300,H)], fill=BORDER, width=1)

    # Logo
    rr(d,[16,16,284,58], fill=ACCENT, r=10)
    t(d,(24,26), "GrievanceIQ", fill=CARD, size=15, bold=True)
    t(d,(24,44), "Admin Portal", fill=ACC_L, size=9)

    # Left nav (simple text links, no boxes)
    menus=[("Dashboard",True),("Complaints",False),("Officers",False),("Analytics",False),("Reports",False),("Settings",False)]
    for i,(m,active) in enumerate(menus):
        y=76+i*52
        d.line([(16,y),(16,y+36)], fill=ACCENT if active else PANEL, width=3)
        t(d,(28,y+10), m, fill=TEXT if active else MUTED, size=12, bold=active)

    # Left summary stats
    t(d,(16,420), "Quick Stats", fill=MUTED, size=10, bold=True)
    d.line([(16,436),(284,436)],fill=BORDER,width=1)
    stats=[("Total Complaints","2,847"),("Open Today","156"),("SLA at Risk","12"),("Avg TAT","3.2 days")]
    for i,(lbl,val) in enumerate(stats):
        y=446+i*44
        t(d,(16,y),   lbl, fill=MUTED, size=9)
        t(d,(16,y+16),val, fill=TEXT,  size=15, bold=True)

    # Officer on duty
    t(d,(16,632), "On Duty: Pooja Sharma", fill=MUTED, size=9)
    t(d,(16,648), "Card Disputes Team", fill=ACCENT, size=9)

    # Right main content
    t(d,(320,24), "Overview", fill=MUTED, size=11)
    t(d,(320,42), "Admin Dashboard", fill=TEXT, size=22, bold=True)

    # Metric row (inline, no cards)
    for i,(lbl,val,c) in enumerate([("Filed","2,847",TEXT),("Resolved","2,506",OK),("Pending","341",WARN),("Breached","12",ALT)]):
        sx=320+i*192
        t(d,(sx,90),  lbl, fill=MUTED,  size=9)
        t(d,(sx,106), val, fill=c,      size=24, bold=True)
        if i<3: d.line([(sx+175,88),(sx+175,136)],fill=BORDER,width=1)

    # Large donut + bar side by side
    rr(d,[316,148,686,390], fill=CARD, r=12, outline=BORDER, ow=1)
    t(d,(336,164), "Volume by Bank", fill=TEXT, size=13, bold=True)
    banks=[("HDFC","892",0.31),("SBI","756",0.27),("ICICI","634",0.22),("Axis","565",0.19)]
    colors=[ACCENT,WARN,OK,ALT]
    for i,(bank,cnt,pct) in enumerate(banks):
        by=190+i*46
        t(d,(336,by),   bank,  fill=TEXT,  size=11, bold=True)
        t(d,(336,by+18),cnt+" complaints", fill=MUTED,size=9)
        rr(d,[480,by+4,664,by+18],fill=ACC_L,r=5)
        rr(d,[480,by+4,480+int(pct*184),by+18],fill=colors[i],r=5)

    rr(d,[694,148,1082,390], fill=CARD, r=12, outline=BORDER, ow=1)
    t(d,(714,164), "Case Status", fill=TEXT, size=13, bold=True)
    slices=[(0.45,ACCENT),(0.12,ALT),(0.43,OK)]
    s=-90; cx,cy,r=888,282,76
    for pct,c in slices:
        e=s+pct*360; d.pieslice([cx-r,cy-r,cx+r,cy+r],start=s,end=e,fill=c); s=e
    rr(d,[cx-34,cy-34,cx+34,cy+34],fill=CARD,r=34)
    t(d,(cx-20,cy-10),"2,847",fill=TEXT,size=10,bold=True)
    for j,(lbl,c) in enumerate([("Open 45%",ACCENT),("Pending 12%",ALT),("Resolved 43%",OK)]):
        rr(d,[714,236+j*30,726,248+j*30],fill=c,r=3)
        t(d,(732,236+j*30),lbl,fill=TEXT,size=10)

    # Recent table
    rr(d,[316,402,1082,660], fill=CARD, r=12, outline=BORDER, ow=1)
    t(d,(336,418), "Recent Activity", fill=TEXT, size=13, bold=True)
    rows=[("GRV-00128","HDFC → UPI Failure","25 Oct","Pending",WARN),
          ("GRV-00127","SBI → ATM Failure","24 Oct","Resolved",OK),
          ("GRV-00126","ICICI → Card Block","24 Oct","Escalated",ALT),
          ("GRV-00125","Axis → Loan Query","23 Oct","Open",ACCENT)]
    d.line([(336,440),(1070,440)],fill=BORDER,width=1)
    for i,(tok,desc,date,sts,c) in enumerate(rows):
        ry=448+i*48
        t(d,(336,ry+10),tok,fill=ACCENT,size=10,bold=True)
        t(d,(490,ry+10),desc,fill=TEXT,size=10)
        t(d,(820,ry+10),date,fill=MUTED,size=10)
        rr(d,[918,ry+8,1040,ry+28],fill=c,r=8)
        t(d,(930,ry+11),sts,fill=CARD,size=9,bold=True)
        d.line([(336,ry+44),(1070,ry+44)],fill=BORDER,width=1)

    t(d,(320,H-18),"Theme 3 — Warm Pearl & Dust  |  Pearl white + antique rose  |  Split left-panel layout",fill=MUTED,size=9)
    img.save(f"{OUT}/theme3_warm_pearl.png"); print("Saved theme3")


# ══════════════════════════════════════════════════════════════════════════════
# THEME 4 — "Vanilla & Wheat"
# Palette: Vanilla cream + warm wheat accent (almost no color — quietest option)
# Layout: Card-first layout — no sidebar, no top nav bar. Just pure content cards
#         with massive whitespace. Editorial/Financial Times vibe.
# ══════════════════════════════════════════════════════════════════════════════
def theme4():
    BG    = (255, 253, 248)   # vanilla cream
    CARD  = (255, 255, 255)
    ACCENT= (172, 140,  92)   # warm wheat/khaki
    ACC_L = (236, 224, 200)   # very pale wheat
    TEXT  = ( 48,  40,  32)   # deep warm brown
    MUTED = (164, 152, 136)
    BORDER= (228, 218, 200)
    OK    = (132, 162, 128)   # sage
    WARN  = (188, 158,  92)   # wheat warning
    ALT   = (160, 132, 100)   # tan

    img = Image.new("RGB", (W, H), BG)
    d   = ImageDraw.Draw(img)

    # Minimal header — just text, a thin rule, no boxes
    t(d,(36,22), "GrievanceIQ", fill=TEXT, size=20, bold=True)
    t(d,(36,46), "Banking Grievance Redressal Portal  —  Admin", fill=MUTED, size=10)
    d.line([(36,66),(W-36,66)], fill=BORDER, width=2)

    # Date + breadcrumb right-aligned
    t(d,(W-220,22), "Tue 28 Oct 2026", fill=MUTED, size=10)
    t(d,(W-180,40), "Dashboard", fill=ACCENT, size=11, bold=True)

    # Large editorial KPI numbers (no card boxes — just numbers with labels)
    t(d,(36,86), "AT A GLANCE", fill=MUTED, size=9, bold=True)
    d.line([(36,100),(W-36,100)], fill=BORDER, width=1)
    kpis=[("2,847","Total Complaints Filed"),("341","Pending Review"),("128","Resolved Today"),("3.2d","Average Resolution")]
    for i,(val,lbl) in enumerate(kpis):
        sx=36+i*260
        t(d,(sx,110),val,fill=TEXT,size=36,bold=True)
        t(d,(sx,154),lbl,fill=MUTED,size=9)
        if i<3: d.line([(sx+244,106),(sx+244,164)],fill=BORDER,width=1)

    # Thin separator
    d.line([(36,172),(W-36,172)], fill=BORDER, width=1)

    # Two-column layout below
    # Left: Clean bar chart
    rr(d,[36,186,560,430], fill=CARD, r=8, outline=BORDER, ow=1)
    t(d,(56,202), "MONTHLY VOLUME", fill=MUTED, size=9, bold=True)
    d.line([(56,216),(540,216)],fill=BORDER,width=1)
    bars=[110,155,138,200,172,225,190]; months=["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    for i,(v,m) in enumerate(zip(bars,months)):
        bx=62+i*66
        bh=int((v/225)*160)
        rr(d,[bx,394-bh,bx+44,394],fill=ACC_L,r=4)
        top = 394-bh; bot = min(394, top+30); rr(d,[bx,top,bx+44,bot],fill=ACCENT,r=4)
        t(d,(bx+8,398),m,fill=MUTED,size=8)

    # Right: Complaints table (full right column)
    rr(d,[576,186,1062,430], fill=CARD, r=8, outline=BORDER, ow=1)
    t(d,(596,202), "RECENT COMPLAINTS", fill=MUTED, size=9, bold=True)
    d.line([(596,216),(1042,216)],fill=BORDER,width=1)
    rows=[("GRV-00128","HDFC","UPI Failure","Pending",WARN),
          ("GRV-00127","SBI","ATM Failure","Resolved",OK),
          ("GRV-00126","ICICI","Card Block","Escalated",ALT),
          ("GRV-00125","Axis","Loan Query","Open",ACCENT),
          ("GRV-00124","PNB","KYC Freeze","Pending",WARN)]
    for i,(tok,bank,cat,sts,c) in enumerate(rows):
        ry=226+i*38
        t(d,(596,ry+8),tok,fill=ACCENT,size=9,bold=True)
        t(d,(730,ry+8),bank,fill=TEXT,size=9)
        t(d,(810,ry+8),cat,fill=TEXT,size=9)
        rr(d,[950,ry+6,1040,ry+24],fill=c,r=6)
        t(d,(960,ry+8),sts,fill=CARD,size=8,bold=True)
        d.line([(596,ry+36),(1042,ry+36)],fill=BORDER,width=1)

    # Bottom row — bank-wise breakdown as horizontal progress bars
    rr(d,[36,442,1062,660], fill=CARD, r=8, outline=BORDER, ow=1)
    t(d,(56,458), "VOLUME BY BANK", fill=MUTED, size=9, bold=True)
    d.line([(56,472),(1042,472)],fill=BORDER,width=1)
    banks=[("HDFC Bank","892",0.31,ACCENT),("State Bank of India","756",0.27,WARN),
           ("ICICI Bank","634",0.22,ALT),("Axis Bank","565",0.19,OK),("PNB","348",0.12,MUTED)]
    for i,(bank,cnt,pct,c) in enumerate(banks):
        bx=56; by=482+i*32
        t(d,(bx,by+6),bank,fill=TEXT,size=10,bold=True)
        t(d,(260,by+6),cnt,fill=MUTED,size=10)
        rr(d,[310,by+4,1036,by+20],fill=ACC_L,r=5)
        rr(d,[310,by+4,310+int(pct*726),by+20],fill=c,r=5)

    t(d,(36,H-18),"Theme 4 — Vanilla & Wheat  |  Vanilla cream + warm khaki  |  No nav, editorial full-content layout",fill=MUTED,size=9)
    img.save(f"{OUT}/theme4_vanilla_wheat.png"); print("Saved theme4")


# ══════════════════════════════════════════════════════════════════════════════
# THEME 5 — "Latte & Stone"
# Palette: Latte beige + stone gray accent (cool-warm mix, very unusual)
# Layout: Floating card islands — cards appear to float with heavy white space
#         between them. Large numbers, minimal labeling.
# ══════════════════════════════════════════════════════════════════════════════
def theme5():
    BG    = (248, 245, 240)   # latte beige
    CARD  = (255, 255, 254)   # white with faint warmth
    SIDE  = (240, 236, 228)   # warm stone sidebar
    ACCENT= (150, 138, 124)   # stone gray (unusual — not warm, not cold)
    ACC_L = (220, 214, 204)   # light stone
    TEXT  = ( 52,  46,  40)   # dark latte
    MUTED = (156, 146, 132)
    BORDER= (224, 216, 204)
    OK    = (138, 164, 138)   # gentle sage
    WARN  = (192, 162,  98)   # warm biscuit
    ALT   = (168, 148, 126)   # taupe

    img = Image.new("RGB", (W, H), BG)
    d   = ImageDraw.Draw(img)

    # Top bar — warm stone, not white not dark
    d.rectangle([0,0,W,58], fill=SIDE)
    d.line([(0,58),(W,58)], fill=BORDER, width=1)
    t(d,(24,14), "GrievanceIQ", fill=TEXT, size=18, bold=True)
    t(d,(24,36), "Admin Dashboard", fill=MUTED, size=11)

    # Top nav items
    for i,n in enumerate(["Dashboard","Complaints","Officers","Analytics"]):
        nx=240+i*150
        if i==0:
            rr(d,[nx-8,12,nx+len(n)*8+8,44], fill=ACCENT, r=8)
            t(d,(nx,20),n,fill=CARD,size=12,bold=True)
        else:
            t(d,(nx,20),n,fill=MUTED,size=12)
    rr(d,[W-120,14,W-14,44],fill=ACC_L,r=10)
    t(d,(W-104,22),"Admin  ▾",fill=TEXT,size=11,bold=True)

    # "Floating" KPI islands — cards with large padding and lots of breathing room
    kpis=[("2,847","Total Complaints","+12% from last month",OK),
          ("341","Under Review",  "5 approaching SLA",  WARN),
          ("128","Closed Today",  "+28% vs yesterday",  OK),
          ("3.2d","Avg Resolution","-0.4 days improved",ALT)]
    for i,(val,lbl,sub,c) in enumerate(kpis):
        x=24+i*268
        # floating card — large shadow offset, big radius
        rr(d,[x+6,78,x+254,194],fill=BORDER,r=18)
        rr(d,[x,72,x+248,188],fill=CARD,r=18)
        t(d,(x+22,90),  lbl, fill=MUTED, size=10)
        t(d,(x+22,110), val, fill=TEXT,  size=32, bold=True)
        t(d,(x+22,158), sub, fill=c,     size=9)
        # small colored pill at bottom of card
        rr(d,[x+22,170,x+60,182],fill=c,r=5)

    # Wide "island" line chart
    rr(d,[24,210,706,420],fill=CARD,r=18,outline=BORDER,ow=1)
    t(d,(46,228),"Complaint Volume",fill=TEXT,size=14,bold=True)
    t(d,(46,246),"Rolling 7-month view",fill=MUTED,size=9)
    vals=[110,155,138,200,172,225,190]; months=["Apr","May","Jun","Jul","Aug","Sep","Oct"]
    pts=[]
    for i,(v,m) in enumerate(zip(vals,months)):
        px=54+i*88; py=396-int((v/225)*130); pts.append((px,py))
        t(d,(px-6,402),months[i],fill=MUTED,size=8)
    poly=pts+[(pts[-1][0],400),(pts[0][0],400)]
    d.polygon(poly,fill=(*ACC_L,150))
    for i in range(len(pts)-1): d.line([pts[i],pts[i+1]],fill=ACCENT,width=2)
    for p in pts: d.ellipse([p[0]-5,p[1]-5,p[0]+5,p[1]+5],fill=CARD,outline=ACCENT,width=2)

    # Right "island" — status rings
    rr(d,[722,210,1078,420],fill=CARD,r=18,outline=BORDER,ow=1)
    t(d,(742,228),"Case Breakdown",fill=TEXT,size=14,bold=True)
    rings=[(0.45,"Open",ACCENT),(0.32,"Pending",WARN),(0.23,"Resolved",OK)]
    cx,cy,r=900,325,68
    s=-90
    for pct,_,c in rings: e=s+pct*360; d.pieslice([cx-r,cy-r,cx+r,cy+r],start=s,end=e,fill=c); s=e
    rr(d,[cx-30,cy-30,cx+30,cy+30],fill=CARD,r=30)
    t(d,(cx-18,cy-8),"2,847",fill=TEXT,size=10,bold=True)
    for j,(pct,lbl,c) in enumerate(rings):
        rr(d,[742,262+j*32,756,276+j*32],fill=c,r=3)
        t(d,(762,262+j*32),f"{lbl}  {int(pct*100)}%",fill=TEXT,size=10)

    # Bottom floating table island
    rr(d,[24,434,1078,660],fill=CARD,r=18,outline=BORDER,ow=1)
    t(d,(46,450),"Recent Complaints",fill=TEXT,size=14,bold=True)
    d.line([(46,472),(1056,472)],fill=BORDER,width=1)
    rows=[("GRV-00128","HDFC Bank","UPI Payment Failure","High","Pending",WARN),
          ("GRV-00127","SBI","ATM Cash Dispense Fail","Med","Resolved",OK),
          ("GRV-00126","ICICI","Emergency Card Block","Crit","Escalated",ALT),
          ("GRV-00125","Axis Bank","Loan Closure NOC","Low","Open",ACCENT)]
    for i,(tok,bank,cat,pri,sts,c) in enumerate(rows):
        ry=480+i*42
        if i%2==0: rr(d,[46,ry,1056,ry+40],fill=BG,r=6)
        t(d,(54,ry+12),tok,fill=ACCENT,size=10,bold=True)
        t(d,(200,ry+12),bank,fill=TEXT,size=10)
        t(d,(380,ry+12),cat,fill=TEXT,size=10)
        t(d,(680,ry+12),pri,fill=MUTED,size=10)
        rr(d,[760,ry+10,880,ry+30],fill=c,r=8)
        t(d,(772,ry+13),sts,fill=CARD,size=9,bold=True)

    t(d,(24,H-18),"Theme 5 — Latte & Stone  |  Latte beige + stone gray  |  Floating card islands, heavy whitespace",fill=MUTED,size=9)
    img.save(f"{OUT}/theme5_latte_stone.png"); print("Saved theme5")


if __name__ == "__main__":
    theme1(); theme2(); theme3(); theme4(); theme5()
    print("\nAll 5 light-light theme previews done!")
