# generate_complete_spit_project_report.py
# Master Assembler for GrievanceIQ SPIT B.Tech Project Report

import os
import sys
import shutil
import subprocess

# Ensure report_builder is importable
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from report_builder.style_utils import COLOR_PRIMARY, COLOR_MUTED
from report_builder.front_matter import build_front_matter
from report_builder.chapter1 import build_chapter1
from report_builder.chapter2 import build_chapter2
from report_builder.chapter3 import build_chapter3
from report_builder.chapter4 import build_chapter4
from report_builder.chapter5 import build_chapter5
from report_builder.chapter6 import build_chapter6
from report_builder.chapter7 import build_chapter7
from report_builder.chapter8 import build_chapter8
from report_builder.chapter9 import build_chapter9
from report_builder.chapter10 import build_chapter10
from report_builder.chapter11 import build_chapter11

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def main():
    print("================================================================================")
    print(">>> ASSEMBLING COMPREHENSIVE SPIT B.TECH PROJECT REPORT FOR GRIEVANCEIQ <<<")
    print("================================================================================")
    
    DOCX_OUT = os.path.join(CURRENT_DIR, "GrievanceIQ_SPIT_Major_Project_Report.docx")
    PDF_OUT = os.path.join(CURRENT_DIR, "GrievanceIQ_SPIT_Major_Project_Report.pdf")
    LOGO_PATH = os.path.join(CURRENT_DIR, "spitlogo.png")
    IMG_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "..", "generated_images"))
    
    ROOT_DOCX = r"G:\Mini_project\GrievanceIQ_SPIT_Project_Report.docx"
    ROOT_PDF = r"G:\Mini_project\GrievanceIQ_SPIT_Project_Report.pdf"
    ARTIFACT_DIR = r"C:\Users\prajw\.gemini\antigravity\brain\901b6db9-9b8b-4eea-ae49-62f53e450277"

    doc = docx.Document()
    
    # ----------------- PAGE SETUP (SPIT GUIDELINES) -----------------
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.25)  # Binding margin
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.27)   # A4
        section.page_height = Inches(11.69)
        
        # Header setup - NO header on first page!
        section.different_first_page_header_footer = True
        first_hdr = section.first_page_header
        first_hdr.is_linked_to_previous = False
        if len(first_hdr.paragraphs) > 0:
            first_hdr.paragraphs[0].text = ""
            
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Dual-Model NLP System for Automated Customer Grievance Triage, Ticketing, and Urgency Routing")
        hrun.font.name = "Times New Roman"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = COLOR_MUTED
        
        # Footer setup with dynamic Page Number
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Page ")
        frun.font.name = "Times New Roman"
        frun.font.size = Pt(9.5)
        frun.font.color.rgb = COLOR_MUTED
        
        fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
        instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
        fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
        fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
        frun._r.append(fldChar1)
        frun._r.append(instrText)
        frun._r.append(fldChar2)
        frun._r.append(fldChar3)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(30, 30, 30)

    print("[1/12] Building Front Matter (Title Page, Certificates, Declaration, Abstract, TOC, Lists)...")
    build_front_matter(doc, LOGO_PATH)

    print("[2/12] Building Chapter 1: Introduction and Problem Definition...")
    build_chapter1(doc)

    print("[3/12] Building Chapter 2: Literature Review and Comparative Analysis...")
    build_chapter2(doc)

    print("[4/12] Building Chapter 3: Software Requirements Specification (SRS)...")
    build_chapter3(doc)

    print("[5/12] Building Chapter 4: System Architecture and Detailed Design...")
    build_chapter4(doc)

    print("[6/12] Building Chapter 5: Algorithm Design and Data Structures...")
    build_chapter5(doc)

    print("[7/12] Building Chapter 6: Subject-Wise Engineering Concepts & APNI Leap...")
    build_chapter6(doc)

    print("[8/12] Building Chapter 7: Implementation and Module-Wise Coding...")
    build_chapter7(doc)

    print("[9/12] Building Chapter 8: Scalability, Performance & Resource Management...")
    build_chapter8(doc)

    print("[10/12] Building Chapter 9: Testing and Validation...")
    build_chapter9(doc)

    print("[11/12] Building Chapter 10: Results, Demonstration and Discussion...")
    build_chapter10(doc, IMG_DIR)

    print("[12/12] Building Chapter 11: Conclusion, Future Scope and IEEE References...")
    build_chapter11(doc)

    print(f"\nSaving Master Word Document to {DOCX_OUT}...")
    doc.save(DOCX_OUT)
    print("DOCX successfully generated.")

    # Copy to project root and downloads
    DOWNLOADS_DIR = r"C:\Users\prajw\Downloads"
    try:
        shutil.copyfile(DOCX_OUT, ROOT_DOCX)
        print(f"Copied DOCX to project root: {ROOT_DOCX}")
        if os.path.exists(DOWNLOADS_DIR):
            shutil.copyfile(DOCX_OUT, os.path.join(DOWNLOADS_DIR, "GrievanceIQ_SPIT_Project_Report.docx"))
            print(f"Copied DOCX to Downloads: {DOWNLOADS_DIR}")
    except Exception as e:
        print(f"Warning copying to root: {e}")

    # Convert to PDF via Word COM
    print(f"\nConverting DOCX to PDF via Microsoft Word COM...")
    ps_cmd = f"""
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $docPath = "{DOCX_OUT}"
    $pdfPath = "{PDF_OUT}"
    $doc = $word.Documents.Open($docPath)
    $wdFormatPDF = 17
    $doc.SaveAs([ref]$pdfPath, [ref]$wdFormatPDF)
    $doc.Close()
    $word.Quit()
    """
    try:
        res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], capture_output=True, text=True, check=True)
        print("PDF successfully generated via Word COM.")
        print(f"Output PDF: {PDF_OUT}")
        
        # Copy to root and artifacts and downloads
        try:
            shutil.copyfile(PDF_OUT, ROOT_PDF)
            print(f"Copied PDF to project root: {ROOT_PDF}")
            if os.path.exists(DOWNLOADS_DIR):
                shutil.copyfile(PDF_OUT, os.path.join(DOWNLOADS_DIR, "GrievanceIQ_SPIT_Project_Report.pdf"))
                print(f"Copied PDF to Downloads: {DOWNLOADS_DIR}")
        except Exception as e:
            print(f"Warning copying PDF to root: {e}")
            
        if os.path.exists(ARTIFACT_DIR):
            art_pdf = os.path.join(ARTIFACT_DIR, "GrievanceIQ_SPIT_Major_Project_Report.pdf")
            art_docx = os.path.join(ARTIFACT_DIR, "GrievanceIQ_SPIT_Major_Project_Report.docx")
            try:
                shutil.copyfile(PDF_OUT, art_pdf)
                shutil.copyfile(DOCX_OUT, art_docx)
                print(f"Copied PDF and DOCX to brain artifacts: {art_pdf}")
            except Exception as e:
                print(f"Warning copying to artifacts: {e}")
                
    except subprocess.CalledProcessError as e:
        print(f"Error converting to PDF: {e.stderr}")

    print("\n>>> ALL DELIVERABLES SUCCESSFULLY PRODUCED! <<<")

if __name__ == "__main__":
    main()
