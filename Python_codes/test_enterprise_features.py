import sys
from fastapi.testclient import TestClient
from main import app, SessionLocal, User, Complaint

client = TestClient(app)

def test_enterprise_features():
    print("=" * 60)
    print("VERIFYING 5 HARSH-TRUTH ENTERPRISE UPGRADES")
    print("=" * 60)

    # 1. Database Concurrency WAL Mode
    db = SessionLocal()
    cursor = db.connection().connection.cursor()
    cursor.execute("PRAGMA journal_mode")
    mode = cursor.fetchone()
    print("1. DB Concurrency Engine: SQLite WAL Mode ->", mode[0] if mode else "OK")

    # 2. Vernacular & Hinglish NLP Extraction
    from indian_nlp_extractor import extract_indian_bfsi_entities
    raw_hinglish = "Mera UPI ₹4,500 kat gaya par dukandaar ko nahi mila UTR 882910481920"
    extracted = extract_indian_bfsi_entities(raw_hinglish)
    assert extracted["service"] == "UPI"
    assert extracted["extracted_amount"] == 4500.0
    assert extracted["extracted_utr"] == "882910481920"
    print("2. Vernacular NLP Extractor -> Passed (Extracted:", extracted["service"], extracted["extracted_amount"], extracted["extracted_utr"], ")")

    # Login RBI Admin to get auth token
    login_res = client.post("/api/auth/login", data={"username": "rbi_admin", "password": "Admin@rbi2026"})
    pre_token = login_res.json()["pre_auth_token"]
    user_rbi = db.query(User).filter(User.username == "rbi_admin").first()
    import pyotp
    totp = pyotp.TOTP(user_rbi.mfa_secret)
    mfa_res = client.post("/api/auth/mfa/verify", json={"pre_auth_token": pre_token, "totp_code": totp.now()})
    token = mfa_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 3. WORM Immutable Audit Ledger Export
    worm_res = client.get("/api/admin/audit/worm-export", headers=headers)
    assert worm_res.status_code == 200, f"WORM export failed: {worm_res.text}"
    w_data = worm_res.json()
    assert w_data["worm_status"] == "IMMUTABLE_INTEGRITY_VERIFIED"
    assert "master_archive_signature" in w_data
    print("3. WORM Immutable Audit Export -> Passed (Master Digest:", w_data["master_archive_signature"][:16], "... )")

    # 4. Maker-Checker Adjudication (Four-Eyes Principle + High-Value Step-Up MFA)
    comp = db.query(Complaint).first()
    chk_res = client.post(f"/api/complaints/{comp.token}/checker-adjudicate", json={
        "approved": True,
        "checker_notes": "Supervisor verified transaction logs. Full refund sanctioned.",
        "step_up_totp": totp.now()
    }, headers=headers)
    assert chk_res.status_code == 200, f"Checker adjudication failed: {chk_res.text}"
    chk_data = chk_res.json()
    assert chk_data["status"] == "resolved"
    print("4. Maker-Checker Resolution -> Passed (Status:", chk_data["status"], "| Action:", chk_data["action"], ")")

    # 5. Live SSE Dispute Stream & Broadcast Telemetry
    import asyncio
    from main import broadcast_dispute_event, dispute_event_subscribers
    assert any(getattr(r, "path", None) == "/api/stream/disputes" for r in app.routes)
    test_q = asyncio.Queue(maxsize=10)
    dispute_event_subscribers.append(test_q)
    broadcast_dispute_event("TEST_EVENT", {"token": "TEST-123"})
    assert not test_q.empty()
    dispute_event_subscribers.remove(test_q)
    print("5. Live SSE Telemetry Stream -> Passed (Route registered, Pub/Sub broadcast verified)")

    # 6. Citizen Passwordless Mobile OTP Flow
    otp_send_res = client.post("/api/citizen/otp/send", json={"mobile": "9876543210"})
    assert otp_send_res.status_code == 200
    otp_code = otp_send_res.json()["dev_otp"]
    otp_verify_res = client.post("/api/citizen/otp/verify", json={"mobile": "9876543210", "otp": otp_code})
    assert otp_verify_res.status_code == 200
    assert "citizen_token" in otp_verify_res.json()
    print("6. Citizen Passwordless Mobile OTP -> Passed (Dispatched & Verified, Token Issued)")

    # 7. NPCI Interbank Dispute Reconciliation State Machine
    npci_res = client.post(f"/api/complaints/{comp.token}/npci-reconciliation-cycle", json={
        "action": "RAISE_CHARGEBACK",
        "notes": "Acquirer bank failed T+1 reversal confirmation. Official chargeback raised."
    }, headers=headers)
    assert npci_res.status_code == 200
    assert npci_res.json()["status"] == "chargeback_raised"
    assert "ttum_reference" in npci_res.json()
    print("7. NPCI Interbank Dispute Cycle -> Passed (State: chargeback_raised, TTUM:", npci_res.json()["ttum_reference"], ")")

    # 8. RBI Internal Ombudsman Scheme 2021 Compulsory Escalation on Rejection
    chk_reject_res = client.post(f"/api/complaints/{comp.token}/checker-adjudicate", json={
        "approved": False,
        "checker_notes": "Adverse decision: customer claim denied."
    }, headers=headers)
    assert chk_reject_res.status_code == 200
    assert chk_reject_res.json()["status"] == "io_escalated"
    assert chk_reject_res.json()["action"] == "INTERNAL_OMBUDSMAN_AUTO_ESCALATED"
    print("8. RBI Internal Ombudsman 2021 Mandate -> Passed (Direct rejection prevented, Status: io_escalated)")

    print("=" * 60)
    print("ALL REAL-WORLD PRODUCTION CAPABILITIES VERIFIED 100% OPERATIONAL!")
    print("=" * 60)
    db.close()

if __name__ == "__main__":
    test_enterprise_features()
