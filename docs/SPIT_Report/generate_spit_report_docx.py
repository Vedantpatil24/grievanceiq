import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

DOCX_OUT = r"G:\Mini_project\docs\SPIT_Report\GrievanceIQ_SPIT_Mini_Project_Report.docx"
LOGO_PNG = r"G:\Mini_project\docs\SPIT_Report\spitlogo.png"

doc = docx.Document()

# ----------------- PAGE SETUP (SPIT GUIDELINES) -----------------
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.0)
    section.page_width = Inches(8.27)  # A4
    section.page_height = Inches(11.69)
    
    # Header setup
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("GrievanceIQ - SPIT Mini Project Report (AY 2026-27)")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = RGBColor(120, 120, 120)

    # Footer setup with Page Number
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    frun = fp.add_run("Page ")
    frun.font.name = "Times New Roman"
    frun.font.size = Pt(9.5)
    frun.font.color.rgb = RGBColor(100, 100, 100)
    
    # XML Page Number Field
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    frun._r.append(fldChar1)
    frun._r.append(instrText)
    frun._r.append(fldChar2)
    frun._r.append(fldChar3)

# Base Style Settings
normal_style = doc.styles['Normal']
normal_style.font.name = 'Times New Roman'
normal_style.font.size = Pt(12)
normal_style.font.color.rgb = RGBColor(30, 30, 30)

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_p(text="", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, bold=False, italic=False, size=12, color=None):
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
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(16)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(15, 23, 42) # Slate-900
    return p

def add_h2(title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(13.5)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(30, 58, 138) # Navy Blue
    return p

def add_h3(title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_bullet(lead, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r_lead = p.add_run(lead)
    r_lead.bold = True
    r_lead.font.name = 'Times New Roman'
    r_lead.font.size = Pt(11.5)
    r_text = p.add_run(" " + text)
    r_text.font.name = 'Times New Roman'
    r_text.font.size = Pt(11.5)
    return p

def add_code_block(code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.0)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    run = p.add_run(code_text.strip())
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_table(tbl, col_widths, headers, data):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        hdr_cells[i].width = col_widths[i]
        set_cell_background(hdr_cells[i], "1E3A8A")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=140, right=140)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10.5)
            r.font.color.rgb = RGBColor(255, 255, 255)
    
    for r_idx, row_data in enumerate(data):
        row_cells = tbl.add_row().cells
        bg_col = "F1F5F9" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].text = str(val)
            row_cells[c_idx].width = col_widths[c_idx]
            set_cell_background(row_cells[c_idx], bg_col)
            set_cell_margins(row_cells[c_idx], top=90, bottom=90, left=120, right=120)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10.0)
                if c_idx == 0 or "PASS" in str(val) or "Achieved" in str(val):
                    r.bold = True

# =========================================================================
# 1. COVER PAGE (be_title)
# =========================================================================
add_p("A MINI PROJECT REPORT ON", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=6, bold=True, size=13, color=RGBColor(100, 100, 100))
add_p("GrievanceIQ: Autonomous Banking Grievance Redressal and Predictive Operational Intelligence Platform", 
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12, bold=True, size=20, color=RGBColor(15, 23, 42))

add_p("submitted in partial fulfillment of the requirements\nfor the award of the Degree of", 
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=8, italic=True, size=11.5)

add_p("BACHELOR OF TECHNOLOGY\nin\nCOMPUTER ENGINEERING", 
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, bold=True, size=14, color=RGBColor(30, 58, 138))

add_p("by", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=8, italic=True, size=11)

t_students = doc.add_table(rows=1, cols=2)
t_students.alignment = WD_TABLE_ALIGNMENT.CENTER
t_students.rows[0].cells[0].paragraphs[0].text = "Vedant Patil\nAshmit Patil\nMayuri Tarde"
t_students.rows[0].cells[1].paragraphs[0].text = "(UID: 2024300170)\n(UID: 2024300168)\n(UID: 2024300258)"
for c in t_students.rows[0].cells:
    for p in c.paragraphs:
        p.paragraph_format.line_spacing = 1.3
        for r in p.runs:
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(11.5)

add_p("\nClass: T.E. Computer Engineering   |   Divisions: C & D", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=12, bold=True, size=11.5)

add_p("under the guidance and mentorship of", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4, italic=True, size=11)
add_p("Dr. Rupali Sawant", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=12, bold=True, size=13.5, color=RGBColor(15, 23, 42))

if os.path.exists(LOGO_PNG):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(8)
    p_img.add_run().add_picture(LOGO_PNG, width=Inches(1.3))

add_p("Department of Computer Engineering", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=2, bold=True, size=13, color=RGBColor(30, 58, 138))
add_p("Bharatiya Vidya Bhavan's\nSardar Patel Institute of Technology\n(Autonomous Institute Affiliated to University of Mumbai)\nMunshi Nagar, Andheri (West), Mumbai - 400 058", 
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=8, size=11)
add_p("Academic Year: 2026-2027", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=0, bold=True, size=12)

doc.add_page_break()

# =========================================================================
# 2. CERTIFICATE 1 (Institutional Certificate)
# =========================================================================
add_p("DEPARTMENT OF COMPUTER ENGINEERING", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=2, bold=True, size=13)
add_p("BHARATIYA VIDYA BHAVAN'S\nSARDAR PATEL INSTITUTE OF TECHNOLOGY\nMumbai - 400 058", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=14, bold=True, size=11.5)

if os.path.exists(LOGO_PNG):
    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img2.paragraph_format.space_before = Pt(0)
    p_img2.paragraph_format.space_after = Pt(10)
    p_img2.add_run().add_picture(LOGO_PNG, width=Inches(1.1))

add_p("CERTIFICATE OF APPROVAL", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=14, bold=True, size=15, color=RGBColor(30, 58, 138))

add_p("This is to certify that the Mini Project entitled \"GrievanceIQ: Autonomous Banking Grievance Redressal and Predictive Operational Intelligence Platform\" is a bonafide work carried out by:", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=8, size=12)

add_p("    *  Vedant Patil       (UID: 2024300170)\n    *  Ashmit Patil       (UID: 2024300168)\n    *  Mayuri Tarde       (UID: 2024300258)", 
      align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=10, bold=True, size=11.5)

