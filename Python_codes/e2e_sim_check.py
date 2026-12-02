"""Full E2E simulation across Customer, Officer, Bank Sub-Admin, and RBI Super-Admin."""
import uuid
from fastapi.testclient import TestClient
from main import app, SessionLocal, User, Complaint, Company

client = TestClient(app)
db = SessionLocal()

print("=== 1. CUSTOMER FLOW ===")
cust_email = f"demo_{uuid.uuid4().hex[:8]}@example.com"
reg = client.post("/api/auth/register", json={"email": cust_email, "password": "TestUser@123", "full_name": "Demo Citizen"})
assert reg.status_code == 200, f"Register failed: {reg.text}"
cust_token = reg.json()["access_token"]
cust_id = reg.json()["user"]["user_id"]
cust_hdr = {"Authorization": f"Bearer {cust_token}"}

otp1 = client.post("/api/citizen/otp/send", json={"mobile": "9876543210"})
assert otp1.status_code == 200 and "dev_otp" in otp1.json(), otp1.text
otp2 = client.post("/api/citizen/otp/verify", json={"mobile": "9876543210", "otp": otp1.json()["dev_otp"]})
assert otp2.status_code == 200, otp2.text

sbi = db.query(Company).filter(Company.company_name.ilike("%State Bank%")).first()
proof_path = r"g:\Mini_project\Sample_Proof_Documents\upi_imps_statement_proof.png"
with open(proof_path, "rb") as pf:
    sub = client.post("/api/complaints/submit", data={
        "company_id": sbi.company_id,
        "service_type": "UPI / IMPS / Digital Fund Transfer",
        "transaction_date": "2026-11-28",
        "description": "UPI 4500 rs kat gaye UTR 882910481920 Aadhaar 234567891234 PAN ABCDE1234F",
        "amount": "4500",
        "reference_id": "882910481920",
        "customer_id": str(cust_id),
    }, files={"proof_file": ("upi_imps_statement_proof.png", pf, "image/png")})
assert sub.status_code == 200, f"Submit failed: {sub.text}"
tkn = sub.json()["token"]
comp = db.query(Complaint).filter(Complaint.token == tkn).first()
assert "234567891234" not in comp.description and "ABCDE1234F" not in comp.description, "PII leak in DB!"
assert comp.reference_id == "882910481920", f"12-digit UTR corrupted in reference_id: {comp.reference_id}"

trk = client.get(f"/api/complaints/{tkn}/track")
assert trk.status_code == 200, trk.text
assert "Nova-AI Sentinel" not in str(trk.json()), f"Old name leaked: {trk.json()}"

hist = client.get("/api/customer/complaints", headers=cust_hdr)
assert hist.status_code == 200, hist.text

# Verify HttpOnly cookie auth works without Authorization header + fake magic-byte upload is rejected
assert client.get("/api/auth/me").status_code == 200, "HttpOnly session cookie auth failed!"
bad_up = client.post("/api/complaints/submit", data={
    "company_id": sbi.company_id, "service_type": "UPI / IMPS / Digital Fund Transfer",
    "transaction_date": "2026-11-28", "description": "Testing magic bytes validation for security",
}, files={"proof_file": ("fake.png", b"not-a-real-png-executable", "image/png")})
assert bad_up.status_code == 400 and "magic-byte" in bad_up.text, f"Magic-byte check missed: {bad_up.text}"

pdf = client.get(f"/api/complaints/{tkn}/statutory-receipt")
assert pdf.status_code == 200 and pdf.headers["content-type"] == "application/pdf"

mk = client.post("/api/notifications/mark-read?recipient_type=customer")
assert mk.status_code == 200
notifs = client.get("/api/notifications?recipient_type=customer").json()
assert all(n["is_read"] for n in notifs), "Unread notifications remain after mark-read!"
print(f"Customer flow OK (token={tkn}, PII scrubbed, PDF & mark-read verified)")

