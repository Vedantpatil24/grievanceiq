import os
import pptx
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor

def create_deck():
    template_path = "C:/Users/prajw/.gemini/antigravity/brain/901b6db9-9b8b-4eea-ae49-62f53e450277/.user_uploaded/media_1794579616414_a68a0e65.pptx"
    prs = pptx.Presentation(template_path)

    # Colors
    DARK_GRAY = RGBColor(34, 34, 34)       # #222222
    BLUE = RGBColor(26, 115, 232)          # Google Blue #1A73E8
    MUTED_GRAY = RGBColor(95, 99, 104)     # #5F6368

    # --- Slide 2: Team Name, Team Size, Problem Statement ---
    slide2 = prs.slides[1]
    for shape in slide2.shapes:
        if shape.has_text_frame and "Team Name:" in shape.text_frame.text:
            tf = shape.text_frame
            tf.clear()
            
            p1 = tf.paragraphs[0]
            r1_lbl = p1.add_run()
            r1_lbl.text = "Team Name: "
            r1_lbl.font.bold = True
            r1_lbl.font.size = Pt(13.5)
            r1_lbl.font.color.rgb = BLUE
            r1_val = p1.add_run()
            r1_val.text = "Godverse\n"
            r1_val.font.bold = False
            r1_val.font.size = Pt(13.5)
            r1_val.font.color.rgb = DARK_GRAY

            p2 = tf.add_paragraph()
            r2_lbl = p2.add_run()
            r2_lbl.text = "Team Size: "
            r2_lbl.font.bold = True
            r2_lbl.font.size = Pt(13.5)
            r2_lbl.font.color.rgb = BLUE
            r2_val = p2.add_run()
            r2_val.text = "5 Members (Vinay - Leader, Vedant Patil, Chittimalli Sravanthi, Biyyala Mouna, Shasanth Vemireddy)\n"
            r2_val.font.bold = False
            r2_val.font.size = Pt(12)
            r2_val.font.color.rgb = DARK_GRAY

            p3 = tf.add_paragraph()
            r3_lbl = p3.add_run()
            r3_lbl.text = "Problem Statement: "
            r3_lbl.font.bold = True
            r3_lbl.font.size = Pt(13.5)
            r3_lbl.font.color.rgb = BLUE
            r3_val = p3.add_run()
            r3_val.text = "Autonomous AI-Driven Grievance Intelligence & Dynamic SLA Triage Platform for Banking Services"
            r3_val.font.bold = False
            r3_val.font.size = Pt(13)
            r3_val.font.color.rgb = DARK_GRAY

            # Adjust width and position so all 5 member names fit cleanly
            shape.width = Emu(8000000)
            shape.height = Emu(1700000)

    # Function to populate content slides (Slides 3-7)
    def populate_slide_content(slide_idx, points):
        slide = prs.slides[slide_idx]
        for shape in slide.shapes:
            if shape.has_text_frame and "Type here" in shape.text_frame.text:
                shape.width = Emu(8300000)
                shape.height = Emu(3200000)
                tf = shape.text_frame
                tf.word_wrap = True
                tf.clear()
                
                for i, (title, desc) in enumerate(points):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.space_after = Pt(8)
                    p.level = 0
                    
                    r_bullet = p.add_run()
                    r_bullet.text = "• "
                    r_bullet.font.bold = True
                    r_bullet.font.size = Pt(12)
                    r_bullet.font.color.rgb = BLUE
                    
                    r_title = p.add_run()
                    r_title.text = f"{title}: "
                    r_title.font.bold = True
                    r_title.font.size = Pt(12)
                    r_title.font.color.rgb = DARK_GRAY
                    
                    r_desc = p.add_run()
                    r_desc.text = desc
                    r_desc.font.bold = False
                    r_desc.font.size = Pt(11.5)
                    r_desc.font.color.rgb = DARK_GRAY

    # --- Slide 3: Problem Statement ---
    slide3_points = [
        ("Surging Grievance Volumes & Escalating Backlogs",
         "Indian scheduled commercial banks handle millions of digital payment disputes annually (UPI, IMPS, Cards, Netbanking). Manual ticket logging and triage create average resolution delays of 15 to 30 days, overwhelming customer grievance cells."),
        ("Heavy Regulatory Penalties Under RBI Mandates",
         "The Reserve Bank of India’s Integrated Ombudsman Scheme mandates strict Turnaround Time (TAT) and statutory SLAs. Failure to resolve grievances within stipulated timelines invites direct regulatory fines, audits, and systemic reputational damage."),
        ("Proof Verification & Fraud Assessment Bottleneck",
         "Grievance redressal officers spend over 40% of their operational hours manually inspecting receipts, closure statements, and FIRs, struggling to filter fraudulent, incomplete, or irrelevant non-banking documents."),
        ("Lack of Predictive Outage Intelligence",
         "Current banking CRMs are purely reactive; they lack real-time early warning capabilities to detect systemic transaction switch outages, payment gateway anomalies, or impending SLA breach cascades before they escalate.")
    ]
    populate_slide_content(2, slide3_points)

    # --- Slide 4: Proposed Solution ---
    slide4_points = [
        ("Autonomous AI Grievance Intelligence & Orchestration",
         "An enterprise-grade AI system designed for banking institutions to automate the entire grievance lifecycle—from pre-intake proof verification to intelligent triage, dynamic routing, and autonomous resolution."),
        ("Multimodal Financial Document Verifier",
         "Leverages multimodal computer vision and NLP to inspect uploaded proofs (NOCs, police FIRs, transaction receipts), semantically verifying banking relevance and screening out fraudulent or non-financial uploads."),
        ("Dual-Model Intent & Urgency Triage Engine",
         "Combines zero-shot banking category classification with an algorithmic Composite Urgency Scorer evaluating customer sentiment, monetary loss magnitude, and RBI statutory urgency."),
        ("Skill- & Workload-Balanced Dispatch + Autonomous Sentinel",
         "Routes routine, low-risk inquiries to an autonomous AI agent for sub-30-second verified closure, while dispatching high-risk disputes to the most qualified human grievance officer based on specialization and live load."),
        ("Predictive Early Warning Radar & Bank Health Index",
         "Continuously tracks real-time grievance distribution to alert switch operations of technical anomalies and computes a 100-point composite Bank Health Index across 5 operational pillars.")
    ]
    populate_slide_content(3, slide4_points)

    # --- Slide 5: Solution Architecture ---
    slide5_points = [
        ("Layer 1: Multimodal Intake & Semantic Document Gatekeeper",
         "Unified omni-channel customer intake portal. Attached evidence files (PDFs, images) pass through semantic verification guards to validate transaction relevance, detect tampering, and extract OCR metadata."),
        ("Layer 2: AI Triage, Classification & Composite Urgency Engine",
         "Core intelligence layer powered by Google Gemini: performs zero-shot banking categorization (Cards, UPI, Loans, Accounts) and computes a normalized Composite Urgency Score (U ∈ [0, 1]) combining sentiment, financial exposure, and regulatory sensitivity."),
        ("Layer 3: Autonomous Orchestration & Intelligent Dispatch Solver",
         "Intelligent routing solver: standard verifiable requests are autonomously resolved by the AI Sentinel agent via simulated ledger APIs; complex disputes are mapped to specialized officers via a min-cost workload algorithm."),
        ("Layer 4: Executive Intelligence, Predictive Radar & Regulatory Cockpit",
         "Computes a real-time 100-point Bank Health Score (Resolution Ratio, SLA Compliance, TAT, Reopen Rate, Trust) alongside an Early Warning Spike Detector that flags switch/gateway failures before widespread escalation.")
    ]
    populate_slide_content(4, slide5_points)

    # --- Slide 6: Google AI Tools ---
    slide6_points = [
        ("Google AI Studio (Prototyping, Prompt Engineering & Benchmarking)",
         "Utilized for rapid experimentation, few-shot prompt tuning, and system instructions for banking classification, regulatory compliance checking, and structured financial extraction schemas across varied Indian banking dispute scenarios."),
        ("Google Antigravity & Agent Skills (Autonomous Redressal Framework)",
         "Powers the autonomous agent architecture (Nova-AI Sentinel): utilizes Antigravity multi-agent orchestration and specialized Agent Skills to execute verifiable resolution workflows (automated ledger checks, policy rule validation, and audit trail logging)."),
        ("Google Cloud Vertex AI & Model Monitoring (Planned Enterprise Pipeline)",
         "Orchestrates enterprise model deployment, automated prompt evaluation, model drift detection, and continuous fine-tuning on domain-specific financial grievance taxonomies with zero data leakage guarantees."),
        ("Google Agent Sandbox & Policy Enforcement",
         "Ensures safe tool execution with built-in financial guardrails, automated human escalation triggers for high-risk fraud cases, and strict RBI cybersecurity compliance.")
    ]
    populate_slide_content(5, slide6_points)

    # --- Slide 7: Google AI Models ---
    slide7_points = [
        ("Google Gemini API (Gemini 1.5 Pro & Gemini 1.5 Flash)",
         "Primary reasoning engine: Gemini 1.5 Flash handles ultra-low latency categorization and sentiment triage (<500ms); Gemini 1.5 Pro handles deep contextual reasoning, complex dispute synthesis, regulatory letter drafting, and multilingual translation across Indian languages."),
        ("Google Gemini Omni (Native Multimodal Evidence Comprehension)",
         "Processes diverse user-uploaded proof formats—scanned NOC certificates, mobile banking transaction screenshots, ATM dispute slips, and police FIRs—correlating visual document cues with complaint narratives in a single unified inference call."),
        ("Google Gemma (Open Weight Models for Edge & Privacy Guardrails)",
         "Planned lightweight deployment within bank VPC / on-premises perimeter for initial local PII masking (redacting Aadhaar, PAN, Card CVVs) and edge classification before external cloud calls, ensuring 100% banking data sovereignty.")
    ]
    populate_slide_content(6, slide7_points)

    output_pptx = "GrievanceIQ_Startup_Buildathon_PitchDeck.pptx"
    prs.save(output_pptx)
    print(f"Saved populated presentation to {output_pptx}")

if __name__ == "__main__":
    create_deck()
