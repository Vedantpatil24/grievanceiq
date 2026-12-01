import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

SRC_PPTX = r"C:\Users\prajw\Downloads\Seva_Innovation_Challenge_2026_Presentation_Template.pptx"
OUT_PPTX_DOCS = r"G:\Mini_project\docs\SPIT_Report\Seva_Innovation_Challenge_2026_GrievanceIQ.pptx"
OUT_PPTX_DL = r"C:\Users\prajw\Downloads\Seva_Innovation_Challenge_2026_GrievanceIQ.pptx"
OUT_PPTX_DT = r"C:\Users\prajw\OneDrive\Desktop\Seva_Innovation_Challenge_2026_GrievanceIQ.pptx"

prs = pptx.Presentation(SRC_PPTX)

# Official Theme Colors from Template
COLOR_WHITE = RGBColor(255, 255, 255)
COLOR_ORANGE = RGBColor(242, 140, 40)      # #F28C28
COLOR_SOFT_BLUE = RGBColor(201, 210, 236)  # #C9D2EC
COLOR_NAVY = RGBColor(27, 42, 92)          # #1B2A5C
COLOR_DARK_TEXT = RGBColor(55, 65, 81)     # #374151
COLOR_MUTED_GREY = RGBColor(107, 114, 128) # #6B7280

def update_shape_text(shape, text, font_size=11, bold=False, color=COLOR_DARK_TEXT, italic=False, line_spacing=1.12, space_after=2, align=None):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.clear()
    lines = text.split('\n')
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = line
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        if align:
            p.alignment = align
        for run in p.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(font_size)
            run.font.bold = bold
            run.font.italic = italic
            run.font.color.rgb = color

# =========================================================================
# SLIDE 1: COVER (Dark Navy Background — Preserved Exact Geometry & Colors)
# =========================================================================
s1 = prs.slides[0]

# Shape 0: Top Header (Orange)
update_shape_text(s1.shapes[0], "SEVA INNOVATION CHALLENGE 2026  •  MAHARASHTRA ZONE PITCH DECK", font_size=10, bold=True, color=COLOR_ORANGE)

# Shape 1: Title (Pure White) - Large & Bold
update_shape_text(s1.shapes[1], "GrievanceIQ", font_size=40, bold=True, color=COLOR_WHITE)

# Shape 2: One-line Tagline (Soft Blue/Grey Italic)
update_shape_text(s1.shapes[2], 
                  "Voice-first, multilingual autonomous public banking grievance redressal and predictive operational intelligence platform for Maharashtra.", 
                  font_size=12.5, italic=True, color=COLOR_SOFT_BLUE, line_spacing=1.2)

# Shape 4: Card Title (Orange)
update_shape_text(s1.shapes[4], "Project Overview", font_size=12, bold=True, color=COLOR_ORANGE)

# Shape 5: Card Bullet Points (Preserve Native PPTX Bullet Formatting without adding literal bullets)
s1_bullets = [
    "Institution: Sardar Patel Institute of Technology (SPIT), Mumbai",
    "Team: Vedant Patil, Ashmit Patil, Mayuri Tarde  |  Mentor: Dr. Rupali Sawant",
    "Target Impact: 65M+ Citizens, Farmers (PM-KISAN) & Women (Ladki Bahin)",
    "Live Working Prototype: https://grievanceiq-sigma.vercel.app",
    "System Maturity: Fully Functional Prototype  |  100% DPDP Act Compliant"
]
s1_tf = s1.shapes[5].text_frame
s1_tf.word_wrap = True
for idx, text in enumerate(s1_bullets):
    if idx < len(s1_tf.paragraphs):
        p = s1_tf.paragraphs[idx]
    else:
        p = s1_tf.add_paragraph()
    p.text = text
    p.line_spacing = 1.15
    p.space_after = Pt(3)
    for run in p.runs:
        run.font.name = "Calibri"
        run.font.size = Pt(9)
        run.font.bold = False
        run.font.color.rgb = COLOR_WHITE

# =========================================================================
# SLIDE 2: THE PROBLEM (Light Background + Dark Navy Card on Right)
# =========================================================================
s2 = prs.slides[1]

