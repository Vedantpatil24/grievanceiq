"""
Builds an ATS-Friendly Professional Resume for Vedant Dinkar Patil
incorporating GrievanceIQ in place of Customer Churn Strategy Analysis.
"""
import os
import subprocess
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_resume():
    doc = docx.Document()
    
    # 0.5 inch margins for 1-page clean ATS formatting
    for section in doc.sections:
        section.top_margin = Inches(0.45)
        section.bottom_margin = Inches(0.45)
        section.left_margin = Inches(0.5)
        section.right_margin = Inches(0.5)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        
    normal = doc.styles['Normal']
    normal.font.name = 'Calibri'
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = RGBColor(30, 30, 30)
    
    def add_sec_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(title.upper())
        run.bold = True
        run.font.name = 'Calibri'
        run.font.size = Pt(10.5)
        run.font.color.rgb = RGBColor(15, 23, 42) # Deep navy
        
        # Add bottom border under section heading
        pPr = p._p.get_or_add_pPr()
        pBdr = parse_xml(r'<w:pBdr %s><w:bottom w:val="single" w:sz="6" w:space="1" w:color="3B82F6"/></w:pBdr>' % nsdecls('w'))
        pPr.append(pBdr)

    def add_item_header(left_title, right_sub="", bold_left=True, italic_right=True):
        tbl = doc.add_table(rows=1, cols=2)
        tbl.autofit = False
        tbl.columns[0].width = Inches(5.5)
        tbl.columns[1].width = Inches(2.0)
        
        cell_l = tbl.cell(0, 0)
        cell_r = tbl.cell(0, 1)
        
        pl = cell_l.paragraphs[0]
        pl.paragraph_format.space_before = Pt(2)
        pl.paragraph_format.space_after = Pt(1)
        rl = pl.add_run(left_title)
        rl.bold = bold_left
        rl.font.name = 'Calibri'
        rl.font.size = Pt(9.5)
        rl.font.color.rgb = RGBColor(15, 23, 42)
        
        pr = cell_r.paragraphs[0]
        pr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pr.paragraph_format.space_before = Pt(2)
        pr.paragraph_format.space_after = Pt(1)
        rr = pr.add_run(right_sub)
        rr.italic = italic_right
        rr.font.name = 'Calibri'
        rr.font.size = Pt(9.0)
        rr.font.color.rgb = RGBColor(71, 85, 105)

    def add_bullet(text, bold_prefix="", space_after=1.5):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.left_indent = Inches(0.2)
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.bold = True
            rb.font.name = 'Calibri'
            rb.font.size = Pt(9.2)
            rb.font.color.rgb = RGBColor(30, 41, 59)
        r = p.add_run(text)
        r.font.name = 'Calibri'
        r.font.size = Pt(9.2)
        r.font.color.rgb = RGBColor(51, 65, 85)

    # ------------------ NAME & CONTACT ------------------
    p_name = doc.add_paragraph()
    p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_name.paragraph_format.space_before = Pt(0)
    p_name.paragraph_format.space_after = Pt(1)
    r_name = p_name.add_run("VEDANT DINKAR PATIL")
    r_name.bold = True
    r_name.font.name = 'Calibri'
    r_name.font.size = Pt(16)
    r_name.font.color.rgb = RGBColor(15, 23, 42)

    p_contact = doc.add_paragraph()
    p_contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_contact.paragraph_format.space_before = Pt(0)
    p_contact.paragraph_format.space_after = Pt(4)
    r_cont = p_contact.add_run("Mumbai, India | +91-7972021423 | vedantpatil2405@gmail.com | linkedin.com/in/vedantpatil024 | github.com/vedantpatil24")
    r_cont.font.name = 'Calibri'
    r_cont.font.size = Pt(8.8)
    r_cont.font.color.rgb = RGBColor(71, 85, 105)

    # ------------------ EDUCATION ------------------
    add_sec_heading("Education")
    add_item_header("Sardar Patel Institute of Technology (SPIT), Autonomous - Mumbai", "Expected 2028")
    p_edu = doc.add_paragraph()
    p_edu.paragraph_format.space_before = Pt(0)
    p_edu.paragraph_format.space_after = Pt(3)
    p_edu.paragraph_format.left_indent = Inches(0.0)
    r_deg = p_edu.add_run("B.Tech in Computer Engineering | Minor: Financial & Strategic Management | CGPA: 8.37 / 10.0")
    r_deg.font.name = 'Calibri'
    r_deg.font.size = Pt(9.2)
    r_deg.font.color.rgb = RGBColor(30, 41, 59)

    # ------------------ SKILLS ------------------
    add_sec_heading("Technical & Analytical Skills")
    add_bullet(" Data Analysis, Financial Modeling, Predictive Queueing, Strategic Planning, Cross-functional Leadership", bold_prefix="Core Competencies:")
    add_bullet(" Python (FastAPI, Scikit-Learn, SBERT, Pandas, NumPy), SQL, Google BigQuery, React, PostgreSQL, Git", bold_prefix="Technical Stack:")
    add_bullet(" Looker Studio, Microsoft Excel (Advanced Modeling), Microsoft PowerPoint, Google Sheets", bold_prefix="Business Intelligence:")

    # ------------------ PROJECTS (GrievanceIQ & Market Expansion) ------------------
    add_sec_heading("Technical & Analytical Projects")
    
    # PROJECT 1: GrievanceIQ
    add_item_header("GrievanceIQ: Autonomous Banking Grievance Platform", "Python, FastAPI, React, ML, PostgreSQL")
    add_bullet(" 5-tier autonomous banking grievance intelligence system processing 15,000+ transaction disputes, compressing statutory SLA resolution turnaround time by 85.2% (from 96 hrs down to 14.2 hrs).", bold_prefix="Architecture & Impact: Engineered a")
    add_bullet(" TF-IDF + Multinomial Naive Bayes triage pipeline delivering 83.49% multi-class accuracy across 6 banking categories (F1: 0.835), coupled with SBERT dense embeddings for cosine duplicate detection.", bold_prefix="Machine Learning & NLP: Built an autonomous")
    add_bullet(" 100% case-insensitive DPDP Act 2023 regex sanitization engine masking 16-digit cards, Aadhaar, and PANs; integrated EasyOCR for 4-point receipt dispute cross-validation (< 250ms).", bold_prefix="Compliance & Computer Vision: Deployed a")
    add_bullet(" interactive operational sandbox using Kleinrock M/M/c Erlang-C queue formulation, modeling delay probability C(c, a) and wait times (Wq) to optimize GRO staff allocation.", bold_prefix="Mathematical Queueing Simulation: Formulated an")

    # PROJECT 2: Market Expansion & Profitability Dashboard
    add_item_header("Market Expansion & Profitability Dashboard", "Google BigQuery, SQL, Looker Studio")
    add_bullet(" global retail dataset of 50,000+ transaction records using BigQuery to identify regional supply chain bottlenecks and margin leakage.", bold_prefix="Data Analysis: Queried and analyzed a")
    add_bullet(" interactive financial dashboard in Looker Studio, providing executive leadership real-time visibility into regional profit margins across 4 international markets.", bold_prefix="Dashboard Development: Designed an")
    add_bullet(" 3-year strategic expansion forecast based on historical sales trends, pinpointing a high-margin target market projected to increase gross revenue by 12%.", bold_prefix="Financial Modeling: Modeled a")

    # ------------------ EXPERIENCE ------------------
    add_sec_heading("Professional Experience")
    add_item_header("Tata iQ | Virtual Internship - Data Analytics", "Jul. 2026")
    add_bullet(" market data across 10,000+ client accounts to identify high-risk default customer cohorts, boosting early payment risk detection by 20%.", bold_prefix="Credit Risk Analytics: Evaluated")
    add_bullet(" strategic process for an automated collections system, designing end-to-end data pipelines to eliminate 30 hours of manual operational effort per week.", bold_prefix="Process Automation: Designed a")

    add_item_header("Deloitte | Data Analytics Job Simulation", "2026")
    add_bullet(" practical business intelligence and forensic technology frameworks across 3 independent enterprise case studies, synthesizing executive advisory deliverables.", bold_prefix="Corporate Problem Solving: Applied")

    # ------------------ LEADERSHIP ------------------
    add_sec_heading("Leadership & Operations")
    add_bullet(" 15-member team in conceptualizing and executing campus-wide creative initiatives, driving a 25% increase in student engagement.", bold_prefix="Fine Arts Head (SPIT): Directed a")
    add_bullet(" guest relations and secure physical logistics for major collegiate festival (OCULUS) in March 2026, ensuring seamless safety for 1,000+ attendees.", bold_prefix="Security & Hospitality Head (OCULUS): Managed")

    # ------------------ CERTIFICATIONS ------------------
    add_sec_heading("Certifications & Executive Training")
    add_bullet(" Trained in data cleaning, exploratory SQL, and executive dashboards using BigQuery (Sep 2026).", bold_prefix="Google Data Analytics Professional Certificate (Coursera):")
    add_bullet(" Completed rigorous training in structured business problem-solving, strategic frameworks, and adaptive leadership.", bold_prefix="McKinsey & Company Forward Learner Program:")
    add_bullet(" Designed enterprise-scale multi-agent workflows and cognitive automation frameworks.", bold_prefix="Microsoft Architecting Agentic AI Business Solutions:")

    # Output paths
    DOCX_PATH = "G:/Mini_project/Vedant_Patil_Resume.docx"
    PDF_PATH = "G:/Mini_project/Vedant_Patil_Resume.pdf"
    DL_DOCX = "C:/Users/prajw/Downloads/Vedant_Patil_Resume.docx"
    DL_PDF = "C:/Users/prajw/Downloads/Vedant_Patil_Resume.pdf"

    doc.save(DOCX_PATH)
    shutil.copyfile(DOCX_PATH, DL_DOCX)
    print(f"Saved DOCX: {DOCX_PATH} and {DL_DOCX}")

    # Word COM PDF compilation
    ps_cmd = f"""
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $doc = $word.Documents.Open("{DOCX_PATH}")
    $doc.SaveAs([ref]"{PDF_PATH}", [ref]17)
    $doc.Close()
    $word.Quit()
    """
    try:
        subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=True)
        shutil.copyfile(PDF_PATH, DL_PDF)
        print(f"Saved PDF: {PDF_PATH} and {DL_PDF}")
    except Exception as e:
        print("PDF conversion error:", e)

if __name__ == "__main__":
    create_resume()
