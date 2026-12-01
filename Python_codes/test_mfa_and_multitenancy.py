"""
test_mfa_and_multitenancy.py - Validates Multi-Tenancy & Two-Factor Authentication (2FA)
"""
import pyotp
import hashlib
from fastapi.testclient import TestClient
from main import app, SessionLocal, User, Complaint

client = TestClient(app)

def test_multitenancy_and_2fa():
    print("=" * 65)
    print("TEST 1: SBI SUB-ADMIN LOGIN (Step 1 - Password Check)")
    print("=" * 65)
    res = client.post("/api/auth/login", data={"username": "admin_sbi", "password": "Admin@sbi2026"})
    assert res.status_code == 200, f"Login failed: {res.text}"
    data = res.json()
    assert data["mfa_required"] is True, "MFA should be required for admin_sbi"
    assert "pre_auth_token" in data, "pre_auth_token missing"
    pre_token = data["pre_auth_token"]
    print("✓ Step 1 Successful: mfa_required=True, pre_auth_token received")

    print("\n" + "=" * 65)
    print("TEST 2: PRE-AUTH TOKEN CANNOT ACCESS PROTECTED ENDPOINTS")
    print("=" * 65)
    res_blocked = client.get("/api/admin/complaints", headers={"Authorization": f"Bearer {pre_token}"})
    assert res_blocked.status_code == 401, f"Pre-auth token should be blocked from admin endpoints, got {res_blocked.status_code}"
    print("✓ Security Check Passed: Pre-auth token blocked with HTTP 401 (MFA required)")

    print("\n" + "=" * 65)
    print("TEST 3: SUBMIT INVALID 2FA CODE")
    print("=" * 65)
    res_bad_otp = client.post("/api/auth/mfa/verify", json={"pre_auth_token": pre_token, "totp_code": "000000"})
    assert res_bad_otp.status_code == 400, "Invalid OTP should return 400"
    print("✓ Invalid OTP Rejected with HTTP 400")

    print("\n" + "=" * 65)
    print("TEST 4: SBI SUB-ADMIN VERIFY WITH VALID TOTP CODE (Step 2)")
    print("=" * 65)
    db = SessionLocal()
    user_sbi = db.query(User).filter(User.username == "admin_sbi").first()
    totp = pyotp.TOTP(user_sbi.mfa_secret)
    valid_code = totp.now()
    db.close()

    res_mfa = client.post("/api/auth/mfa/verify", json={"pre_auth_token": pre_token, "totp_code": valid_code})
    assert res_mfa.status_code == 200, f"MFA verify failed: {res_mfa.text}"
    mfa_data = res_mfa.json()
    assert "access_token" in mfa_data, "access_token missing"
    assert mfa_data["user"]["role"] == "BANK_ADMIN"
    assert mfa_data["user"]["company_id"] == 1
    sbi_token = mfa_data["access_token"]
    print("✓ Step 2 Successful: Valid TOTP accepted, scoped access_token issued")
    print(f"  User: {mfa_data['user']['username']} | Bank: {mfa_data['user']['company_name']}")

    print("\n" + "=" * 65)
    print("TEST 5: STRICT TENANT ISOLATION (SBI Sub-Admin)")
    print("=" * 65)
    res_comp = client.get("/api/admin/complaints", headers={"Authorization": f"Bearer {sbi_token}"})
    assert res_comp.status_code == 200, f"Fetch complaints failed: {res_comp.text}"
    complaints = res_comp.json()
    print(f"  Total Complaints retrieved for SBI: {len(complaints)}")
    
    # Assert every single complaint belongs strictly to SBI
    non_sbi = [c for c in complaints if "State Bank of India" not in c["company_name"]]
    assert len(non_sbi) == 0, f"DATA LEAKAGE DETECTED! Found non-SBI complaints: {non_sbi[:2]}"
    print("✓ Strict Tenant Isolation Verified: 100% of retrieved records belong to SBI (Zero Data Leakage)")

    print("\n" + "=" * 65)
    print("TEST 6: CENTRAL REGULATOR (RBI ADMIN) NATIONWIDE ACCESS")
    print("=" * 65)
    res_rbi_login = client.post("/api/auth/login", data={"username": "rbi_admin", "password": "Admin@rbi2026"})
    rbi_pre_token = res_rbi_login.json()["pre_auth_token"]
    
    db = SessionLocal()
    user_rbi = db.query(User).filter(User.username == "rbi_admin").first()
    rbi_totp = pyotp.TOTP(user_rbi.mfa_secret)
    rbi_valid_code = rbi_totp.now()
    db.close()

    res_rbi_mfa = client.post("/api/auth/mfa/verify", json={"pre_auth_token": rbi_pre_token, "totp_code": rbi_valid_code})
    rbi_token = res_rbi_mfa.json()["access_token"]
    
    res_rbi_comp = client.get("/api/admin/complaints", headers={"Authorization": f"Bearer {rbi_token}"})
    rbi_complaints = res_rbi_comp.json()
    companies_seen = set(c["company_name"] for c in rbi_complaints)
    print(f"  RBI Ombudsman retrieved {len(rbi_complaints)} complaints across {len(companies_seen)} banks:")
    for b in sorted(list(companies_seen))[:6]:
        print(f"   - {b}")
    assert len(companies_seen) > 1, "RBI Admin should see complaints across multiple banks"
    print("✓ RBI Regulator Global Scope Verified: Full cross-bank oversight active")

    # -------------------------------------------------------------
    # TEST 7: EMPLOYEE DIRECTORY MULTI-TENANT ISOLATION
    # -------------------------------------------------------------
    print("\n" + "=" * 65)
    print("TEST 7: EMPLOYEE DIRECTORY TENANT ISOLATION")
    print("=" * 65)
    sbi_emp_res = client.get("/api/admin/employees", headers={"Authorization": f"Bearer {sbi_token}"})
    assert sbi_emp_res.status_code == 200, f"Failed: {sbi_emp_res.text}"
    sbi_emps = sbi_emp_res.json()
    assert len(sbi_emps) > 0, "SBI should have staff/officers registered"
    for emp in sbi_emps:
        assert emp["company_id"] == 1, f"Data Leakage! SBI saw non-SBI staff: {emp}"
    print(f"✓ SBI Staff Isolation: {len(sbi_emps)} officers/staff listed, 100% strictly belong to SBI")

    rbi_emp_res = client.get("/api/admin/employees", headers={"Authorization": f"Bearer {rbi_token}"})
    assert rbi_emp_res.status_code == 200, f"Failed: {rbi_emp_res.text}"
    rbi_emps = rbi_emp_res.json()
    rbi_banks_seen = {e["company_id"] for e in rbi_emps if e["company_id"]}
    assert len(rbi_banks_seen) > 1, "RBI should see staff across all banks"
    print(f"✓ RBI Staff Oversight: {len(rbi_emps)} officers/staff across multiple banks visible")

    # -------------------------------------------------------------
    # TEST 8: CRYPTOGRAPHIC AUDIT LEDGER CHAIN INTEGRITY
    # -------------------------------------------------------------
    print("\n" + "=" * 65)
    print("TEST 8: CRYPTOGRAPHIC AUDIT HASH-CHAIN INTEGRITY")
    print("=" * 65)
    audit_res = client.get("/api/admin/audit/verify-integrity", headers={"Authorization": f"Bearer {rbi_token}"})
    assert audit_res.status_code == 200, f"Integrity check failed: {audit_res.text}"
    audit_data = audit_res.json()
    assert audit_data["status"] == "HEALTHY", f"Corrupted Audit Chain: {audit_data}"
    assert audit_data["tampered"] is False, "Audit tampering detected!"
    assert audit_data["verified_count"] > 100, "Should have verified chained records"
    print(f"✓ SHA-256 Ledger Verified: {audit_data['verified_count']} records cryptographically validated (0 tampering)")

    print("\n" + "=" * 65)
    print("ALL 8 TESTS PASSED WITH 100% SUCCESS!")
    print("=" * 65)

if __name__ == "__main__":
    test_multitenancy_and_2fa()