# 4 White Cards on Left/Middle (Deep Navy Header, Dark Slate Body)
update_shape_text(s2.shapes[7], 
                  "Digital banking disputes (UPI timeouts, ATM non-dispensations, DBT welfare delays) face 24 to 72 hours of manual triage delay in banks. "
                  "Crucially, portals lack Marathi voice input, disenfranchising rural citizens who speak regional languages. "
                  "Furthermore, plain-text retention of unmasked Aadhaar, Debit Card, and PAN numbers violates India's DPDP Act 2023.",
                  font_size=9, color=COLOR_DARK_TEXT, line_spacing=1.12)

update_shape_text(s2.shapes[10], 
                  "Over 65 million retail depositors, farmers (PM-KISAN), women (Ladki Bahin DBT), and MSMEs across all 36 districts of Maharashtra "
                  "(especially rural talukas and semi-urban centers), along with 3,500+ rural cooperative bank branches overwhelmed by manual grievance backlogs.",
                  font_size=9, color=COLOR_DARK_TEXT, line_spacing=1.12)

update_shape_text(s2.shapes[13], 
                  "RBI Integrated Ombudsman Report 2023 records 703,000+ complaints nationally (45%+ in digital/ATM banking). "
                  "In Maharashtra alone, over 12 Crore active bank accounts generate over 1.2M transaction disputes annually, averaging 30 days for manual redressal.",
                  font_size=9, color=COLOR_DARK_TEXT, line_spacing=1.12)

update_shape_text(s2.shapes[16], 
                  "Existing portals (CPGRAMS, RBI CMS, bank helpdesks) require complex English text entry, lack automated ML triage, "
                  "expose raw citizen PII in logs/databases, and provide zero predictive queue forecasting for administrative supervisors.",
                  font_size=9, color=COLOR_DARK_TEXT, line_spacing=1.12)

# Dark Navy Card on Right
# Shape 18: Big Number (Orange)
update_shape_text(s2.shapes[18], "65M+", font_size=32, bold=True, color=COLOR_ORANGE, align=PP_ALIGN.CENTER)

# Shape 19: Description (White)
update_shape_text(s2.shapes[19], "Citizens, farmers & MSMEs affected across Maharashtra's 36 districts", font_size=9.5, italic=True, color=COLOR_WHITE, align=PP_ALIGN.CENTER)

# Shape 20: Header (Orange)
update_shape_text(s2.shapes[20], "Why it matters", font_size=11, bold=True, color=COLOR_ORANGE, align=PP_ALIGN.CENTER)

# Shape 21: One-line Cost of Inaction (Soft Blue/Grey Italic)
update_shape_text(s2.shapes[21], 
                  "Severe economic distress for rural families waiting weeks for stuck funds, loss of trust in digital DBT welfare, and heavy legal penalties under DPDP Act 2023.", 
                  font_size=9, italic=True, color=COLOR_SOFT_BLUE, align=PP_ALIGN.CENTER)


# =========================================================================
# SLIDE 3: OUR SOLUTION & INNOVATION
# =========================================================================
s3 = prs.slides[2]

# Shape 6: Our solution in brief body text
update_shape_text(s3.shapes[6],
                  "GrievanceIQ is an autonomous public grievance platform featuring real-time continuous Marathi/Hindi voice dictation, "
                  "ingestion-boundary DPDP PII scrubbing, 89.2% accurate ML triage (15k dataset), dynamic QR-coded statutory PDF receipts, "
                  "and predictive M/M/c Erlang-C queue capacity modeling with XAI documentary evidence verification.",
                  font_size=9, color=COLOR_DARK_TEXT, line_spacing=1.12)

# Process Steps 1, 2, 3 text descriptions (Shapes 12, 18, 24)
update_shape_text(s3.shapes[12], "Citizen dictates dispute in Marathi/Hindi or enters text + uploads receipt proof.", font_size=8, color=COLOR_DARK_TEXT, align=PP_ALIGN.CENTER)
update_shape_text(s3.shapes[18], "API scrubs PII (DPDP 2023), MNB classifies category (<30ms), OCR validates receipt.", font_size=8, color=COLOR_DARK_TEXT, align=PP_ALIGN.CENTER)
update_shape_text(s3.shapes[24], "Instant Complaint ID, scannable QR statutory PDF receipt, and predictive queue dispatch.", font_size=8, color=COLOR_DARK_TEXT, align=PP_ALIGN.CENTER)