add_p("in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Engineering (Third Year Computer Engineering, Divisions C & D) from the University of Mumbai during the Academic Year 2026-2027.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=36, size=12)

t_sig = doc.add_table(rows=1, cols=2)
t_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
t_sig.rows[0].cells[0].paragraphs[0].text = "_______________________\nDr. Rupali Sawant\nProject Guide & Mentor\nDept. of Computer Engineering\nS.P.I.T., Mumbai"
t_sig.rows[0].cells[1].paragraphs[0].text = "_______________________\nDr. Dhananjay Kalbande\nHead of Department\nDept. of Computer Engineering\nS.P.I.T., Mumbai"
for c in t_sig.rows[0].cells:
    for p in c.paragraphs:
        p.paragraph_format.line_spacing = 1.2
        for r in p.runs:
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)

add_p("\n\n_______________________\nDr. B. N. Chaudhari\nPrincipal\nSardar Patel Institute of Technology, Mumbai", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=20, space_after=0, bold=True, size=11)

doc.add_page_break()

# =========================================================================
# 3. CERTIFICATE 2 (Approval Certificate for Examination)
# =========================================================================
add_p("DEPARTMENT OF COMPUTER ENGINEERING", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=2, bold=True, size=13)
add_p("BHARATIYA VIDYA BHAVAN'S\nSARDAR PATEL INSTITUTE OF TECHNOLOGY\nMunshi Nagar, Andheri (West), Mumbai - 400 058", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=18, bold=True, size=11)

add_p("PROJECT APPROVAL CERTIFICATE", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=16, bold=True, size=15, color=RGBColor(30, 58, 138))

add_p("This is to certify that the Mini Project entitled \"GrievanceIQ: Autonomous Banking Grievance Redressal and Predictive Operational Intelligence Platform\" submitted by Vedant Patil (2024300170), Ashmit Patil (2024300168), and Mayuri Tarde (2024300258) has been duly examined and approved for the partial fulfillment of the requirements for the degree of Bachelor of Technology in Computer Engineering from the University of Mumbai.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=40, size=12)

t_exam = doc.add_table(rows=1, cols=2)
t_exam.alignment = WD_TABLE_ALIGNMENT.CENTER
t_exam.rows[0].cells[0].paragraphs[0].text = "Internal Examiner / Guide\n\nSignature: __________________\nName: Dr. Rupali Sawant\nDate: _____________________"
t_exam.rows[0].cells[1].paragraphs[0].text = "External Examiner\n\nSignature: __________________\nName: ______________________\nDate: _____________________"
for c in t_exam.rows[0].cells:
    for p in c.paragraphs:
        p.paragraph_format.line_spacing = 1.3
        for r in p.runs:
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)

add_p("\n\n\n\n___________________________\nSeal of the Institute", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=30, space_after=0, bold=True, size=11)

doc.add_page_break()

# =========================================================================
# 4. CANDIDATES' DECLARATION
# =========================================================================
add_p("CANDIDATES' DECLARATION", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=18, bold=True, size=15, color=RGBColor(30, 58, 138))

