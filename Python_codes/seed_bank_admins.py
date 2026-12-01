"""
seed_bank_admins.py - Seeds Multi-Tenant Bank Sub-Admins and RBI Super-Admin with 2FA/TOTP
"""
import os
import sqlite3
import bcrypt
import pyotp
import json
import hashlib

DB_PATH = os.path.join(os.path.dirname(__file__), "grievanceiq.db")

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

def hash_pw(pw: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pw.encode("utf-8"), salt).decode("utf-8")

def generate_backup_codes(n=8):
    raw_codes = [pyotp.random_base32()[:8].upper() for _ in range(n)]
    hashed_codes = [hashlib.sha256(code.encode()).hexdigest() for code in raw_codes]
    return raw_codes, json.dumps(hashed_codes)

# Verify company IDs
c.execute("SELECT company_id, company_name FROM companies WHERE company_id IN (1, 2, 3, 4);")
companies = dict(c.fetchall())
print("Found Target Banks:", companies)

admin_accounts = [
    {
        "username": "rbi_admin",
        "email": "rbi.ombudsman@rbi.org.in",
        "full_name": "RBI Central Banking Ombudsman",
        "role": "admin",
        "company_id": None,
        "password": "Admin@rbi2026",
    },
    {
        "username": "admin_sbi",
        "email": "nodal.officer@sbi.co.in",
        "full_name": "SBI Principal Nodal Officer",
        "role": "bank_admin",
        "company_id": 1,
        "password": "Admin@sbi2026",
    },
    {
        "username": "admin_hdfc",
        "email": "nodal.officer@hdfcbank.com",
        "full_name": "HDFC Grievance Redressal Head",
        "role": "bank_admin",
        "company_id": 2,
        "password": "Admin@hdfc2026",
    },
    {
        "username": "admin_icici",
        "email": "nodal.officer@icicibank.com",
        "full_name": "ICICI Dispute Operations Head",
        "role": "bank_admin",
        "company_id": 3,
        "password": "Admin@icici2026",
    },
    {
        "username": "admin_axis",
        "email": "nodal.officer@axisbank.com",
        "full_name": "Axis Bank Nodal Administrator",
        "role": "bank_admin",
        "company_id": 4,
        "password": "Admin@axis2026",
    }
]

# Ensure original 'admin' also has company_id=None and valid role='admin'
c.execute("UPDATE users SET role = 'admin', company_id = NULL WHERE username = 'admin';")

print("\n--- Seeding / Updating Admin Accounts ---")
seeded_credentials = []

for acc in admin_accounts:
    # Check if exists
    c.execute("SELECT user_id, mfa_secret FROM users WHERE username = ?;", (acc["username"],))
    row = c.fetchone()
    
    totp_secret = pyotp.random_base32()
    raw_backups, json_hashed_backups = generate_backup_codes()
    hashed_pw = hash_pw(acc["password"])
    
    if row:
        user_id = row[0]
        c.execute("""
            UPDATE users 
            SET email = ?, hashed_password = ?, full_name = ?, role = ?, company_id = ?, 
                mfa_enabled = 1, mfa_secret = ?, backup_codes = ?
            WHERE user_id = ?;
        """, (acc["email"], hashed_pw, acc["full_name"], acc["role"], acc["company_id"], totp_secret, json_hashed_backups, user_id))
        print(f"Updated: {acc['username']} (Role: {acc['role']}, Bank ID: {acc['company_id']})")
    else:
        c.execute("""
            INSERT INTO users (username, email, hashed_password, full_name, role, company_id, is_active, mfa_enabled, mfa_secret, backup_codes)
            VALUES (?, ?, ?, ?, ?, ?, 1, 1, ?, ?);
        """, (acc["username"], acc["email"], hashed_pw, acc["full_name"], acc["role"], acc["company_id"], totp_secret, json_hashed_backups))
        print(f"Created: {acc['username']} (Role: {acc['role']}, Bank ID: {acc['company_id']})")

    # Generate current TOTP code for immediate testing verification
    totp = pyotp.TOTP(totp_secret)
    current_code = totp.now()
    seeded_credentials.append({
        "username": acc["username"],
        "password": acc["password"],
        "role": acc["role"],
        "bank": companies.get(acc["company_id"], "All Banks (RBI)"),
        "totp_secret": totp_secret,
        "current_sample_totp": current_code,
        "backup_code": raw_backups[0]
    })

# Assign existing demo officers to respective banks
c.execute("UPDATE users SET company_id = 1 WHERE username = 'officer_retail';")
c.execute("UPDATE users SET company_id = 2 WHERE username = 'officer_cards';")
c.execute("UPDATE users SET company_id = 3 WHERE username = 'officer_loans';")

# Seed Dedicated Bank Officers
bank_officers = [
    ("sbi_officer_retail", "sbi.retail@sbi.co.in", "SBI Retail Dispute Officer", "officer", 1, 1, "emp123"),
    ("sbi_officer_cards", "sbi.cards@sbi.co.in", "SBI Credit Card Desk", "officer", 1, 2, "emp123"),
    ("hdfc_officer_retail", "hdfc.retail@hdfcbank.com", "HDFC Retail Grievance Officer", "officer", 2, 1, "emp123"),
    ("hdfc_officer_cards", "hdfc.cards@hdfcbank.com", "HDFC Cards & Merchant Desk", "officer", 2, 2, "emp123"),
    ("icici_officer_retail", "icici.retail@icicibank.com", "ICICI Retail Dispute Officer", "officer", 3, 1, "emp123"),
    ("axis_officer_retail", "axis.retail@axisbank.com", "Axis Grievance Redressal Officer", "officer", 4, 1, "emp123"),
]

for uname, uemail, ufname, urole, ucid, udid, upw in bank_officers:
    c.execute("SELECT user_id FROM users WHERE username = ?;", (uname,))
    if c.fetchone():
        c.execute("""
            UPDATE users SET email = ?, full_name = ?, role = ?, company_id = ?, department_id = ?, is_active = 1
            WHERE username = ?;
        """, (uemail, ufname, urole, ucid, udid, uname))
    else:
        hpw = hash_pw(upw)
        c.execute("""
            INSERT INTO users (username, email, hashed_password, full_name, role, company_id, department_id, is_active, mfa_enabled)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1, 0);
        """, (uname, uemail, hpw, ufname, urole, ucid, udid))
    print(f"Officer Ready: {uname} (Bank: {companies.get(ucid)}, Dept: {udid})")

conn.commit()
conn.close()

print("\n=== SEEDING SUMMARY (Credentials & 2FA Secrets) ===")
for cred in seeded_credentials:
    print(f"User: {cred['username']:<12} | Pw: {cred['password']:<14} | Role: {cred['role']:<10} | Bank: {cred['bank']}")
    print(f"  TOTP Secret: {cred['totp_secret']} | Sample Code (now): {cred['current_sample_totp']} | Backup Code: {cred['backup_code']}")
