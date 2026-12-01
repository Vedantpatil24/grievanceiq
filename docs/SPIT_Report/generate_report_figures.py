import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

FIGURES_DIR = r"G:\Mini_project\docs\SPIT_Report\figures"
os.makedirs(FIGURES_DIR, exist_ok=True)

# -------------------------------------------------------------
# Figure 1: 3-Tier System Architecture
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

# Tier 1: Client
ax.add_patch(patches.FancyBboxPatch((0.5, 5.0), 9.0, 1.6, boxstyle="round,pad=0.2", ec="#1E3A8A", fc="#EFF6FF", lw=2))
ax.text(5.0, 6.3, "PRESENTATION TIER (CLIENT)", ha="center", va="center", fontsize=12, fontweight="bold", color="#1E3A8A")
ax.add_patch(patches.Rectangle((1.0, 5.2), 2.3, 0.8, ec="#3B82F6", fc="#DBEAFE", lw=1.5))
ax.text(2.15, 5.6, "React 18 / Vite SPA\nTailwind CSS", ha="center", va="center", fontsize=9, fontweight="bold")
ax.add_patch(patches.Rectangle((3.8, 5.2), 2.4, 0.8, ec="#3B82F6", fc="#DBEAFE", lw=1.5))
ax.text(5.0, 5.6, "Web Speech API\nZero-Latency Buffer", ha="center", va="center", fontsize=9, fontweight="bold")
ax.add_patch(patches.Rectangle((6.7, 5.2), 2.4, 0.8, ec="#3B82F6", fc="#DBEAFE", lw=1.5))
ax.text(7.9, 5.6, "Trilingual State Store\n(EN / HI / MR 222 Keys)", ha="center", va="center", fontsize=9, fontweight="bold")

# Arrow 1
ax.annotate("", xy=(5.0, 4.3), xytext=(5.0, 5.0), arrowprops=dict(arrowstyle="<->", color="#1E3A8A", lw=2))
ax.text(5.15, 4.65, "JSON over HTTPS (RESTful APIs)", va="center", fontsize=9, color="#1E3A8A", fontweight="bold")

# Tier 2: Backend
ax.add_patch(patches.FancyBboxPatch((0.5, 2.0), 9.0, 2.3, boxstyle="round,pad=0.2", ec="#047857", fc="#ECFDF5", lw=2))
ax.text(5.0, 4.0, "APPLICATION & BUSINESS LOGIC TIER (FastAPI ASGI)", ha="center", va="center", fontsize=12, fontweight="bold", color="#047857")
boxes_t2 = [
    ("DPDP 2023 Masking\n(Regex Tokenizer)", 1.0, 2.3, 2.2),
    ("NLP Categorization\n(TF-IDF + MNB 15k)", 3.4, 2.3, 2.2),
    ("ReportLab Engine\n(Dynamic QR PDF)", 5.8, 2.3, 2.0),
    ("Queue & XAI Engine\n(M/M/c + OCR)", 8.0, 2.3, 1.3)
]
for text, x, y, w in boxes_t2:
    ax.add_patch(patches.Rectangle((x, y), w, 1.3, ec="#10B981", fc="#D1FAE5", lw=1.5))
    ax.text(x + w/2, y + 0.65, text, ha="center", va="center", fontsize=8.5, fontweight="bold")

# Arrow 2
ax.annotate("", xy=(5.0, 1.4), xytext=(5.0, 2.0), arrowprops=dict(arrowstyle="<->", color="#047857", lw=2))
ax.text(5.15, 1.7, "ACID SQL Queries (WAL Mode)", va="center", fontsize=9, color="#047857", fontweight="bold")

# Tier 3: Database
ax.add_patch(patches.FancyBboxPatch((0.5, 0.2), 9.0, 1.2, boxstyle="round,pad=0.2", ec="#7C3AED", fc="#F5F3FF", lw=2))
ax.text(5.0, 1.15, "DATA PERSISTENCE TIER (SQLite 3NF Schema)", ha="center", va="center", fontsize=12, fontweight="bold", color="#7C3AED")
db_tables = ["complaints", "users", "evidence_documents", "audit_logs", "notifications"]
for idx, tbl in enumerate(db_tables):
    x_pos = 0.8 + idx * 1.75
    ax.add_patch(patches.Rectangle((x_pos, 0.4), 1.55, 0.55, ec="#8B5CF6", fc="#EDE9FE", lw=1.2))
    ax.text(x_pos + 0.775, 0.675, tbl, ha="center", va="center", fontsize=8, fontweight="bold", color="#4C1D95")