# Comparison Table (Shape 26)
tbl = s3.shapes[26].table
tbl.cell(1, 1).text = "High licensing / Manual staff overhead"
tbl.cell(1, 2).text = "Zero license (100% open-source stack)"
tbl.cell(2, 1).text = "24 - 72 hours manual triage delay"
tbl.cell(2, 2).text = "< 30 ms autonomous classification"
tbl.cell(3, 1).text = "English text entry only"
tbl.cell(3, 2).text = "100% Trilingual (Marathi/Hindi/EN) + Voice"
tbl.cell(4, 1).text = "Complex forms & physical bank queues"
tbl.cell(4, 2).text = "Zero-latency hands-free voice dictation"

for row in range(1, 5):
    for col in range(3):
        cell = tbl.cell(row, col)
        for p in cell.text_frame.paragraphs:
            p.line_spacing = 1.05
            p.space_after = Pt(1)
            for run in p.runs:
                run.font.name = "Calibri"
                run.font.size = Pt(8)
                if col == 0:
                    run.font.bold = True
                    run.font.color.rgb = COLOR_NAVY
                else:
                    run.font.color.rgb = COLOR_DARK_TEXT

# Key USP (Shape 28)
update_shape_text(s3.shapes[28],
                  "The only voice-first vernacular redressal platform with built-in DPDP Act 2023 PII scrubbing, dynamic QR receipts, and predictive M/M/c Erlang-C queue forecasting.",
                  font_size=9, color=COLOR_DARK_TEXT)


# =========================================================================
# SLIDE 4: FEASIBILITY & IMPLEMENTATION
# =========================================================================
s4 = prs.slides[3]

# Timeline circles & labels
update_shape_text(s4.shapes[12], "Working Prototype [✔]", font_size=8.5, bold=True, color=COLOR_NAVY, align=PP_ALIGN.CENTER)
update_shape_text(s4.shapes[16], "Ready to Deploy [✔]", font_size=8.5, bold=True, color=COLOR_NAVY, align=PP_ALIGN.CENTER)

# Put a clean check inside the circle shapes 11 and 15
for circle_idx in [11, 15]:
    c_shape = s4.shapes[circle_idx]
    if c_shape.has_text_frame:
        update_shape_text(c_shape, "✓", font_size=13, bold=True, color=COLOR_ORANGE, align=PP_ALIGN.CENTER)

# 4 Detail Cards
update_shape_text(s4.shapes[19],
                  "React 18, Vite, Tailwind CSS, W3C Web Speech API, Python FastAPI (ASGI), Scikit-Learn (MultinomialNB, TF-IDF), "
                  "EasyOCR, ReportLab 4.0 (ISO 18004 QR), SQLite (WAL mode). Fully containerizable with Docker for cloud or on-premise servers.",
                  font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12)

update_shape_text(s4.shapes[22],
                  "Zero software licensing cost (100% open-source stack). Operational processing cost < Rs 0.15 per grievance. "
                  "Pilot deployment budget: Rs 1.5 - 2.5 Lakhs for state-level server hosting, bandwidth, and verification testing.",
                  font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12)

s4_timeline = (
    "• M1 - M3: Pilot deployment across 5 rural cooperative & lead district banks in Maharashtra.\n"
    "• M4 - M6: Integration with state DBT subsidy portals (Ladki Bahin, PM-KISAN) & CBS mock adapters.\n"
    "• M7 - M12: Full statewide rollout across 36 districts with 2-way conversational voice bot."
)
update_shape_text(s4.shapes[25], s4_timeline, font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12, space_after=3)