print("=== 2. OFFICER FLOW ===")
officer = db.query(User).filter(User.role.in_(["officer", "staff"]), User.company_id == sbi.company_id).first()
assert officer is not None, "No SBI officer found"
# Verify officer endpoints work cleanly
from main import create_access_token
off_token = create_access_token({"sub": officer.username, "role": officer.role, "user_id": officer.user_id, "company_id": officer.company_id})
off_hdr = {"Authorization": f"Bearer {off_token}"}
assert client.get("/api/officer/stats", headers=off_hdr).status_code == 200
assert client.get("/api/officer/complaints", headers=off_hdr).status_code == 200
sw = client.post(f"/api/complaints/{tkn}/simulate-switch-reconciliation", headers=off_hdr)
assert sw.status_code == 200, sw.text
nt = client.post(f"/api/worker/complaints/{tkn}/notes", json={"note_text": "Checked NPCI switch logs."}, headers=off_hdr)
assert nt.status_code == 200, nt.text
ai_ev = client.post(f"/api/worker/complaints/{tkn}/ai-evidence-analysis", headers=off_hdr)
assert ai_ev.status_code == 200, ai_ev.text
res_prop = client.post(f"/api/worker/complaints/{tkn}/resolution", data={
    "resolution_details": "Verified NPCI switch log; initiating T+1 reversal of INR 4500.",
    "resolution_type": "Full Refund",
    "resolved_amount": "4500",
    "transaction_reference": "NPCI-REV-882910",
}, headers=off_hdr)
assert res_prop.status_code == 200, f"Propose resolution failed: {res_prop.text}"
print("Officer flow OK (stats, switch recon, note, propose-resolution)")

print("=== 3. BANK SUB-ADMIN (SBI) FLOW ===")
l1 = client.post("/api/auth/login", data={"username": "admin_sbi", "password": "Admin@sbi2026"}).json()
assert l1.get("mfa_required") and l1.get("demo_totp"), l1
l2 = client.post("/api/auth/mfa/verify", json={"pre_auth_token": l1["pre_auth_token"], "totp_code": l1["demo_totp"]}).json()
sbi_hdr = {"Authorization": f"Bearer {l2['access_token']}"}
sbi_comps = client.get("/api/admin/complaints", headers=sbi_hdr)
assert sbi_comps.status_code == 200 and all(c["company_name"] == sbi.company_name for c in sbi_comps.json())
aud = client.get("/api/admin/audit-logs", headers=sbi_hdr)
assert aud.status_code == 200 and len(aud.json()) > 0, f"Audit logs failed: {aud.text}"
chk = client.post(f"/api/complaints/{tkn}/checker-adjudicate", json={"approved": True, "checker_notes": "Approved after switch verification."}, headers=sbi_hdr)
assert chk.status_code == 200 and chk.json()["status"] == "resolved", chk.text
print("Bank Sub-Admin flow OK (2FA, SBI isolation, Audit Logs, Checker approve)")

print("=== 4. RBI SUPER-ADMIN FLOW ===")
r1 = client.post("/api/auth/login", data={"username": "rbi_admin", "password": "Admin@rbi2026"}).json()
r2 = client.post("/api/auth/mfa/verify", json={"pre_auth_token": r1["pre_auth_token"], "totp_code": r1["demo_totp"]}).json()
rbi_hdr = {"Authorization": f"Bearer {r2['access_token']}"}
assert client.get("/api/admin/audit-logs", headers=rbi_hdr).status_code == 200
assert client.get("/api/admin/audit/worm-export", headers=rbi_hdr).status_code == 200
assert client.get(f"/api/admin/cyber-incident/{tkn}/export", headers=rbi_hdr).status_code == 200
assert client.get("/api/intelligence/bank-leaderboard", headers=rbi_hdr).status_code == 200
assert client.get("/api/analytics/overview").status_code == 200
ai_perf = client.get("/api/analytics/ai-performance")
assert ai_perf.status_code == 200
batch = client.post("/api/analytics/ai-resolve-batch", headers=rbi_hdr)
assert batch.status_code == 200
integ = client.get("/api/admin/audit/verify-integrity", headers=rbi_hdr)
assert integ.status_code == 200 and not integ.json().get("tampered"), integ.text
print("RBI Super-Admin flow OK (Audit, WORM, CERT-In, Leaderboard, AI Co-Pilot HITL, Hash Chain)")
print("ALL E2E ROLE SIMULATIONS PASSED 100%!")