plt.tight_layout()
plt.savefig(os.path.join(FIGURES_DIR, "architecture.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# Figure 2: DFD Level 1
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
ax.set_xlim(0, 9)
ax.set_ylim(0, 5)
ax.axis('off')

# Entities & Processes
ax.add_patch(patches.Rectangle((0.3, 3.6), 1.8, 1.0, ec="#1E3A8A", fc="#EFF6FF", lw=2))
ax.text(1.2, 4.1, "Customer /\nDepositor", ha="center", va="center", fontweight="bold", fontsize=9)

ax.add_patch(patches.Circle((4.5, 4.1), 0.7, ec="#047857", fc="#ECFDF5", lw=2))
ax.text(4.5, 4.1, "1.0 Ingestion\n& DPDP Mask", ha="center", va="center", fontweight="bold", fontsize=8)

ax.add_patch(patches.Circle((7.5, 4.1), 0.7, ec="#047857", fc="#ECFDF5", lw=2))
ax.text(7.5, 4.1, "2.0 NLP\nCategorization", ha="center", va="center", fontweight="bold", fontsize=8)

ax.add_patch(patches.Circle((7.5, 1.5), 0.7, ec="#047857", fc="#ECFDF5", lw=2))
ax.text(7.5, 1.5, "3.0 PDF & QR\nGeneration", ha="center", va="center", fontweight="bold", fontsize=8)

ax.add_patch(patches.Rectangle((3.2, 1.0), 2.6, 0.9, ec="#7C3AED", fc="#F5F3FF", lw=2))
ax.text(4.5, 1.45, "D1: Complaints\nRelational DB", ha="center", va="center", fontweight="bold", fontsize=9)

ax.add_patch(patches.Rectangle((0.3, 1.0), 1.8, 0.9, ec="#B45309", fc="#FEF3C7", lw=2))
ax.text(1.2, 1.45, "Resolution\nOfficer", ha="center", va="center", fontweight="bold", fontsize=9)

# Connecting arrows
ax.annotate("", xy=(3.8, 4.1), xytext=(2.1, 4.1), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1E3A8A"))
ax.text(2.95, 4.3, "Submit dispute", ha="center", fontsize=7.5)

ax.annotate("", xy=(6.8, 4.1), xytext=(5.2, 4.1), arrowprops=dict(arrowstyle="->", lw=1.5, color="#047857"))
ax.text(6.0, 4.3, "Cleaned text", ha="center", fontsize=7.5)

ax.annotate("", xy=(7.5, 2.2), xytext=(7.5, 3.4), arrowprops=dict(arrowstyle="->", lw=1.5, color="#047857"))
ax.text(7.85, 2.8, "Predicted cat", ha="center", fontsize=7.5)

ax.annotate("", xy=(5.8, 1.45), xytext=(6.8, 1.5), arrowprops=dict(arrowstyle="->", lw=1.5, color="#7C3AED"))
ax.text(6.3, 1.7, "Store record", ha="center", fontsize=7.5)

ax.annotate("", xy=(2.1, 1.45), xytext=(3.2, 1.45), arrowprops=dict(arrowstyle="->", lw=1.5, color="#B45309"))
ax.text(2.65, 1.7, "Fetch queue", ha="center", fontsize=7.5)

plt.tight_layout()
plt.savefig(os.path.join(FIGURES_DIR, "dfd_level1.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# Figure 3: Performance Latency Comparison Chart
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
categories = ['Queue Analytics\n(Before Indexing)', 'Queue Analytics\n(After Optimization)', 
              'Evidence Verification\n(EasyOCR Inference)', 'PDF Receipt Synthesis\n(ReportLab + QR)', 
              'Complaint Ingestion\n(DPDP Regex + MNB)']
latencies = [855.4, 28.4, 480.0, 62.8, 24.1]
colors = ['#EF4444', '#10B981', '#F59E0B', '#3B82F6', '#8B5CF6']

bars = ax.barh(categories, latencies, color=colors, height=0.55, edgecolor='black', linewidth=0.8)
ax.set_xlabel('Response Latency (milliseconds - lower is better)', fontsize=10, fontweight='bold')
ax.set_title('GrievanceIQ Computational & Network Latency Profile', fontsize=12, fontweight='bold', pad=12)
ax.grid(axis='x', linestyle='--', alpha=0.5)

for bar in bars:
    w = bar.get_width()
    ax.text(w + 12, bar.get_y() + bar.get_height()/2, f"{w:.1f} ms", va='center', ha='left', fontsize=9, fontweight='bold')

ax.set_xlim(0, 950)
plt.tight_layout()
plt.savefig(os.path.join(FIGURES_DIR, "latency_chart.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# Figure 4: DPDP Act 2023 Masking Flow
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4), dpi=300)
ax.set_xlim(0, 9)
ax.set_ylim(0, 4)
ax.axis('off')

ax.add_patch(patches.FancyBboxPatch((0.5, 2.2), 2.2, 1.2, boxstyle="round,pad=0.1", ec="#DC2626", fc="#FEE2E2", lw=1.5))
ax.text(1.6, 2.9, "Raw Citizen Input", ha="center", va="center", fontweight="bold", fontsize=9.5, color="#991B1B")
ax.text(1.6, 2.5, "Card: 4111 2222 3333 4444\nPAN: abcde1234f\nAadhaar: 1234 5678 9012", ha="center", va="center", fontsize=7.5)

ax.add_patch(patches.FancyBboxPatch((3.5, 2.2), 2.4, 1.2, boxstyle="round,pad=0.1", ec="#2563EB", fc="#DBEAFE", lw=1.5))
ax.text(4.7, 2.9, "DPDP Ingestion Filter", ha="center", va="center", fontweight="bold", fontsize=9.5, color="#1E40AF")
ax.text(4.7, 2.5, "Compiled Regex Automata\nCase-Insensitive Match\nAtomic Substitution", ha="center", va="center", fontsize=7.5)

ax.add_patch(patches.FancyBboxPatch((6.6, 2.2), 2.1, 1.2, boxstyle="round,pad=0.1", ec="#059669", fc="#D1FAE5", lw=1.5))
ax.text(7.65, 2.9, "Sanitized Payload", ha="center", va="center", fontweight="bold", fontsize=9.5, color="#065F46")
ax.text(7.65, 2.5, "Card: XXXX-XXXX-...\nPAN: XXXXX0000X\nAadhaar: XXXX-XXXX-...", ha="center", va="center", fontsize=7.5)

ax.annotate("", xy=(3.5, 2.8), xytext=(2.7, 2.8), arrowprops=dict(arrowstyle="->", lw=2, color="#2563EB"))
ax.annotate("", xy=(6.6, 2.8), xytext=(5.9, 2.8), arrowprops=dict(arrowstyle="->", lw=2, color="#059669"))

# Database save box
ax.add_patch(patches.Rectangle((3.5, 0.4), 5.2, 0.9, ec="#7C3AED", fc="#F5F3FF", lw=1.5))
ax.text(6.1, 0.85, "Persistent Relational Storage (SQLite WAL) & Application Logs\n[100% DPDP Act 2023 Compliant - Zero PII Leakage]", ha="center", va="center", fontweight="bold", fontsize=8.5, color="#4C1D95")

ax.annotate("", xy=(7.65, 1.3), xytext=(7.65, 2.2), arrowprops=dict(arrowstyle="->", lw=1.5, color="#7C3AED"))

plt.tight_layout()
plt.savefig(os.path.join(FIGURES_DIR, "dpdp_flow.png"), bbox_inches='tight')
plt.close()

# Copy SPIT logo as spitlogo.png in figures too
if os.path.exists(r"G:\Mini_project\docs\SPIT_Report\spitlogo.png"):
    import shutil
    shutil.copy(r"G:\Mini_project\docs\SPIT_Report\spitlogo.png", os.path.join(FIGURES_DIR, "spitlogo.png"))
    shutil.copy(r"G:\Mini_project\docs\SPIT_Report\spitlogo.pdf", os.path.join(FIGURES_DIR, "spitlogo.pdf"))

print("Successfully generated all project figures in:", FIGURES_DIR)
