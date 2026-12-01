import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

DOCX_OUT = r"G:\Mini_project\docs\SPIT_Report\synopsis.docx"
LOGO_PNG = r"G:\Mini_project\docs\SPIT_Report\spitlogo.png"
FIG_DIR = r"G:\Mini_project\docs\SPIT_Report\figures"

doc = docx.Document()

for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("Dual-Model NLP System for Automated Customer Grievance Triage, Ticketing, and Urgency Routing - SPIT AY 2026-27")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = RGBColor(120, 120, 120)

normal_style = doc.styles['Normal']
normal_style.font.name = 'Times New Roman'
normal_style.font.size = Pt(11)
normal_style.font.color.rgb = RGBColor(30, 30, 30)

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_p(text="", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=5, bold=False, italic=False, size=11, color=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if text:
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.size = Pt(size)
        run.font.name = 'Times New Roman'
        if color:
            run.font.color.rgb = color
    return p

def add_h1(title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(14)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_h2(title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(30, 58, 138)
    return p

def add_bullet(lead, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    r_lead = p.add_run(lead)
    r_lead.bold = True
    r_lead.font.name = 'Times New Roman'
    r_lead.font.size = Pt(10.5)
    r_text = p.add_run(" " + text)
    r_text.font.name = 'Times New Roman'
    r_text.font.size = Pt(10.5)
    return p

# --- TITLE ---
add_p("EXECUTIVE PROJECT SYNOPSIS", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=4, bold=True, size=15, color=RGBColor(30, 58, 138))
add_p("Dual-Model NLP System for Automated Customer Grievance Triage, Ticketing, and Urgency Routing", 
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10, bold=True, size=16, color=RGBColor(15, 23, 42))

if os.path.exists(LOGO_PNG):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(6)
    p_img.add_run().add_picture(LOGO_PNG, width=Inches(1.0))

add_p("Department of Computer Engineering\nBharatiya Vidya Bhavan's Sardar Patel Institute of Technology, Mumbai\nAcademic Year: 2026-2027", 
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=12, bold=True, size=10.5)

t_meta = doc.add_table(rows=1, cols=2)
t_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
t_meta.rows[0].cells[0].paragraphs[0].text = "Project Team:\n* Vedant Patil (UID: 2024300170)\n* Ashmit Patil (UID: 2024300168)\n* Mayuri Tarde (UID: 2024300258)\nClass: T.E. Computer Engg. (Div C & D)"
t_meta.rows[0].cells[1].paragraphs[0].text = "Project Guide & Mentor:\nDr. Rupali Sawant\nDept. of Computer Engineering\nS.P.I.T., Mumbai"
for c in t_meta.rows[0].cells:
    for p in c.paragraphs:
        p.paragraph_format.line_spacing = 1.2
        for r in p.runs:
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)

# --- ABSTRACT ---
add_h1("Abstract")
add_p("Modern banking ecosystems process tens of millions of digital transactions daily across UPI, AePS, IMPS, and net banking. However, existing grievance redressal mechanisms (such as legacy CPGRAMS or RBI CMS) suffer from severe operational friction: multi-week resolution latencies, opaque manual triage, complete lack of vernacular voice accessibility, and exposure of unmasked Personally Identifiable Information (PII) in plain text, in violation of India's Digital Personal Data Protection (DPDP) Act of 2023. GrievanceIQ is an autonomous banking grievance redressal and predictive operational intelligence platform built upon a decoupled 3-tier architecture (FastAPI, React 18, SQLite WAL). It integrates trilingual NLP text categorization (Multinomial Naive Bayes, 89.2% accuracy), zero-latency continuous voice dictation via the W3C Web Speech API, ingestion-boundary DPDP PII scrubbing, ReportLab statutory receipts with dynamic QR tracking, M/M/c Erlang-C queueing simulations, and EasyOCR evidence verification. The platform was certified via 48 automated test cases with 100% success.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

# --- SECTION 1 ---
add_h1("1. Introduction")
add_h2("1.1 Problem Statement")
add_p("Contemporary banking dispute management is hobbled by manual triage delays (24-72 hours), exclusion of vernacular/non-tech depositors, plain-text PII storage of Aadhaar/Cards/PAN violating the DPDP Act 2023, and lack of forward-looking queue capacity analytics.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_h2("1.2 Objectives")
add_bullet("Objective 1:", "Achieve >85% classification accuracy across banking dispute categories using Multinomial Naive Bayes on 15k records.")
add_bullet("Objective 2:", "Implement zero-latency continuous voice dictation via W3C Web Speech API with non-destructive session accumulation.")
add_bullet("Objective 3:", "Scrub 100% of Card, Aadhaar, and PAN numbers at the API boundary using case-insensitive regular expression automata.")
add_bullet("Objective 4:", "Generate cryptographic ReportLab PDF receipts with dynamic 2D QR codes pointing to live web tracking URLs.")
add_bullet("Objective 5:", "Compute analytical M/M/c queue dwell times (Wq) and simulate staffing adjustments in real time.")
add_bullet("Objective 6:", "Verify dispute documents using EasyOCR and 4-point entity fuzzy scoring (Amount, Date, Bank, Ref ID).")

add_h2("1.3 Technologies Used")
add_p("React 18.2, Vite 5.0, Tailwind CSS, W3C Web Speech API, Python 3.10+, FastAPI (ASGI), Uvicorn, Scikit-Learn, ReportLab 4.0, EasyOCR, SQLite (WAL mode).", bold=True)

# --- SECTION 2 ---
add_h1("2. Literature Survey")
add_p("A survey of 12 foundational papers, regulatory guidelines, and architectures was completed:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_bullet("1. RBI Integrated Ombudsman Report (2023):", "Noted over 700,000 complaints annually with digital/ATM disputes exceeding 45% of total volume.")
add_bullet("2. DPDP Act (2023):", "Statutory mandate prohibiting plain-text retention of personal financial identifiers.")
add_bullet("3. McCallum & Nigam (1998):", "Demonstrated MNB superiority for word-frequency weighted text classification.")
add_bullet("4. Pedregosa et al. (2011):", "Scikit-learn sparse matrix execution for microsecond CPU inference.")
add_bullet("5. Kleinrock (1975):", "Queueing Systems theory for multi-server waiting distributions and Erlang-C formulas.")
add_bullet("6. Shires & Wennborg (2012):", "W3C Web Speech API standard specification for browser-native speech recognition.")
add_bullet("7. ISO/IEC 18004 (2015):", "2D QR code barcode symbology standard for verifiable receipt encoding.")
add_bullet("8. Sawant & Chandorkar (2009):", "Addressed multi-objective optimization, system stability, and real-time compensator controls.")

# --- SECTION 3 ---
add_h1("3. Analysis & System Design")
add_p("The platform implements a decoupled 3-tier architecture. Citizens submit voice/text complaints, which are sanitized under DPDP regulations before classification and persistent storage. Branch managers monitor queue health via Erlang-C predictive models.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

arch_img = os.path.join(FIG_DIR, "architecture.png")
if os.path.exists(arch_img):
    p_arch = doc.add_paragraph()
    p_arch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_arch.add_run().add_picture(arch_img, width=Inches(5.5))
    add_p("Figure 1: GrievanceIQ 3-Tier Decoupled Architecture", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=9.5)

# --- SECTION 4 ---
add_h1("4. Design & Methodology")
add_bullet("Ingestion & Masking:", "Regex automata scrub 16-digit cards, 12-digit Aadhaar, and 10-char PANs in O(N) linear time.")
add_bullet("NLP Pipeline:", "TF-IDF sublinear scaling with MultinomialNB(alpha=0.1) trained on 15,000 Indian banking dispute records.")
add_bullet("Queue Analytics:", "Erlang-C formula evaluates waiting probability C(c, lambda/mu) and expected dwell time Wq.")
add_bullet("Receipt Generation:", "ReportLab dynamically captures incoming Host headers and encodes live tracking URLs in QR matrices.")

lat_img = os.path.join(FIG_DIR, "latency_chart.png")
if os.path.exists(lat_img):
    p_lat = doc.add_paragraph()
    p_lat.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lat.add_run().add_picture(lat_img, width=Inches(5.0))
    add_p("Figure 2: Latency Benchmarks (Query latency dropped from 855.4 ms to 28.4 ms)", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=9.5)

# --- SECTION 5 ---
add_h1("5. Results & Discussion")
add_p("System verification was executed across 48 automated test cases, achieving a 100% pass rate. Categorization accuracy reached 89.2% across English, Hindi, and Marathi. Voice dictation tests showed 0.0% text looping. Caching reduced analytics query latency by 96.7%.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

# --- SECTION 6 ---
add_h1("6. Conclusion & Further Work")
add_p("GrievanceIQ bridges machine learning triage, voice accessibility, statutory data privacy, and queueing theory into a unified operational platform. Future enhancements will establish direct ISO 8583 / ISO 20022 connectors to Core Banking Solutions (CBS) for automated debit reversals, and implement conversational two-way voice agents.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.save(DOCX_OUT)
print(f"Successfully generated synopsis DOCX at: {DOCX_OUT}")