update_shape_text(s4.shapes[28],
                  "Dept. of Cooperation & Banking (Govt of Maharashtra), State Level Bankers' Committee (SLBC Maharashtra), "
                  "Maharashtra State Co-operative Bank, Regional Rural Banks (RRBs), and CSC e-Governance Centers.",
                  font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12)


# =========================================================================
# SLIDE 5: IMPACT & SCALABILITY
# =========================================================================
s5 = prs.slides[4]

update_shape_text(s5.shapes[6], "1.2M+", font_size=28, bold=True, color=COLOR_NAVY, align=PP_ALIGN.CENTER)
update_shape_text(s5.shapes[8], "Citizens & farmers reached in Year 1 across Maharashtra", font_size=8.5, color=COLOR_DARK_TEXT, align=PP_ALIGN.CENTER)

update_shape_text(s5.shapes[10], "95%", font_size=28, bold=True, color=COLOR_NAVY, align=PP_ALIGN.CENTER)
update_shape_text(s5.shapes[12], "Triage time slashed from 48 hrs to < 1 sec; 40% faster resolution", font_size=8.5, color=COLOR_DARK_TEXT, align=PP_ALIGN.CENTER)

update_shape_text(s5.shapes[14], "3,500+", font_size=28, bold=True, color=COLOR_NAVY, align=PP_ALIGN.CENTER)
update_shape_text(s5.shapes[16], "Frontline banking & CSC operators empowered with AI triage", font_size=8.5, color=COLOR_DARK_TEXT, align=PP_ALIGN.CENTER)

update_shape_text(s5.shapes[19],
                  "Democratizes financial justice for rural farmers, women, and non-literate citizens through spoken Marathi voice. "
                  "Eliminates lost daily wages from physical bank queues and prevents identity theft by 100% PII masking under DPDP Act 2023.",
                  font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12)

update_shape_text(s5.shapes[22],
                  "Sustained via institutional SaaS / departmental IT allocations (~Rs 2 - Rs 5 per resolved claim), CSR grants from public/private financial institutions, "
                  "or state e-governance administrative budgets.",
                  font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12)

update_shape_text(s5.shapes[25],
                  "Microservices architecture enables seamless horizontal scaling across all 36 districts of Maharashtra, other Indian states, "
                  "and adjacent public departments (e.g., municipal corporations, revenue, public distribution system) by adding language dictionaries.",
                  font_size=8.5, color=COLOR_DARK_TEXT, line_spacing=1.12)


# =========================================================================
# SLIDE 6: TEAM & SUPPORT REQUIRED (Polished to Perfection)
# =========================================================================
s6 = prs.slides[5]

# Style Photo circles with clean white initials, centered
def style_avatar_circle(shape, text):
    if shape.has_text_frame:
        update_shape_text(shape, text, font_size=11, bold=True, color=COLOR_WHITE, align=PP_ALIGN.CENTER)

# Card 1: Vedant Patil
style_avatar_circle(s6.shapes[6], "VP")
update_shape_text(s6.shapes[7], "Vedant Patil", font_size=11, bold=True, color=COLOR_WHITE)
update_shape_text(s6.shapes[8], "Full-Stack Architect & AI Lead", font_size=8, bold=True, italic=True, color=COLOR_ORANGE, space_after=0)
update_shape_text(s6.shapes[9], "T.E. Comp Engg, S.P.I.T. Mumbai\nUID: 2024300170", font_size=7.5, color=COLOR_SOFT_BLUE, space_after=0)

# Card 2: Ashmit Patil
style_avatar_circle(s6.shapes[12], "AP")
update_shape_text(s6.shapes[13], "Ashmit Patil", font_size=11, bold=True, color=COLOR_WHITE)
update_shape_text(s6.shapes[14], "Cloud & Backend Systems Lead", font_size=8, bold=True, italic=True, color=COLOR_ORANGE, space_after=0)
update_shape_text(s6.shapes[15], "T.E. Comp Engg, S.P.I.T. Mumbai\nUID: 2024300168", font_size=7.5, color=COLOR_SOFT_BLUE, space_after=0)