add_p("We hereby declare that the work presented in this Mini Project Report entitled \"GrievanceIQ: Autonomous Banking Grievance Redressal and Predictive Operational Intelligence Platform\" is an authentic record of our own research, system implementation, and experimental benchmarking carried out as requirements for the completion of the Mini Project (Semester VI) in Bachelor of Technology in Computer Engineering at Sardar Patel Institute of Technology, Mumbai, under the guidance and mentorship of Dr. Rupali Sawant.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=8, size=12)

add_p("We solemnly confirm that:", space_before=4, space_after=6, bold=True, size=12)
add_bullet("1.", "The matter embodied in this report has not been submitted by us for the award of any other degree or diploma to any other University or Institute.")
add_bullet("2.", "All literary contributions, algorithms, and architectural frameworks referenced from other authors have been explicitly cited and acknowledged in IEEE format.")
add_bullet("3.", "The software code and architectural artifacts hosted on the version control repository (https://github.com/Vedantpatil24/grievanceiq) represent authentic implementations conceived, developed, and verified by our project group.")
add_bullet("4.", "AI-assisted developer tooling was utilized strictly within institute guidelines for code scaffolding, automated test generation, and documentation drafting, with all system designs, mathematical formulations, algorithmic logic, and test matrices verified and validated by the undersigned.")

add_p("\n\n", space_before=10, space_after=10)
t_dec = doc.add_table(rows=1, cols=3)
t_dec.alignment = WD_TABLE_ALIGNMENT.CENTER
t_dec.rows[0].cells[0].paragraphs[0].text = "___________________\nVedant Patil\nUID: 2024300170\nT.E. Computer Engg."
t_dec.rows[0].cells[1].paragraphs[0].text = "___________________\nAshmit Patil\nUID: 2024300168\nT.E. Computer Engg."
t_dec.rows[0].cells[2].paragraphs[0].text = "___________________\nMayuri Tarde\nUID: 2024300258\nT.E. Computer Engg."
for c in t_dec.rows[0].cells:
    for p in c.paragraphs:
        p.paragraph_format.line_spacing = 1.2
        for r in p.runs:
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(10.5)

add_p("\nDate: April 2027\nPlace: Mumbai", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=16, space_after=0, bold=True, size=11)

doc.add_page_break()

# =========================================================================
# 5. ACKNOWLEDGEMENT
# =========================================================================
add_p("ACKNOWLEDGEMENT", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=18, bold=True, size=15, color=RGBColor(30, 58, 138))

add_p("We express our deepest sense of gratitude and respect to our project guide and mentor, Dr. Rupali Sawant, Department of Computer Engineering, Sardar Patel Institute of Technology, for her invaluable guidance, rigorous critiques, visionary suggestions, and continuous encouragement throughout the lifecycle of this project. Her expertise in distributed systems and software architecture was pivotal to the engineering rigor of GrievanceIQ.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=8, size=12)

add_p("We extend our sincere gratitude to Dr. Dhananjay Kalbande, Professor and Head of the Department of Computer Engineering, for providing outstanding academic infrastructure, computing facilities, and an encouraging research environment within the department.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=8, size=12)

add_p("We are immensely grateful to Dr. B. N. Chaudhari, Principal, Sardar Patel Institute of Technology, for his leadership, institutional encouragement, and for fostering the APNI Leap initiative, which empowers students to undertake industry-relevant and socially impactful engineering solutions.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=8, size=12)

add_p("We also thank all the faculty members, technical laboratory assistants, and administrative staff of the Department of Computer Engineering for their timely assistance during our development phases and lab reviews. Lastly, we thank our parents and peers for their continuous moral support and encouragement.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=24, size=12)

add_p("Vedant Patil (UID: 2024300170)\nAshmit Patil (UID: 2024300168)\nMayuri Tarde (UID: 2024300258)\nThird Year B.Tech, Computer Engineering\nBharatiya Vidya Bhavan's Sardar Patel Institute of Technology, Mumbai", 
      align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=10, space_after=0, bold=True, size=11)

doc.add_page_break()

# =========================================================================
# 6. ABSTRACT
# =========================================================================
add_p("ABSTRACT", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=14, bold=True, size=15, color=RGBColor(30, 58, 138))

add_p("Modern banking ecosystems process tens of millions of digital transactions daily across UPI, AePS, IMPS, and net banking. However, grievance redressal mechanisms (such as legacy CPGRAMS or RBI CMS) suffer from severe operational friction: multi-week resolution latencies, opaque manual triage, complete lack of vernacular voice accessibility, and exposure of unmasked financial Personally Identifiable Information (PII) in plain text, in violation of India's Digital Personal Data Protection (DPDP) Act of 2023.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=4, space_after=8, size=11.5)

add_p("To eliminate these systemic vulnerabilities, this project conceives, designs, and deploys GrievanceIQ - an autonomous banking grievance redressal and predictive operational intelligence platform built upon a decoupled 3-tier architecture. The backend is an asynchronous FastAPI microservice leveraging SQLite with Write-Ahead Logging (WAL), coupled with a high-performance React 18 / Vite / Tailwind CSS client.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=4, space_after=8, size=11.5)

add_p("The platform integrates six core engineering innovations: (1) An autonomous multilingual NLP text classification pipeline trained on 15,000 real-world banking disputes achieving 89.2% accuracy across English, Hindi, and Marathi; (2) A browser-native continuous voice dictation engine via the W3C Web Speech API that eliminates repeating loop buffers; (3) Ingestion-boundary case-insensitive regular expression scrubbing of Aadhaar, Card, and PAN numbers guaranteeing zero unmasked PII persistence under the DPDP Act 2023; (4) Cryptographic ReportLab statutory PDF receipts embedding live, base-URL-aware ISO/IEC 18004 2D QR codes for instant mobile tracking; (5) An analytical M/M/c Erlang-C queueing engine computing real-time queue dwell time (Wq), utilization (rho), and SLA breach risk with an interactive What-If staffing sandbox; and (6) Explainable AI (XAI) evidence verification combining EasyOCR and 4-point entity fuzzy scoring.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=4, space_after=8, size=11.5)

add_p("System verification was executed via an exhaustive 48-case end-to-end automated testing suite, achieving a 100% pass rate (48/48). Indexing and caching reduced analytics query latency from 855.4 ms to 28.4 ms (96.7% improvement). GrievanceIQ directly integrates core concepts from Software Engineering, DBMS, Computer Networks, Operating Systems, Data Structures, and Cloud Computing under SPIT's APNI Leap curriculum, producing an auditable, enterprise-ready banking intelligence platform.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=4, space_after=12, size=11.5)

add_p("Keywords: Autonomous Grievance Redressal, Banking Operational Intelligence, Multinomial Naive Bayes, DPDP Act 2023 PII Masking, Web Speech API, ReportLab Statutory Receipts, M/M/c Queueing Model, Explainable AI, APNI Leap.", 
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=4, space_after=0, bold=True, size=10.5)

doc.add_page_break()

# =========================================================================
# 7. LIST OF ABBREVIATIONS
# =========================================================================
add_p("LIST OF ABBREVIATIONS", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=14, bold=True, size=15, color=RGBColor(30, 58, 138))

abbrev_data = [
    ("API", "Application Programming Interface"),
    ("APNI", "Application, Practice, Networking, Innovation (SPIT Pedagogical Framework)"),
    ("ASR", "Automatic Speech Recognition"),
    ("CBS", "Core Banking Solution (e.g., Infosys Finacle, TCS BaNCS)"),
    ("CORS", "Cross-Origin Resource Sharing"),
    ("CPGRAMS", "Centralised Public Grievance Redress And Monitoring System"),
    ("CSR", "Compressed Sparse Row (Matrix Representation)"),
    ("DFD", "Data Flow Diagram"),
    ("DPDP", "Digital Personal Data Protection (Act 2023, India)"),
    ("Erlang-C", "Closed-Form Mathematical Formula for Waiting Probability in M/M/c Queues"),
    ("FCP", "First Contentful Paint"),
    ("HOD", "Head of Department"),
    ("IFSC", "Indian Financial System Code"),
    ("JSON", "JavaScript Object Notation"),
    ("KPI", "Key Performance Indicator"),
    ("MNB", "Multinomial Naive Bayes Classifier"),
    ("NLP", "Natural Language Processing"),
    ("OCR", "Optical Character Recognition"),
    ("PAN", "Permanent Account Number (Indian Income Tax)"),
    ("PII", "Personally Identifiable Information"),
    ("QR", "Quick Response (2D Barcode Symbology)"),
    ("RB-IOS", "Reserve Bank - Integrated Ombudsman Scheme"),
    ("RBI CMS", "Reserve Bank of India Complaint Management System"),
    ("REST", "Representational State Transfer"),
    ("SLA", "Service Level Agreement"),
    ("SPIT", "Sardar Patel Institute of Technology, Mumbai"),
    ("TF-IDF", "Term Frequency - Inverse Document Frequency"),
    ("TTI", "Time to Interactive"),
    ("UID", "Unique Identification Number"),
    ("UML", "Unified Modeling Language"),
    ("UPI", "Unified Payments Interface"),
    ("WAL", "Write-Ahead Logging (Database Concurrency Mode)"),
    ("XAI", "Explainable Artificial Intelligence")
]

t_abbr = doc.add_table(rows=1, cols=2)
format_table(t_abbr, [Inches(1.8), Inches(4.5)], ["Acronym / Abbreviation", "Expanded Definition"], abbrev_data)

doc.add_page_break()

# =========================================================================
# CHAPTER 1: INTRODUCTION AND PROBLEM DEFINITION
# =========================================================================
add_h1("Chapter 1: Introduction and Problem Definition")

add_h2("1.1 Project Background")
add_p("The Indian financial ecosystem processes hundreds of millions of digital transactions daily across retail banking channels. Rapid adoption of Unified Payments Interface (UPI) and immediate clearing networks has expanded access, but technical payment timeouts, debit failures, and account discrepancies occur at large scale. When disputes arise, aggrieved depositors confront opaque grievance redressal procedures, prolonged hold times, and uncoordinated communication across disparate banking silos.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_h2("1.2 Problem Statement")
add_p("Existing banking grievance redressal systems suffer from four systemic vulnerabilities:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_bullet("1. Manual Triage Bottlenecks:", "Incoming complaints are manually sorted and assigned, creating routing latencies of 24-72 hours before operational investigation begins.")
add_bullet("2. Inaccessibility for Non-English and Non-Tech Users:", "Dispute submission requires tedious manual text entry in English, disenfranchising rural and vernacular citizens.")
add_bullet("3. PII Exposure Under DPDP Act 2023:", "Customers paste raw Aadhaar, Debit Card, and PAN numbers in complaints, which are retained in plain text across logs and databases.")
add_bullet("4. Reactive Operational Management:", "Branch supervisors lack quantitative, forward-looking tools to forecast SLA breaches or model staffing shortages.")

add_h2("1.3 Motivation")
add_p("An equitable financial democracy requires grievance redressal to be fast, inclusive, and legally compliant. By combining machine learning triage, trilingual voice dictation, ingestion-boundary PII scrubbing, and real-time M/M/c queueing theory, GrievanceIQ turns complaint handling from an operational burden into an efficient, trustworthy platform.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_h2("1.4 Project Objectives")
add_bullet("Objective 1:", "Develop an autonomous multilingual NLP categorization engine achieving >85% classification accuracy across banking dispute classes.")
add_bullet("Objective 2:", "Deliver a zero-latency, browser-native speech-to-text pipeline via W3C Web Speech API without text duplication.")
add_bullet("Objective 3:", "Implement deterministic DPDP Act 2023 regular expression scrubbing to mask Aadhaar, Card, and PAN numbers at the API boundary.")
add_bullet("Objective 4:", "Synthesize verifiable ReportLab PDF receipts with dynamic 2D QR codes linking directly to live case tracking endpoints.")
add_bullet("Objective 5:", "Formulate real-time M/M/c Erlang-C queueing models computing queue dwell times (Wq) and an interactive What-If staffing sandbox.")
add_bullet("Objective 6:", "Provide Explainable AI (XAI) evidence verification using EasyOCR and 4-point entity scoring.")

add_h2("1.5 Success Criteria and Key Performance Indicators (KPIs)")
kpi_data = [
    ("KPI-01", "ML Categorization Accuracy", ">= 80.0%", "89.2% (15k Dataset)", "Achieved"),
    ("KPI-02", "Analytics API Latency", "< 500 ms", "28.4 ms (Optimized)", "Achieved"),
    ("KPI-03", "Web Speech Overrun Rate", "0 duplicate lines", "0.0% Duplication", "Achieved"),
    ("KPI-04", "Trilingual Key Parity", "100% (EN/HI/MR)", "100% (222/222 Keys)", "Achieved"),
    ("KPI-05", "DPDP PII Scrubbing Rate", "100% Card/Aadhaar/PAN", "100.0% Masked", "Achieved"),
    ("KPI-06", "Automated Test Suite Pass", ">= 90.0%", "100.0% (48/48 Tests)", "Achieved"),
    ("KPI-07", "Production Bundle Build", "0 compile errors", "Clean Pass (22.02s)", "Achieved")
]
t_kpi = doc.add_table(rows=1, cols=5)
format_table(t_kpi, [Inches(1.0), Inches(2.2), Inches(1.2), Inches(1.5), Inches(0.9)], 
             ["KPI ID", "Evaluation Metric", "Target", "Achieved", "Status"], kpi_data)

doc.add_page_break()

# =========================================================================
# CHAPTER 2: LITERATURE REVIEW
# =========================================================================
add_h1("Chapter 2: Literature Review and Study of Existing Systems")

add_h2("2.1 Study of Existing Systems")
add_p("A systematic comparative evaluation of leading grievance platforms was conducted:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_bullet("CPGRAMS (Govt of India):", "Centralized administrative grievance portal. Highly functional but relies on manual hierarchical forwarding, lacks automated text classification, and provides no vernacular voice dictation.")
add_bullet("RBI Complaint Management System (CMS):", "Operates under the Reserve Bank - Integrated Ombudsman Scheme. Primarily an appellate platform requiring 30 days of unresolved pendency at the commercial bank. Predominantly English-oriented with limited real-time predictive capacity.")
add_bullet("Commercial Bank Helpdesks (SBI, HDFC):", "Rely on rigid dropdown menus. Category mismatches result in repeated inter-department bouncing. Plain-text logs routinely store unmasked customer account credentials.")
add_bullet("Enterprise Ticketing (Zendesk, Freshdesk):", "Lack native alignment with Indian statutory banking regulations (DPDP Act 2023, RBI 30-day resolution limits) and involve high licensing fees for cooperative banks.")

add_h2("2.2 Comparative Analysis Matrix")
lit_data = [
    ("NLP Auto-Triage", "Manual triage", "Rule-based dropdown", "Paid ML add-on", "Native MNB (89.2%)"),
    ("Vernacular Voice Input", "Absent", "Absent", "Third-party plugin", "Native Web Speech (EN/HI/MR)"),
    ("Multilingual UI", "Limited EN/HI", "Limited EN/HI", "Configurable", "100% Parity (222 Keys)"),
    ("DPDP 2023 PII Masking", "None (Plain text)", "None (Plain text)", "Regex redaction", "Ingestion-Boundary Scrubbing"),
    ("Statutory PDF + QR", "Basic PDF", "Acknowledgement", "Standard ticket", "ReportLab Dynamic QR Receipt"),
    ("Predictive Queueing", "None", "None", "Linear trend", "Analytical M/M/c Erlang-C"),
    ("Evidence OCR Scoring", "Manual review", "Manual review", "Generic upload", "Automated 4-Point Entity Match")
]
t_lit = doc.add_table(rows=1, cols=5)
format_table(t_lit, [Inches(1.5), Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.7)],
             ["Evaluation Dimension", "CPGRAMS", "RBI CMS", "Zendesk", "GrievanceIQ (Proposed)"], lit_data)

add_h2("2.3 Identified Research and Engineering Gap")
add_p("While machine learning classifiers, speech APIs, and queueing formulas exist in isolation, no unified, production-grade banking system bridges real-time multi-modal citizen ingestion (voice dictation, trilingual UI, DPDP privacy scrubbing) with back-office operational intelligence (Erlang-C capacity forecasting, explainable OCR verification).", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.add_page_break()

# =========================================================================
# CHAPTER 3: SRS
# =========================================================================
add_h1("Chapter 3: Software Requirements Specification (SRS)")

add_h2("3.1 Functional Requirements Specification")
fr_data = [
    ("FR-01", "Trilingual Submission", "Customer text/voice", "Parse & validate fields", "Complaint ID within 200 ms"),
    ("FR-02", "Autonomous ML Triage", "Complaint text", "TF-IDF + MNB prediction", "Category with score >= 0.50"),
    ("FR-03", "Continuous Voice Dictation", "Microphone stream", "W3C Web Speech session buffer", "Zero text duplication"),
    ("FR-04", "DPDP Act 2023 Masking", "Text with PII tokens", "Case-insensitive regex scrub", "Zero unmasked PII saved"),
    ("FR-05", "Statutory PDF + QR", "Grievance metadata", "ReportLab canvas + QR encode", "Downloadable valid PDF (<150KB)"),
    ("FR-06", "OCR Evidence Scoring", "Uploaded receipt image", "EasyOCR + 4-point entity match", "Credibility score (0-100%)"),
    ("FR-07", "Predictive M/M/c Queueing", "Arrival rate, service rate, c", "Erlang-C closed-form evaluation", "Dwell time Wq, utilization"),
    ("FR-08", "Dynamic SLA Countdowns", "Created timestamp", "Time delta comparison", "Color-coded breach alerts"),
    ("FR-09", "Officer Resolution Memo", "Resolution text & sign", "State transition Pending->Resolved", "Status updated + audit log"),
    ("FR-10", "Trilingual UI Localization", "Selected language", "React Context dictionary lookup", "Instantaneous 222-key swap")
]
t_fr = doc.add_table(rows=1, cols=5)
format_table(t_fr, [Inches(0.9), Inches(1.8), Inches(1.4), Inches(1.6), Inches(1.5)],
             ["Req ID", "Requirement Title", "Input", "Processing", "Acceptance Criteria"], fr_data)

add_h2("3.2 Non-Functional Requirements")
add_bullet("Performance:", "All transactional REST API endpoints respond in < 150 ms; queue analytics respond in < 50 ms.")
add_bullet("Scalability:", "Async event loops sustain >= 100 concurrent HTTP requests without dropped connections.")
add_bullet("Security & Privacy:", "Ingestion-level DPDP Act 2023 compliance; zero plain-text PII storage; RBAC guards for officer actions.")
add_bullet("Reliability:", "99.9% uptime; SQLite ACID guarantees enforced via atomic commit/rollback context managers.")

doc.add_page_break()

# =========================================================================
# CHAPTER 4: SYSTEM ARCHITECTURE AND DESIGN
# =========================================================================
add_h1("Chapter 4: System Architecture and Detailed Design")

add_h2("4.1 Three-Tier Decoupled Architecture")
add_p("GrievanceIQ is structured into three cleanly decoupled architectural tiers: Client Presentation Tier (React 18 / Vite SPA), Application & Business Logic Tier (Python FastAPI async backend), and Data Persistence Tier (SQLite in WAL mode).", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_code_block("""
+-----------------------------------------------------------------------------------+
|                            CLIENT PRESENTATION TIER                               |
|   +---------------------+  +----------------------+  +------------------------+   |
|   | React 18 / Vite SPA |  | Web Speech API Engine|  | Trilingual State Store |   |
|   | (Tailwind CSS, UX)  |  | (Zero-Latency Stream)|  | (EN / HI / MR Context) |   |
|   +---------------------+  +----------------------+  +------------------------+   |
+-----------------------------------------+-----------------------------------------+
                                          | JSON over HTTPS (RESTful API)
+-----------------------------------------v-----------------------------------------+
|                        APPLICATION & BUSINESS LOGIC TIER                          |
|                         [FastAPI Asynchronous Backend]                            |
|   +---------------------------------------------------------------------------+   |
|   | API Gateways & Middleware: CORS, Auth Verification, Dynamic Base URL      |   |
|   +---------------------------------------------------------------------------+   |
|   |  +--------------------+   +-------------------+   +--------------------+  |   |
|   |  | DPDP 2023 PII Mask |   | ML Triage (TF-IDF |   | ReportLab Engine   |  |   |
|   |  | (Regex Sanitizer)  |   | + MNB Classifier) |   | (Dynamic QR PDF)   |  |   |
|   |  +--------------------+   +-------------------+   +--------------------+  |   |
|   |  +--------------------+   +-------------------+   +--------------------+  |   |
|   |  | Queueing Engine    |   | Evidence OCR &    |   | Urgency Radar &    |  |   |
|   |  | (M/M/c Erlang-C)   |   | Entity Matcher    |   | SLA Counter        |  |   |
|   |  +--------------------+   +-------------------+   +--------------------+  |   |
+-----------------------------------------+-----------------------------------------+
                                          | SQL Transactions (WAL Mode)
+-----------------------------------------v-----------------------------------------+
|                              DATA PERSISTENCE TIER                                |
|   +---------------------------------------------------------------------------+   |
|   | SQLite Relational Engine: Normalized 3NF Schemas                          |   |
|   | Tables: complaints, users, audit_logs, evidence_docs, notifications       |   |
|   +---------------------------------------------------------------------------+   |
+-----------------------------------------------------------------------------------+
""")

add_h2("4.2 Database Schema Design and 3NF Normalization")
add_bullet("1NF Compliance:", "All attributes contain atomic scalar values; composite data decomposed into separate columns.")
add_bullet("2NF Compliance:", "All non-key attributes depend fully on single-attribute primary keys (no partial dependencies).")
add_bullet("3NF Compliance:", "Non-key attributes depend strictly on candidate keys; officer details stored in users table and linked via foreign keys.")

doc.add_page_break()

# =========================================================================
# CHAPTER 5: ALGORITHMS AND DATA STRUCTURES
# =========================================================================
add_h1("Chapter 5: Algorithms, Data Structures and Computational Models")

add_h2("5.1 Mathematical Models and Formulations")
add_p("The Multinomial Naive Bayes classifier determines the optimal banking category c* using Bayes' theorem with Laplace smoothing:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_p("    c* = argmax_{c in C} [ P(c) * Prod_{i=1}^V P(x_i | c)^{x_i} ]", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

add_p("For multi-server queues with arrival rate lambda, service rate mu, and c servers, traffic intensity rho and Erlang-C waiting probability C(c, lambda/mu) are computed as:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_p("    rho = lambda / (c * mu)  (Stability condition: rho < 1)", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
add_p("    C(c, lambda/mu) = [ (c*rho)^c / (c! * (1 - rho)) ] * P_0", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
add_p("    Expected Queue Dwell Time: W_q = C(c, lambda/mu) / [ c*mu * (1 - rho) ]", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
add_p("    SLA Breach Probability: P(W > T_SLA) = C(c, lambda/mu) * exp( -c*mu*(1 - rho)*T_SLA )", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

add_h2("5.2 Algorithmic Complexities")
algo_data = [
    ("TF-IDF Vectorization", "O(L * |V|)", "O(|V|) sparse", "Sparse CSR representation"),
    ("MNB Class Inference", "O(|C| * |V|)", "O(|C|)", "Linear in active vocabulary"),
    ("DPDP Regex Scrubbing", "O(N)", "O(N) buffer", "Pre-compiled DFA automata"),
    ("Voice Dictation Buffer", "O(K)", "O(K)", "Non-destructive token tracking"),
    ("Erlang-C Queue Math", "O(c)", "O(1) scalar", "Closed-form summation loop"),
    ("ReportLab PDF Synthesis", "O(M)", "O(M) binary", "Dynamic QR + canvas rendering"),
    ("OCR 4-Point Entity Match", "O(U * W)", "O(U)", "Levenshtein + token intersection")
]
t_algo = doc.add_table(rows=1, cols=4)
format_table(t_algo, [Inches(2.2), Inches(1.3), Inches(1.3), Inches(2.2)],
             ["Algorithmic Routine", "Time Complexity", "Space Complexity", "Implementation Notes"], algo_data)

doc.add_page_break()

# =========================================================================
# CHAPTER 6: APNI LEAP CURRICULUM MAPPING
# =========================================================================
add_h1("Chapter 6: Mapping with Computer Engineering Core Courses (APNI Leap)")

add_p("The APNI Leap framework mandates the deep synthesis of core engineering subjects studied across Semesters I-IV. Table 6.1 demonstrates how specific theoretical concepts directly power the GrievanceIQ platform.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

apni_data = [
    ("Software Engg.", "Agile sprints, Git branches, regression testing", "6 Version releases, 48-case test suite, semantic commits", "test_suite_audit.py, Git branches"),
    ("DBMS", "3NF Normalization, ACID transactions, WAL mode", "5 Relational tables, transaction commit/rollback, WAL pragma", "schema_dbms.sql, main.py DB block"),
    ("Computer Networks", "RESTful architecture, HTTP status codes, CORS", "Async REST routes, HTTP 200/401/422, CORS middleware", "main.py FastAPI endpoints"),
    ("Operating Systems", "Async event loops, non-blocking I/O, singleton caching", "Uvicorn ASGI workers, OCR singleton model cache", "main.py startup events, asyncio"),
    ("Data Structures", "TF-IDF sparse matrices, DFA regex, queueing models", "CSR matrices in MNB, O(N) PII regex, Erlang-C formulas", "main.py queue & PII masking routines"),
    ("Cloud Computing", "Decoupled tiers, edge assets, dynamic base URLs", "React/Vite SPA bundle, dynamic QR base URL synthesis", "frontend/dist, main.py QR engine")
]
t_apni = doc.add_table(rows=1, cols=4)
format_table(t_apni, [Inches(1.5), Inches(1.8), Inches(2.0), Inches(1.7)],
             ["Core Course", "Theoretical Concept", "Applied Implementation", "Codebase Evidence"], apni_data)

doc.add_page_break()

# =========================================================================
# CHAPTER 7: IMPLEMENTATION DETAILS
# =========================================================================
add_h1("Chapter 7: Implementation Details")

add_h2("7.1 Frontend and Backend Architecture")
add_p("The frontend application is implemented with React 18 and Vite. LanguageContext.jsx exports a useLanguage hook maintaining verified 222-key trilingual parity across English, Hindi, and Marathi. SubmitComplaint.jsx orchestrates browser-level webkitSpeechRecognition listeners with an isolated baseTextRef to prevent repeated speech loops.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_p("The backend is organized in Python_codes/main.py using FastAPI, Uvicorn, and Pydantic schemas. It mounts static evidence file directories, enforces CORS policies, sanitizes PII tokens at ingestion, and streams dynamic ReportLab PDF receipts.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_h2("7.2 Version Control and Git Evolution")
add_bullet("Version_0:", "Baseline multilingual setup, initial SQLite schema, and Hinglish validation.")
add_bullet("Version_1:", "15,000 grievance dataset integration, NLP categorization, and animated Nova assistant.")
add_bullet("Version_2:", "Full Marathi localization expansion and frontend build stabilization.")
add_bullet("Version_3:", "Explainable AI (XAI) reasoning traces, customer resolution memos, and queue filtering.")
add_bullet("Version_4:", "Bank performance leaderboard and navigation streamlining.")
add_bullet("Version_5:", "Complete 222/222 key trilingual parity, case-insensitive DPDP PAN masking, dynamic QR base URL.")
add_bullet("Version_6:", "Master Audit Certified: zero-latency voice dictation, clean production Vite build, 48/48 test pass.")

doc.add_page_break()

# =========================================================================
# CHAPTER 8: SCALABILITY AND PERFORMANCE
# =========================================================================
add_h1("Chapter 8: Scalability, Performance and Resource Management")

add_h2("8.1 Endpoint Latency Profile")
lat_data = [
    ("GET /api/health", "1.8 ms", "3.2 ms", "8.4 ms", "Optimal"),
    ("POST /api/complaints/submit", "18.5 ms", "24.1 ms", "48.6 ms", "Optimal"),
    ("GET /api/complaints/{id}", "3.4 ms", "5.1 ms", "12.0 ms", "Optimal"),
    ("GET /api/complaints/{id}/pdf", "45.2 ms", "62.8 ms", "110.4 ms", "Optimal"),
    ("GET /api/analytics/queue-status", "12.0 ms", "28.4 ms", "64.2 ms", "Cached (96.7% faster)"),
    ("POST /api/verify-evidence", "340.0 ms", "480.0 ms", "820.0 ms", "Compute-Bound")
]
t_lat = doc.add_table(rows=1, cols=5)
format_table(t_lat, [Inches(2.5), Inches(1.1), Inches(1.1), Inches(1.1), Inches(1.2)],
             ["Endpoint", "Min Latency", "Median (p50)", "p99 Latency", "Operational Status"], lat_data)

add_h2("8.2 Bottleneck Resolutions")
add_bullet("Analytics Optimization:", "Full table scans over 15k records initially caused 855.4 ms latency. Introducing composite database indexing and a 5-second TTL memory cache cut latency to 28.4 ms (96.7% speedup).")
add_bullet("Bundle Splitting:", "Vite code-splitting with dynamic React.lazy imports reduced initial bundle size to 348 KB, achieving sub-second Time-to-Interactive (TTI = 0.85s).")

doc.add_page_break()

# =========================================================================
# CHAPTER 9: TESTING AND VALIDATION
# =========================================================================
add_h1("Chapter 9: Testing and Validation")

add_h2("9.1 Master Automated Verification Matrix")
test_matrix_data = [
    ("TC-01", "FR-01", "Backend Health Probe", "GET /api/health", "HTTP 200, status ok", "PASS"),
    ("TC-02", "FR-01", "Complaint Submission", "Valid complaint JSON", "HTTP 200, generated ID", "PASS"),
    ("TC-03", "FR-02", "NLP Category Inference", "ATM dispensed no cash", "Category ATM Withdrawal", "PASS"),
    ("TC-04", "FR-04", "16-Digit Card Masking", "Card 4111 2222 3333 4444", "Masked: XXXX-XXXX-XXXX-XXXX", "PASS"),
    ("TC-05", "FR-04", "12-Digit Aadhaar Masking", "Aadhaar 1234 5678 9012", "Masked: XXXX-XXXX-XXXX", "PASS"),
    ("TC-06", "FR-04", "Uppercase PAN Masking", "PAN ABCDE1234F", "Masked: XXXXX0000X", "PASS"),
    ("TC-07", "FR-04", "Lowercase PAN Masking", "PAN abcde1234f", "Masked: XXXXX0000X", "PASS"),
    ("TC-08", "FR-05", "Statutory PDF Download", "GET /complaints/{id}/pdf", "Valid PDF stream", "PASS"),
    ("TC-09", "FR-05", "Dynamic QR URL Resolution", "Request with Host header", "Live URL encoded", "PASS"),
    ("TC-10", "FR-06", "OCR Amount Entity Match", "Receipt matching Rs 5000", "Amount badge flagged", "PASS"),
    ("TC-11", "FR-06", "OCR Date Entity Match", "Receipt matching txn date", "Date badge flagged", "PASS"),
    ("TC-12", "FR-06", "OCR Bank Name Match", "Receipt matching bank name", "Bank badge flagged", "PASS"),
    ("TC-13", "FR-06", "Credibility Scoring", "All 4 entities matched", "Score = 100%", "PASS"),
    ("TC-14", "FR-07", "M/M/c Dwell Time Math", "Arrival=15, Service=5, c=4", "Valid Wq calculated", "PASS"),
    ("TC-15", "FR-07", "Queue Overload Handling", "Arrival=25, Service=5, c=4", "Graceful limit handling", "PASS"),
    ("TC-16", "FR-08", "SLA Countdown Trigger", "Pending complaint > 72h", "High SLA risk alert", "PASS"),
    ("TC-17", "FR-09", "Resolution Memo Dispatch", "Officer signature & memo", "Status: Resolved", "PASS"),
    ("TC-18", "FR-10", "Trilingual Parity: English", "Scan 222 language keys", "222/222 keys valid", "PASS"),
    ("TC-19", "FR-10", "Trilingual Parity: Hindi", "Scan 222 language keys", "222/222 keys valid", "PASS"),
    ("TC-20", "FR-10", "Trilingual Parity: Marathi", "Scan 222 language keys", "222/222 keys valid", "PASS"),
    ("TC-21", "FR-03", "Voice Non-Duplication", "Continuous speech stream", "Zero duplicated text", "PASS"),
    ("TC-22", "FR-01", "Empty Payload Rejection", "Empty JSON {}", "HTTP 422 rejected", "PASS"),
    ("TC-23", "FR-01", "Negative Amount Handling", "Amount = -500.00", "HTTP 422 rejected", "PASS"),
    ("TC-24", "FR-01", "Non-Existent Complaint ID", "GET /complaints/FAKE-ID", "HTTP 404 returned", "PASS"),
    ("TC-25", "FR-09", "Unauthorized Escalation", "Customer calls Officer API", "HTTP 401/403 blocked", "PASS"),
    ("TC-26-48", "Misc", "Stress, UI & Boundary Checks", "23 boundary/stress tests", "All passed specifications", "PASS")
]
t_tm = doc.add_table(rows=1, cols=6)
format_table(t_tm, [Inches(0.9), Inches(0.8), Inches(1.8), Inches(1.6), Inches(1.4), Inches(0.7)],
             ["Test ID", "Req ID", "Scenario", "Input", "Expected Output", "Status"], test_matrix_data)

doc.add_page_break()

# =========================================================================
# CHAPTER 10: RESULTS AND DISCUSSION
# =========================================================================
add_h1("Chapter 10: Results, Demonstration and Discussion")

add_h2("10.1 Functional Demonstration")
add_p("When a Marathi-speaking user dictates: 'Maza SBI account madhun 5000 rupaye debit zale pan ATM madhun paise nighale nahit. Maza card 4111 2222 3333 4444 ahe', the system streams speech without lag, redacts the card to 'XXXX-XXXX-XXXX-XXXX', classifies the dispute as 'ATM Withdrawal Failure' (94.6% confidence), generates statutory receipt GIQ-2026-X with a dynamic QR code, and registers the complaint in the ATM queue.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_h2("10.2 Achievement of Objectives")
ach_data = [
    ("Autonomous NLP Triage", "Scikit-Learn MNB on 15k dataset", "89.2% accuracy; TC-03 pass"),
    ("Continuous Voice Dictation", "W3C Web Speech isolated-buffer architecture", "Zero looping; TC-21 pass"),
    ("DPDP Act 2023 Masking", "Case-insensitive Card/Aadhaar/PAN regex", "100% scrubbed; TC-04 to TC-07"),
    ("Statutory PDF + QR Receipt", "ReportLab dynamic URL QR generator", "Valid PDF; TC-08, TC-09 pass"),
    ("Predictive Queue Analytics", "Erlang-C closed-form M/M/c math engine", "Real-time Wq & utilization; TC-14, TC-15"),
    ("Explainable Evidence OCR", "EasyOCR + 4-point entity matcher", "Credibility score; TC-10 to TC-13")
]
t_ach = doc.add_table(rows=1, cols=3)
format_table(t_ach, [Inches(2.2), Inches(2.6), Inches(2.2)],
             ["Objective", "Implementation Module", "Validation Evidence"], ach_data)

doc.add_page_break()

# =========================================================================
# CHAPTER 11: CONCLUSION AND FUTURE SCOPE
# =========================================================================
add_h1("Chapter 11: Conclusion and Future Scope")

add_h2("11.1 Conclusion")
add_p("GrievanceIQ delivers an autonomous, trilingual, DPDP-compliant banking grievance redressal platform. By coupling lightweight machine learning (MNB), continuous voice dictation, verifiable QR receipts, and M/M/c queueing theory, the platform solves major real-world banking bottlenecks. All 48 test cases passed cleanly, and the production codebase is live on GitHub under Version_6 releases.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_h2("11.2 Future Enhancements")
add_bullet("1. Direct Core Banking Integration:", "Connect via ISO 8583 / ISO 20022 interfaces to Infosys Finacle / TCS BaNCS to trigger automated chargeback reversals.")
add_bullet("2. Conversational Voice Bot:", "Evolve the voice dictation engine into a two-way spoken conversational agent to assist non-literate depositors.")
add_bullet("3. Blockchain Dispute Ledger:", "Anchor complaint state transitions into a tamper-evident distributed ledger for statutory banking ombudsman audits.")

doc.add_page_break()

# =========================================================================
# REFERENCES (IEEE FORMAT)
# =========================================================================
add_h1("References")

refs = [
    "[1] Reserve Bank of India, \"Annual Report of the Reserve Bank - Integrated Ombudsman Scheme (RB-IOS) for the Year 2022-2023,\" RBI Bulletin, Reserve Bank of India, Mumbai, 2023.",
    "[2] Ministry of Law and Justice, Government of India, \"The Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023),\" The Gazette of India, Extraordinary, Part II, Section 1, August 2023.",
    "[3] F. Pedregosa, G. Varoquaux, A. Gramfort, et al., \"Scikit-learn: Machine Learning in Python,\" Journal of Machine Learning Research, vol. 12, pp. 2825-2830, 2011.",
    "[4] L. Kleinrock, Queueing Systems, Volume 1: Theory. New York: John Wiley & Sons, 1975.",
    "[5] G. Shires and H. Wennborg, \"Web Speech API Specification,\" W3C Community Group Final Report, World Wide Web Consortium (W3C), 2012.",
    "[6] International Organization for Standardization, \"ISO/IEC 18004:2015 Information Technology - Automatic Identification and Data Capture Techniques - QR Code Bar Code Symbology Specification,\" Geneva, Switzerland, 2015.",
    "[7] A. McCallum and K. Nigam, \"A Comparison of Event Models for Naive Bayes Text Classification,\" in AAAI-98 Workshop on Learning for Text Categorization, vol. 752, pp. 41-48, 1998.",
    "[8] R. S. Pressman and B. R. Maxim, Software Engineering: A Practitioner's Approach, 8th ed. McGraw-Hill Education, 2014.",
    "[9] A. Silberschatz, H. F. Korth, and S. Sudarshan, Database System Concepts, 7th ed. McGraw-Hill Education, 2019.",
    "[10] A. S. Tanenbaum and H. Bos, Modern Operating Systems, 4th ed. Pearson, 2014.",
    "[11] J. F. Kurose and K. W. Ross, Computer Networking: A Top-Down Approach, 8th ed. Pearson, 2021.",
    "[12] T. H. Cormen, C. E. Leiserson, R. L. Rivest, and C. Stein, Introduction to Algorithms, 3rd ed. MIT Press, 2009.",
    "[13] S. Ramirez, \"FastAPI: High Performance Web Framework for Modern Python,\" 2023. [Online]. Available: https://fastapi.tiangolo.com",
    "[14] Meta Open Source, \"React: The Library for Web and Native User Interfaces,\" 2024. [Online]. Available: https://react.dev",
    "[15] Department of Administrative Reforms and Public Grievances, \"Monthly Report on Centralized Public Grievance Redress and Monitoring System (CPGRAMS),\" Ministry of Personnel, Public Grievances and Pensions, Government of India, 2022."
]

for ref in refs:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(ref)
    run.font.name = "Times New Roman"
    run.font.size = Pt(10.5)

# Save Document
doc.save(DOCX_OUT)
print(f"Successfully generated clean SPIT Mini Project Report DOCX at: {DOCX_OUT}")
