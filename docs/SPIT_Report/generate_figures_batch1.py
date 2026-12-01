"""
Batch 1: Figures 1 to 14 for GrievanceIQ Project Report
Generates publication-quality architectural diagrams, DFDs, ERD, and Normalization Graphs.
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = "G:/Mini_project/docs/SPIT_Report/figures"
os.makedirs(OUT_DIR, exist_ok=True)

CANONICAL_SUBTITLE = "Dual-Model NLP System for Automated Customer Grievance Triage, Ticketing, and Urgency Routing"

def draw_header(ax, title, subtitle=None):
    draw_footer(ax, title, subtitle)

def draw_footer(ax, title, subtitle=None):
    """Draws figure title and canonical project name ONLY at the bottom of the diagram."""
    ylim = ax.get_ylim()
    xlim = ax.get_xlim()
    ax.set_ylim(-0.85, max(ylim[1] - 0.4, 9.2))
    w = xlim[1] - xlim[0]
    mid_x = (xlim[0] + xlim[1]) / 2.0
    banner = patches.Rectangle((xlim[0], -0.85), w, 0.75, fc="#0F172A", ec="none", zorder=100)
    ax.add_patch(banner)
    ax.text(mid_x, -0.40, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color="#FFFFFF", zorder=101)
    sub = subtitle if subtitle and "System" in subtitle else CANONICAL_SUBTITLE
    ax.text(mid_x, -0.65, sub, ha="center", va="center", fontsize=8.0, color="#94A3B8", zorder=101)

def draw_box(ax, x, y, w, h, title, lines=[], fc="#EFF6FF", ec="#3B82F6", title_color="#1E293B", body_color="#334155", title_size=10, body_size=8, radius=0.2):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={radius}", fc=fc, ec=ec, lw=1.5)
    ax.add_patch(box)
    if lines:
        ax.text(x + w/2, y + h - 0.28, title, ha="center", va="top", fontsize=title_size, fontweight="bold", color=title_color)
        line_spacing = (h - 0.5) / (len(lines) + 0.5)
        for i, line in enumerate(lines):
            ax.text(x + w/2, y + h - 0.55 - i * line_spacing, line, ha="center", va="center", fontsize=body_size, color=body_color)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=title_size, fontweight="bold", color=title_color)

def draw_cylinder(ax, x, y, w, h, title, sub="", fc="#FEF3C7", ec="#D97706"):
    # Data store cylinder representation
    box = patches.Rectangle((x, y + 0.15), w, h - 0.3, fc=fc, ec=ec, lw=1.5)
    ax.add_patch(box)
    top_el = patches.Ellipse((x + w/2, y + h - 0.15), w, 0.3, fc=fc, ec=ec, lw=1.5)
    bot_el = patches.Ellipse((x + w/2, y + 0.15), w, 0.3, fc=fc, ec=ec, lw=1.5)
    ax.add_patch(bot_el)
    ax.add_patch(top_el)
    ax.text(x + w/2, y + h/2 + 0.05, title, ha="center", va="center", fontsize=9, fontweight="bold", color="#92400E")
    if sub:
        ax.text(x + w/2, y + h/2 - 0.22, sub, ha="center", va="center", fontsize=7.5, color="#B45309")

def draw_arrow(ax, x1, y1, x2, y2, label="", color="#475569", lw=1.5, rad=0.0):
    style = f"Simple,tail_width=0.5,head_width=4,head_length=6"
    arrow = patches.FancyArrowPatch((x1, y1), (x2, y2),
                                    connectionstyle=f"arc3,rad={rad}",
                                    color=color, lw=lw,
                                    arrowstyle="-|>", mutation_scale=12)
    ax.add_patch(arrow)
    if label:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2 + 0.15
        ax.text(mid_x, mid_y, label, ha="center", va="center", fontsize=7.5,
                color="#0F172A", bbox=dict(boxstyle="square,pad=0.15", fc="#FFFFFF", ec="none", alpha=0.85))

# -------------------------------------------------------------
# Figure 1: 5-Tier System Architecture
# -------------------------------------------------------------
def gen_fig01():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=220)
    ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    tiers = [
        ("Tier 1: Client & Presentation Tier (React 18 & Web Speech)", 7.4, 1.4, "#F8FAFC", "#64748B", [
            ("Citizen Portal (Web & PWA)", 0.6, 7.6, 2.4, 1.0, "#EFF6FF", "#3B82F6", ["React 18 & Vite Bundler", "Lucide Icons & Tailwind CSS"]),
            ("Vernacular Voice Ingestion", 3.4, 7.6, 2.5, 1.0, "#EFF6FF", "#3B82F6", ["W3C Web Speech API", "Dual-State Buffer (EN/HI/MR)"]),
            ("Officer & Admin Dashboard", 6.3, 7.6, 2.5, 1.0, "#F3E8FF", "#8B5CF6", ["GRO Workspace & Priority Triage", "Interactive Metric Visuals"]),
            ("Operational Intelligence Radar", 9.2, 7.6, 2.3, 1.0, "#ECFDF5", "#10B981", ["Branch Health Scorecard", "Erlang-C Staffing Sandbox"])
        ]),
        ("Tier 2: API Gateway, Security & DPDP Compliance", 5.7, 1.3, "#F8FAFC", "#64748B", [
            ("Nginx Reverse Proxy & SSL", 0.6, 5.9, 2.4, 0.9, "#F1F5F9", "#475569", ["TLS 1.3 Termination", "Rate Limiting (Token Bucket)"]),
            ("JWT Auth & RBAC Guard", 3.4, 5.9, 2.5, 0.9, "#FEF2F2", "#EF4444", ["Role-Based Access Control", "Complainant / GRO / Auditor"]),
            ("DPDP Act 2023 PII Sanitizer", 6.3, 5.9, 2.5, 0.9, "#FEF3C7", "#D97706", ["Case-Insensitive Regex Engine", "Card / Aadhaar / PAN Masking"]),
            ("FastAPI REST API Gateway", 9.2, 5.9, 2.3, 0.9, "#EFF6FF", "#3B82F6", ["Versioned Microservices", "Starlette Async ASGI Core"])
        ]),
        ("Tier 3: Core NLP Triage & Redressal Services", 3.8, 1.5, "#F8FAFC", "#64748B", [
            ("ML Classification Core", 0.6, 4.0, 2.4, 1.1, "#EFF6FF", "#3B82F6", ["TF-IDF (10K N-Grams)", "Multinomial Naive Bayes", "89.2% Top-2 Acc (<30ms)"]),
            ("Statutory PDF & Dynamic QR", 3.4, 4.0, 2.5, 1.1, "#F3E8FF", "#8B5CF6", ["ReportLab Platypus Engine", "ISO/IEC 18004 2D Barcode", "Live Mobile Status Tracker"]),
            ("Evidence OCR Engine", 6.3, 4.0, 2.5, 1.1, "#FEF3C7", "#D97706", ["EasyOCR Text Recognition", "4-Point Receipt Cross-Match", "< 250ms Processing Latency"]),
            ("Autonomous Adjudication Bot", 9.2, 4.0, 2.3, 1.1, "#ECFDF5", "#10B981", ["Rule-Engine Settlement", "Statutory SLA Timers", "Instant Reversal Advice"])
        ]),
        ("Tier 4: Predictive Queueing & Capacity Engine", 2.1, 1.3, "#F8FAFC", "#64748B", [
            ("Kleinrock M/M/c Erlang-C Solver", 0.6, 2.3, 3.5, 0.9, "#ECFDF5", "#10B981", ["Queue Dwell Time Formulation Wq", "Interactive What-If Staffing Modeler"]),
            ("Explainable Decision Copilot", 4.5, 2.3, 3.5, 0.9, "#F3E8FF", "#8B5CF6", ["Grievance Summarization & XAI", "Statutory Memo Generation", "GRO Human-in-the-Loop Loop"]),
            ("Dynamic SLA Dispatcher", 8.4, 2.3, 3.1, 0.9, "#EFF6FF", "#3B82F6", ["Workload-Balanced Routing", "Multi-Tier SLA Escalation"])
        ]),
        ("Tier 5: Data Persistence & Tamper-Evident Storage", 0.4, 1.3, "#F8FAFC", "#64748B", [
            ("SQLite Relational Database (WAL Mode)", 0.6, 0.6, 3.5, 0.9, "#FEF3C7", "#D97706", ["Normalized 3NF/BCNF Schema", "High-Concurrency WAL Journaling"]),
            ("In-Memory TTL Cache & ThreadPool", 4.5, 0.6, 3.5, 0.9, "#FEF2F2", "#EF4444", ["5s Aggregation Cache (28.4ms)", "Async Worker Thread Pools"]),
            ("Forensic Audit Vault", 8.4, 0.6, 3.1, 0.9, "#ECFDF5", "#10B981", ["SHA-256 Tamper-Evident Hash Chain", "Immutable Statutory Audit Log"])
        ])
    ]

    for title, y, h, bg, border, boxes in tiers:
        tier_box = patches.FancyBboxPatch((0.4, y), 11.2, h, boxstyle="round,pad=0.15", fc=bg, ec=border, lw=1.0, ls="--")
        ax.add_patch(tier_box)
        ax.text(0.55, y + h - 0.2, title, fontsize=8.5, fontweight="bold", color="#475569")
        for b_title, bx, by, bw, bh, bfc, bec, blines in boxes:
            draw_box(ax, bx, by, bw, bh, b_title, blines, fc=bfc, ec=bec, title_size=8.5, body_size=7)

    draw_footer(ax, "Figure 1: Overall System Architecture of GrievanceIQ")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig01_system_architecture.png", bbox_inches="tight")
    plt.close()
    plt.close()

# -------------------------------------------------------------
# Figure 2: Level 0 DFD: Context Diagram
# -------------------------------------------------------------
def gen_fig02():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 2: Level 0 Data Flow Diagram (Context-Level DFD)", "Centralized System Boundary and External Stakeholder Interactions")

    # Central Process
    circ = patches.Circle((5.5, 5.0), 1.5, fc="#EFF6FF", ec="#1D4ED8", lw=2.5)
    ax.add_patch(circ)
    ax.text(5.5, 5.4, "0.0", ha="center", va="center", fontsize=14, fontweight="bold", color="#1D4ED8")
    ax.text(5.5, 4.9, "GrievanceIQ System", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E293B")
    ax.text(5.5, 4.4, "Autonomous Redressal &\nOperational Intelligence", ha="center", va="center", fontsize=8, color="#475569")

    # Entities
    entities = [
        ("Aggrieved Complainant\n(Citizen)", 0.6, 7.0, 2.5, 1.2, "#F3E8FF", "#8B5CF6"),
        ("Grievance Redressal\nOfficer (GRO)", 7.9, 7.0, 2.5, 1.2, "#F3E8FF", "#8B5CF6"),
        ("Branch Operations\nManager", 0.6, 1.8, 2.5, 1.2, "#ECFDF5", "#10B981"),
        ("Core Banking System\n(CBS / Payment Gateway)", 7.9, 1.8, 2.5, 1.2, "#FEF3C7", "#D97706"),
        ("Regulatory Auditor\n(RBI Ombudsman)", 4.25, 0.4, 2.5, 1.0, "#FEF2F2", "#EF4444")
    ]
    for title, x, y, w, h, fc, ec in entities:
        box = patches.Rectangle((x, y), w, h, fc=fc, ec=ec, lw=2.0)
        ax.add_patch(box)
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=9, fontweight="bold", color="#1E293B")

    # Arrows Complainant <-> GrievanceIQ
    draw_arrow(ax, 3.1, 7.4, 4.4, 6.0, "1: File Complaint (Voice/Text/Receipt)", rad=-0.1)
    draw_arrow(ax, 4.2, 5.5, 3.1, 6.8, "2: Statutory PDF Receipt & Token", rad=-0.1)

    # Arrows GRO <-> GrievanceIQ
    draw_arrow(ax, 6.6, 6.0, 7.9, 7.4, "3: Prioritized Cases & AI Copilot Memos", rad=-0.1)
    draw_arrow(ax, 7.9, 6.8, 6.8, 5.5, "4: Adjudication Decision & Remarks", rad=-0.1)

    # Arrows Branch Ops Manager <-> GrievanceIQ
    draw_arrow(ax, 3.1, 2.5, 4.3, 4.2, "5: What-If Erlang-C Parameters", rad=0.1)
    draw_arrow(ax, 4.1, 4.7, 3.1, 3.1, "6: Health Radar & Staffing Curves", rad=0.1)

    # Arrows CBS <-> GrievanceIQ
    draw_arrow(ax, 7.9, 2.5, 6.7, 4.2, "7: Core Transaction Validation Logs", rad=-0.1)
    draw_arrow(ax, 6.9, 4.7, 7.9, 3.1, "8: Dispute Inquiries & Chargebacks", rad=-0.1)

    # Arrows Auditor <-> GrievanceIQ
    draw_arrow(ax, 5.5, 4.0, 5.5, 1.4, "9: Tamper-Evident SHA-256 Audit Trail & SLA Compliance Export")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig02_level0_dfd.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 3: Level 1 DFD: Diagram 1A Intake, PII Redaction & NLP Triage
# -------------------------------------------------------------
def gen_fig03():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 3: Level 1 DFD, Diagram 1A: Intake, PII Redaction & NLP Triage", "Decomposition of Processes 1.0, 2.0, and 3.0")

    # Entity
    draw_box(ax, 0.5, 4.5, 2.0, 1.4, "Aggrieved\nComplainant", fc="#F3E8FF", ec="#8B5CF6", title_size=9.5)

    # Processes
    draw_box(ax, 3.2, 6.5, 2.6, 1.5, "1.0 Voice/Text Intake", ["Web Speech Streaming", "Trilingual Capture (EN/HI/MR)"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 6.8, 6.5, 2.6, 1.5, "2.0 DPDP Act Redactor", ["Card (16d), Aadhaar (12d)", "PAN Regex Sanitizer"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 6.8, 3.2, 2.6, 1.5, "3.0 Autonomous ML Triage", ["TF-IDF + MNB (83.49% Acc)", "SBERT Subcategory Mapping"], fc="#EFF6FF", ec="#3B82F6")

    # Data Stores
    draw_cylinder(ax, 3.2, 3.2, 2.6, 1.2, "D1: Grievance Master", "Grievances, Categories")
    draw_cylinder(ax, 6.8, 0.6, 2.6, 1.2, "D2: Redacted PII Store", "Audit Logs, Hashes")

    # Arrows
    draw_arrow(ax, 2.5, 5.5, 3.2, 7.0, "Raw Complaint / Voice Stream")
    draw_arrow(ax, 5.8, 7.2, 6.8, 7.2, "Transcribed Complaint")
    draw_arrow(ax, 8.1, 6.5, 8.1, 4.7, "Sanitized Text & PII Flags")
    draw_arrow(ax, 6.8, 3.8, 5.8, 3.8, "Assigned Category, Priority & SLA")
    draw_arrow(ax, 8.1, 3.2, 8.1, 1.8, "PII Masking Audit Entry")
    draw_arrow(ax, 4.5, 6.5, 4.5, 4.4, "New Record (Status: Pending)")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig03_level1_dfd_1a.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 4: Level 1 DFD: Diagram 1B Evidence OCR & Bot Resolution
# -------------------------------------------------------------
def gen_fig04():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 4: Level 1 DFD, Diagram 1B: Evidence OCR & Bot Resolution", "Decomposition of Processes 4.0, 4.5, and 5.0")

    draw_box(ax, 0.5, 6.2, 2.0, 1.3, "Complainant /\nEvidence Source", fc="#F3E8FF", ec="#8B5CF6", title_size=9)
    draw_box(ax, 3.2, 6.2, 2.6, 1.5, "4.0 OCR Evidence Extractor", ["EasyOCR / PyTesseract", "Otsu Binarization & Filter"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 6.8, 6.2, 2.6, 1.5, "4.5 4-Point Entity Matcher", ["Amount, Ref No, Date, Entity", "Cross-Match against Claim"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 6.8, 2.5, 2.6, 1.5, "5.0 Tier-1 Bot Adjudication", ["Deterministic Rule Engine", "Immediate Settlement Advice"], fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 3.2, 2.5, 2.6, 1.2, "D3: Document Vault", "Receipts, OCR Text")
    draw_cylinder(ax, 6.8, 0.3, 2.6, 1.1, "D4: Settlement Logs", "Chargebacks, Auto-Resolutions")
    draw_box(ax, 0.5, 2.5, 2.0, 1.3, "CBS Switch /\nPayment Gateway", fc="#FEF3C7", ec="#D97706", title_size=9)

    draw_arrow(ax, 2.5, 6.9, 3.2, 6.9, "Uploaded Receipt/Screenshot")
    draw_arrow(ax, 4.5, 6.2, 4.5, 3.7, "Parsed Bounding Boxes & Text")
    draw_arrow(ax, 5.8, 6.9, 6.8, 6.9, "Extracted Metadata (Amount, Ref)")
    draw_arrow(ax, 8.1, 6.2, 8.1, 4.0, "Verification Result (Score: 1.0)")
    draw_arrow(ax, 6.8, 3.2, 2.5, 3.2, "CBS Transaction Verify Request")
    draw_arrow(ax, 2.5, 2.8, 6.8, 2.8, "CBS Confirmation Response")
    draw_arrow(ax, 8.1, 2.5, 8.1, 1.4, "Resolution Memo & Settlement")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig04_level1_dfd_1b.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 5: Level 1 DFD: Diagram 1C Officer Assignment & SLA Monitoring
# -------------------------------------------------------------
def gen_fig05():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 5: Level 1 DFD, Diagram 1C: Officer Assignment & SLA Monitoring", "Decomposition of Processes 6.0 and 7.0")

    draw_cylinder(ax, 0.5, 5.5, 2.4, 1.3, "D1: Grievance Master", "Unassigned Complaints")
    draw_box(ax, 3.6, 5.5, 2.8, 1.6, "6.0 Smart Assignment Engine", ["Officer Skill Matching", "Workload Balancing (Li)"], fc="#EFF6FF", ec="#3B82F6")
    draw_cylinder(ax, 7.3, 5.5, 2.6, 1.3, "D5: Officer Roster", "Capacities, Specialties")

    draw_box(ax, 3.6, 1.8, 2.8, 1.6, "7.0 Active SLA Dispatcher", ["Countdown Clock & Thresholds", "Auto-Escalation (L1->L2->L3)"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 7.3, 1.8, 2.6, 1.4, "Grievance Redressal\nOfficer (GRO)", fc="#F3E8FF", ec="#8B5CF6", title_size=9.5)
    draw_cylinder(ax, 0.5, 1.8, 2.4, 1.3, "D6: Escalation Log", "Breach Warnings, Tiers")

    draw_arrow(ax, 2.9, 6.2, 3.6, 6.2, "Pending Grievance")
    draw_arrow(ax, 7.3, 6.2, 6.4, 6.2, "Officer Availability & Capacity")
    draw_arrow(ax, 5.0, 5.5, 5.0, 3.4, "Assigned Case ID & Officer ID")
    draw_arrow(ax, 6.4, 2.5, 7.3, 2.5, "Push to Officer Workspace Queue")
    draw_arrow(ax, 3.6, 2.5, 2.9, 2.5, "SLA Breach Event (T > 24h)")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig05_level1_dfd_1c.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 6: Level 1 DFD: Diagram 1D Predictive Queueing, Audit & Receipt
# -------------------------------------------------------------
def gen_fig06():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 6: Level 1 DFD, Diagram 1D: Predictive Queueing, Audit & Receipt", "Decomposition of Processes 8.0, 9.0, and 10.0")

    draw_box(ax, 0.6, 6.0, 2.8, 1.5, "8.0 Erlang-C Simulator", ["Kleinrock M/M/c Formulation", "Wait Time Wq & Staffing Sandbox"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 4.2, 6.0, 2.8, 1.5, "9.0 Statutory PDF Receipt", ["ReportLab Platypus Engine", "Dynamic ISO/IEC 18004 QR"], fc="#EFF6FF", ec="#3B82F6")
    draw_box(ax, 7.8, 6.0, 2.6, 1.5, "10.0 Forensic Audit Vault", ["SHA-256 Tamper-Evident Chain", "Append-Only Immutability"], fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 0.6, 2.0, 2.8, 1.3, "D7: Queue Telemetry", "Arrivals, Service Rates")
    draw_box(ax, 4.2, 2.0, 2.8, 1.3, "Aggrieved Complainant\n(Public Download)", fc="#F3E8FF", ec="#8B5CF6")
    draw_cylinder(ax, 7.8, 2.0, 2.6, 1.3, "D8: Audit Ledger", "Signed Merkle/Hash Logs")

    draw_arrow(ax, 2.0, 3.3, 2.0, 6.0, "Aggregated Workload Rates (lambda, mu)")
    draw_arrow(ax, 5.6, 6.0, 5.6, 3.3, "Generated PDF Receipt + Tracking URL")
    draw_arrow(ax, 9.1, 6.0, 9.1, 3.3, "Cryptographic Block Write")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig06_level1_dfd_1d.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 7: Level 2 DFD Process 1.0 Intake & DPDP Sanitization
# -------------------------------------------------------------
def gen_fig07():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 7: Level 2 DFD: Process 1.0, Intake and DPDP PII Sanitization", "Fine-Grained Pipeline for Vernacular Streaming and Regex Token Redaction")

    steps = [
        ("1.1 Audio Ingestion", 0.5, 6.0, 2.0, 1.2, ["W3C Web Speech", "Dual-State Buffer"]),
        ("1.2 Text Normalizer", 2.9, 6.0, 2.0, 1.2, ["Unicode NFKC", "Lowercasing & Trim"]),
        ("1.3 Card Redactor", 5.3, 6.0, 2.0, 1.2, ["16-Digit Regex", "Luhn Check Mask"]),
        ("1.4 Aadhaar Masker", 7.7, 6.0, 2.0, 1.2, ["12-Digit Regex", "Verhoeff Mask"]),
        ("1.5 PAN Sanitizer", 7.7, 2.5, 2.0, 1.2, ["10-Char Regex", "[A-Z]{5}[0-9]{4}[A-Z]"]),
        ("1.6 Hash Fingerprint", 5.3, 2.5, 2.0, 1.2, ["SHA-256 Digest", "HMAC Key Salt"])
    ]
    for title, x, y, w, h, lines in steps:
        draw_box(ax, x, y, w, h, title, lines, fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 1.5, 2.5, 2.6, 1.2, "D2: Redacted PII Store", "Audit Logs, Encrypted PII")

    draw_arrow(ax, 2.5, 6.6, 2.9, 6.6)
    draw_arrow(ax, 4.9, 6.6, 5.3, 6.6)
    draw_arrow(ax, 7.3, 6.6, 7.7, 6.6)
    draw_arrow(ax, 8.7, 6.0, 8.7, 3.7)
    draw_arrow(ax, 7.7, 3.1, 7.3, 3.1)
    draw_arrow(ax, 5.3, 3.1, 4.1, 3.1, "Commit Sanitized Hash")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig07_level2_dfd_p1.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 8: Level 2 DFD Process 2.0 OCR Extraction & 4-Point Match
# -------------------------------------------------------------
def gen_fig08():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 8: Level 2 DFD: Process 2.0, OCR Extraction & 4-Point Entity Cross-Match", "Evidence Ingestion, Otsu Thresholding, and Deterministic Dispute Verification")

    steps = [
        ("2.1 Image Upload", 0.5, 5.5, 2.1, 1.3, ["JPEG/PNG/PDF", "MIME Validation"]),
        ("2.2 Preprocessing", 3.0, 5.5, 2.1, 1.3, ["Otsu Thresholding", "Grayscale & Deskew"]),
        ("2.3 Text Extraction", 5.5, 5.5, 2.1, 1.3, ["EasyOCR PyTorch", "Bounding Boxes"]),
        ("2.4 Entity Regex", 8.0, 5.5, 2.1, 1.3, ["Amount, Txn Date", "Reference Number"]),
        ("2.5 4-Point Matcher", 8.0, 1.8, 2.1, 1.3, ["Score: 0.0 - 1.0", "Discrepancy Check"]),
        ("2.6 Flag Dispute", 5.5, 1.8, 2.1, 1.3, ["Dispute Verified", "or Mismatch Flag"])
    ]
    for title, x, y, w, h, lines in steps:
        draw_box(ax, x, y, w, h, title, lines, fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 1.5, 1.8, 2.6, 1.2, "D3: Evidence Vault", "Receipt Image + JSON Metadata")

    draw_arrow(ax, 2.6, 6.1, 3.0, 6.1)
    draw_arrow(ax, 5.1, 6.1, 5.5, 6.1)
    draw_arrow(ax, 7.6, 6.1, 8.0, 6.1)
    draw_arrow(ax, 9.0, 5.5, 9.0, 3.1)
    draw_arrow(ax, 8.0, 2.4, 7.6, 2.4)
    draw_arrow(ax, 5.5, 2.4, 4.1, 2.4, "Store Verified Evidence")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig08_level2_dfd_p2.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 9: Level 2 DFD Process 3.0 TF-IDF & SBERT Classification
# -------------------------------------------------------------
def gen_fig09():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 9: Level 2 DFD: Process 3.0, TF-IDF and SBERT Classification Engine", "Multi-Stage NLP Triage Pipeline Combining Statistical and Dense Embeddings")

    steps = [
        ("3.1 Preprocessed Text", 0.5, 5.5, 2.1, 1.3, ["Tokenization", "Stopword Removal"]),
        ("3.2 TF-IDF Vectorizer", 3.0, 5.5, 2.1, 1.3, ["10,000 N-Grams", "Sparse Projection"]),
        ("3.3 MNB Classifier", 5.5, 5.5, 2.1, 1.3, ["Posterior Probabilities", "83.49% Multi-Class Acc"]),
        ("3.4 SBERT Embeddings", 8.0, 5.5, 2.1, 1.3, ["all-MiniLM-L6-v2", "384-Dim Vector"]),
        ("3.5 Cosine Similarity", 8.0, 1.8, 2.1, 1.3, ["Subcategory Mapping", "Duplicate Match"]),
        ("3.6 Priority & SLA", 5.5, 1.8, 2.1, 1.3, ["Critical/High/Med/Low", "Dynamic SLA Hours"])
    ]
    for title, x, y, w, h, lines in steps:
        draw_box(ax, x, y, w, h, title, lines, fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 1.5, 1.8, 2.6, 1.2, "D1: Grievance Master", "Assigned Classification")

    draw_arrow(ax, 2.6, 6.1, 3.0, 6.1)
    draw_arrow(ax, 5.1, 6.1, 5.5, 6.1)
    draw_arrow(ax, 7.6, 6.1, 8.0, 6.1)
    draw_arrow(ax, 9.0, 5.5, 9.0, 3.1)
    draw_arrow(ax, 8.0, 2.4, 7.6, 2.4)
    draw_arrow(ax, 5.5, 2.4, 4.1, 2.4, "Update Triage Metadata")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig09_level2_dfd_p3.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 10: Level 2 DFD Process 4.0 Kleinrock M/M/c Queueing Simulator
# -------------------------------------------------------------
def gen_fig10():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 10: Level 2 DFD: Process 4.0, Kleinrock M/M/c Predictive Queue Simulator", "Mathematical Queueing Formulation and Interactive Staffing Modeler")

    steps = [
        ("4.1 Influx Aggregator", 0.5, 5.5, 2.1, 1.3, ["Arrival Rate lambda", "Service Rate mu"]),
        ("4.2 Offered Load Calc", 3.0, 5.5, 2.1, 1.3, ["Traffic Intensity a", "a = lambda / mu"]),
        ("4.3 Erlang-C Formula", 5.5, 5.5, 2.1, 1.3, ["Prob of Delay C(c, a)", "Summation Series"]),
        ("4.4 Wait Time Engine", 8.0, 5.5, 2.1, 1.3, ["Wq = C(c,a)/(c*mu - lambda)", "Queue Length Lq"]),
        ("4.5 What-If Staffing", 8.0, 1.8, 2.1, 1.3, ["Slider c (1 to 20)", "SLA Compliance Prob"]),
        ("4.6 Radar Output", 5.5, 1.8, 2.1, 1.3, ["Branch Risk Rating", "Bottleneck Alert"])
    ]
    for title, x, y, w, h, lines in steps:
        draw_box(ax, x, y, w, h, title, lines, fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 1.5, 1.8, 2.6, 1.2, "D7: Queue Telemetry", "Simulation Snapshots")

    draw_arrow(ax, 2.6, 6.1, 3.0, 6.1)
    draw_arrow(ax, 5.1, 6.1, 5.5, 6.1)
    draw_arrow(ax, 7.6, 6.1, 8.0, 6.1)
    draw_arrow(ax, 9.0, 5.5, 9.0, 3.1)
    draw_arrow(ax, 8.0, 2.4, 7.6, 2.4)
    draw_arrow(ax, 5.5, 2.4, 4.1, 2.4, "Persist Simulation")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig10_level2_dfd_p4.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 11: Level 2 DFD Process 5.0 Officer Adjudication & Resolution Memo
# -------------------------------------------------------------
def gen_fig11():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 11: Level 2 DFD: Process 5.0, Officer Adjudication & Resolution Memo", "Human-in-the-Loop Decision Console with AI Copilot Assistance")

    steps = [
        ("5.1 Case Retrieval", 0.5, 5.5, 2.1, 1.3, ["Priority Worklist", "SLA Countdown Sort"]),
        ("5.2 Evidence Review", 3.0, 5.5, 2.1, 1.3, ["OCR 4-Point Match", "Dispute Verification"]),
        ("5.3 LLM Copilot Prompt", 5.5, 5.5, 2.1, 1.3, ["Grievance Context", "Regulatory Templates"]),
        ("5.4 Memo Generation", 8.0, 5.5, 2.1, 1.3, ["Automated Draft", "Statutory Sections"]),
        ("5.5 Officer Sign-Off", 8.0, 1.8, 2.1, 1.3, ["Human Edit / Approve", "Digital Signature"]),
        ("5.6 Citizen Dispatch", 5.5, 1.8, 2.1, 1.3, ["Email/SMS Trigger", "Status -> RESOLVED"])
    ]
    for title, x, y, w, h, lines in steps:
        draw_box(ax, x, y, w, h, title, lines, fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 1.5, 1.8, 2.6, 1.2, "D1: Grievance Master", "Status: Resolved")

    draw_arrow(ax, 2.6, 6.1, 3.0, 6.1)
    draw_arrow(ax, 5.1, 6.1, 5.5, 6.1)
    draw_arrow(ax, 7.6, 6.1, 8.0, 6.1)
    draw_arrow(ax, 9.0, 5.5, 9.0, 3.1)
    draw_arrow(ax, 8.0, 2.4, 7.6, 2.4)
    draw_arrow(ax, 5.5, 2.4, 4.1, 2.4, "Update Case Resolution")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig11_level2_dfd_p5.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 12: Level 2 DFD Process 6.0 Statutory PDF Receipt & Dynamic QR Encoding
# -------------------------------------------------------------
def gen_fig12():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 12: Level 2 DFD: Process 6.0, ReportLab PDF Receipt & Dynamic QR Encoding", "Statutory Acknowledgement Receipt Generation with Embedded Verification")

    steps = [
        ("6.1 Metadata Ingestion", 0.5, 5.5, 2.1, 1.3, ["Complaint ID, Time", "Masked Complainant"]),
        ("6.2 QR Code Synthesizer", 3.0, 5.5, 2.1, 1.3, ["ISO/IEC 18004 2D", "Dynamic Base URL"]),
        ("6.3 Platypus Layout", 5.5, 5.5, 2.1, 1.3, ["Flowable Tables", "Bank SPIT Branding"]),
        ("6.4 Legal Notice Block", 8.0, 5.5, 2.1, 1.3, ["RBI Ombudsman Info", "DPDP Act Notice"]),
        ("6.5 PDF Compilation", 8.0, 1.8, 2.1, 1.3, ["Vector Binary Stream", "Fast Byte Response"]),
        ("6.6 Citizen Download", 5.5, 1.8, 2.1, 1.3, ["HTTP 200 File Stream", "Public Status Link"])
    ]
    for title, x, y, w, h, lines in steps:
        draw_box(ax, x, y, w, h, title, lines, fc="#EFF6FF", ec="#3B82F6")

    draw_cylinder(ax, 1.5, 1.8, 2.6, 1.2, "D8: Forensic Ledger", "Receipt SHA-256 Hash")

    draw_arrow(ax, 2.6, 6.1, 3.0, 6.1)
    draw_arrow(ax, 5.1, 6.1, 5.5, 6.1)
    draw_arrow(ax, 7.6, 6.1, 8.0, 6.1)
    draw_arrow(ax, 9.0, 5.5, 9.0, 3.1)
    draw_arrow(ax, 8.0, 2.4, 7.6, 2.4)
    draw_arrow(ax, 5.5, 2.4, 4.1, 2.4, "Log Receipt Generation")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig12_level2_dfd_p6.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 13: Master Entity-Relationship Diagram (18 Tables)
# -------------------------------------------------------------
def gen_fig13():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=220)
    ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 13: Relational Entity-Relationship Diagram (Master ERD across 18 Tables)", "Normalized PostgreSQL Relational Schema with Primary Keys, Foreign Keys, and Cardinalities")

    # Grid of core entity tables
    tables = [
        ("Citizens", 0.5, 7.0, 2.2, 1.8, ["PK: citizen_id", "name, email_hash", "phone_masked", "created_at"], "#EFF6FF", "#3B82F6"),
        ("Grievances", 3.3, 7.0, 2.4, 1.8, ["PK: grievance_id", "FK: citizen_id", "FK: category_id", "raw_text_redacted", "status, priority, sla"], "#EFF6FF", "#3B82F6"),
        ("ComplaintCategories", 6.3, 7.0, 2.4, 1.8, ["PK: category_id", "category_name", "statutory_sla_hours", "escalation_tier_max"], "#FEF3C7", "#D97706"),
        ("Subcategories", 9.3, 7.0, 2.2, 1.8, ["PK: subcat_id", "FK: category_id", "subcat_name", "sbert_centroid_vector"], "#FEF3C7", "#D97706"),

        ("DocumentAttachments", 0.5, 4.0, 2.2, 1.8, ["PK: attachment_id", "FK: grievance_id", "file_path, file_hash", "upload_timestamp"], "#EFF6FF", "#3B82F6"),
        ("OCRExtractions", 3.3, 4.0, 2.4, 1.8, ["PK: ocr_id", "FK: attachment_id", "extracted_amount", "extracted_ref_no", "match_confidence"], "#ECFDF5", "#10B981"),
        ("Officers", 6.3, 4.0, 2.4, 1.8, ["PK: officer_id", "name, email, role", "department, capacity", "is_active"], "#F3E8FF", "#8B5CF6"),
        ("CaseAssignments", 9.3, 4.0, 2.2, 1.8, ["PK: assignment_id", "FK: grievance_id", "FK: officer_id", "assigned_at, status"], "#F3E8FF", "#8B5CF6"),

        ("PIIAuditLogs", 0.5, 1.0, 2.2, 1.8, ["PK: pii_log_id", "FK: grievance_id", "entity_type (Card/PAN)", "redacted_span, salt_hash"], "#FEF2F2", "#EF4444"),
        ("ResolutionMemos", 3.3, 1.0, 2.4, 1.8, ["PK: memo_id", "FK: grievance_id", "FK: officer_id", "memo_text, llm_prompt", "final_decision"], "#ECFDF5", "#10B981"),
        ("ErlangSimulations", 6.3, 1.0, 2.4, 1.8, ["PK: sim_id", "arrival_rate_lambda", "service_rate_mu", "staffing_c, wait_wq", "simulated_at"], "#FEF3C7", "#D97706"),
        ("ForensicAuditTrail", 9.3, 1.0, 2.2, 1.8, ["PK: audit_id", "FK: grievance_id", "action, actor_id", "prev_hash, block_hash", "timestamp (ISO)"], "#FEF2F2", "#EF4444")
    ]

    for title, x, y, w, h, cols, fc, ec in tables:
        draw_box(ax, x, y, w, h, title, cols, fc=fc, ec=ec, title_size=9, body_size=7.5)

    # Connections
    draw_arrow(ax, 2.7, 7.9, 3.3, 7.9, "1:N")
    draw_arrow(ax, 6.3, 7.9, 5.7, 7.9, "1:N")
    draw_arrow(ax, 8.7, 7.9, 9.3, 7.9, "1:N")
    draw_arrow(ax, 4.5, 7.0, 4.5, 5.8, "1:N")
    draw_arrow(ax, 2.7, 4.9, 3.3, 4.9, "1:1")
    draw_arrow(ax, 8.7, 4.9, 9.3, 4.9, "1:N")
    draw_arrow(ax, 5.7, 7.0, 10.4, 5.8, "1:N", rad=0.2)
    draw_arrow(ax, 4.5, 4.0, 4.5, 2.8, "1:1")
    draw_arrow(ax, 1.6, 7.0, 1.6, 2.8, "1:N")
    draw_arrow(ax, 5.7, 7.0, 10.4, 2.8, "1:N", rad=-0.2)

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig13_master_erd.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# Figure 14: Schema Normalization Dependency Graph
# -------------------------------------------------------------
def gen_fig14():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    draw_header(ax, "Figure 14: Functional Dependency Graph & 3NF/BCNF Normalization Decomposition", "Decomposition of Grievance Entities Eliminating Insertion, Update, and Deletion Anomalies")

    stages = [
        ("Unnormalized (UNF)", 0.5, 6.8, 3.0, 1.8, ["Raw Ingestion Tuples", "Repeating Evidence Groups", "Transitive Attributes (Citizen/Officer)"], "#FEF2F2", "#EF4444"),
        ("First Normal Form (1NF)", 4.0, 6.8, 3.0, 1.8, ["Atomic Column Attributes", "Primary Key: (GrievanceID, FileID)", "No Repeating Multi-Value Groups"], "#FEF3C7", "#D97706"),
        ("Second Normal Form (2NF)", 7.5, 6.8, 3.0, 1.8, ["Full Functional Dependency", "Eliminated Partial Dependencies", "Separate DocumentAttachments Table"], "#EFF6FF", "#3B82F6"),
        ("Third Normal Form (3NF)", 4.0, 2.5, 3.0, 1.8, ["Removed Transitive Dependencies", "CatID -> (CatName, SLA)", "OfficerID -> (Dept, Capacity)"], "#ECFDF5", "#10B981"),
        ("Boyce-Codd Normal Form (BCNF)", 7.5, 2.5, 3.0, 1.8, ["Every Determinant is a Superkey", "Strict Functional Closure X -> Y", "Lossless Join & Dependency Preserving"], "#F3E8FF", "#8B5CF6")
    ]
    for title, x, y, w, h, lines, fc, ec in stages:
        draw_box(ax, x, y, w, h, title, lines, fc=fc, ec=ec, title_size=9, body_size=7.5)

    draw_arrow(ax, 3.5, 7.7, 4.0, 7.7, "Atomicity Rule")
    draw_arrow(ax, 7.0, 7.7, 7.5, 7.7, "Remove Partial FDs")
    draw_arrow(ax, 9.0, 6.8, 5.5, 4.3, "Remove Transitive FDs", rad=0.2)
    draw_arrow(ax, 7.0, 3.4, 7.5, 3.4, "Strict Superkey Rule")

    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig14_normalization_graph.png", bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    print("Generating Figures 1 to 14...")
    gen_fig01()
    gen_fig02()
    gen_fig03()
    gen_fig04()
    gen_fig05()
    gen_fig06()
    gen_fig07()
    gen_fig08()
    gen_fig09()
    gen_fig10()
    gen_fig11()
    gen_fig12()
    gen_fig13()
    gen_fig14()
    print("Batch 1 (Figs 1-14) completed successfully!")