# Card 3: Mayuri Tarde
style_avatar_circle(s6.shapes[18], "MT")
update_shape_text(s6.shapes[19], "Mayuri Tarde", font_size=11, bold=True, color=COLOR_WHITE)
update_shape_text(s6.shapes[20], "ML & NLP Pipeline Lead", font_size=8, bold=True, italic=True, color=COLOR_ORANGE, space_after=0)
update_shape_text(s6.shapes[21], "T.E. Comp Engg, S.P.I.T. Mumbai\nUID: 2024300258", font_size=7.5, color=COLOR_SOFT_BLUE, space_after=0)

# Card 4: Dr. Rupali Sawant (Mentor / Faculty Guide)
style_avatar_circle(s6.shapes[24], "RS")
update_shape_text(s6.shapes[25], "Dr. Rupali Sawant", font_size=11, bold=True, color=COLOR_WHITE)
update_shape_text(s6.shapes[26], "Faculty Guide & Mentor", font_size=8, bold=True, italic=True, color=COLOR_ORANGE, space_after=0)
update_shape_text(s6.shapes[27], "Associate Professor, Dept. of Comp Engg\nS.P.I.T., Mumbai", font_size=7.5, color=COLOR_SOFT_BLUE, space_after=0)

# Shape 28: Institution / Affiliation line (Left side under Cards 3 & 4)
update_shape_text(s6.shapes[28], 
                  "Affiliation: Sardar Patel Institute of Technology (SPIT), Autonomous Institute Affiliated to University of Mumbai", 
                  font_size=8.5, italic=True, color=COLOR_SOFT_BLUE)

# Right Side Card: Support Checkboxes
# Checkbox square boxes (31, 33, 35, 37, 39) - put bold checkmark inside each square!
for cb_idx in [31, 33, 35, 37, 39]:
    cb = s6.shapes[cb_idx]
    if cb.has_text_frame:
        update_shape_text(cb, "✓", font_size=10, bold=True, color=COLOR_ORANGE, align=PP_ALIGN.CENTER)

# Clean labels (no redundant '[✓]')
update_shape_text(s6.shapes[32], "Mentorship & technical guidance", font_size=9, color=COLOR_DARK_TEXT)
update_shape_text(s6.shapes[34], "Pilot with a government department (Maharashtra)", font_size=9, color=COLOR_DARK_TEXT)
update_shape_text(s6.shapes[36], "Funding / grant support for cloud scaling", font_size=9, color=COLOR_DARK_TEXT)
update_shape_text(s6.shapes[38], "Incubation & workspace", font_size=9, color=COLOR_DARK_TEXT)
update_shape_text(s6.shapes[40], "Testing, certification & regulatory compliance", font_size=9, color=COLOR_DARK_TEXT)

# Shape 41: How Challenge support takes solution to next stage
update_shape_text(s6.shapes[41],
                  "Challenge support will connect GrievanceIQ directly with Maharashtra's Dept of Cooperation, SLBC & rural cooperative banks for on-ground pilot deployment and citizen impact.",
                  font_size=8.5, italic=True, color=COLOR_DARK_TEXT, line_spacing=1.12)

# Shape 42: Thank you bar with two distinct runs: Orange Bold "Thank you | " and Soft Blue contact details
tf_42 = s6.shapes[42].text_frame
tf_42.word_wrap = True
tf_42.clear()
p_42 = tf_42.paragraphs[0]
r1 = p_42.add_run()
r1.text = "Thank you  |  "
r1.font.name = "Calibri"
r1.font.size = Pt(10.5)
r1.font.bold = True
r1.font.color.rgb = COLOR_ORANGE

r2 = p_42.add_run()
r2.text = "vedant.patil24@spit.ac.in   •   https://grievanceiq-sigma.vercel.app"
r2.font.name = "Calibri"
r2.font.size = Pt(9.5)
r2.font.bold = False
r2.font.color.rgb = COLOR_WHITE


# =========================================================================
# SAVE TO ALL LOCATIONS
# =========================================================================
prs.save(OUT_PPTX_DOCS)
prs.save(OUT_PPTX_DL)
try:
    prs.save(OUT_PPTX_DT)
except Exception as e:
    print(f"Desktop save error: {e}")

print("SUCCESS: Deck generated successfully.")
