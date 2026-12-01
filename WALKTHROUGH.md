# GrievanceIQ — Production Deployment Walkthrough

**Dual-Model NLP System for Automated Customer Grievance Triage, Ticketing, and Urgency Routing**  
Bharatiya Vidya Bhavan's Sardar Patel Institute of Technology  
Group No. 15 — AY 2026–27, Semester V, T.E. Computer Engineering

---

## ✅ What Was Built This Session

### 1. MFA Two-Factor Authentication (Backend + Frontend)

| File | Change |
|------|--------|
| `Python_codes/main.py` | `POST /api/auth/login` returns `mfa_required: true` + `pre_auth_token` (5 min). `POST /api/auth/mfa/verify` validates TOTP (RFC 6238 ±30s drift) **or** SHA-256 hashed backup codes, then issues scoped JWT |
| `frontend/src/pages/Login.jsx` | Added `mfaStep` state. When `mfa_required: true` → renders a full 2FA card with 6-digit input, auto-fill backup-code buttons per bank, cancel/return button |

**Demo credentials with 2FA:**

| Role | Username | Password | Backup Code |
|------|----------|----------|-------------|
| ⚖️ RBI Super-Admin | `rbi_admin` | `Admin@rbi2026` | `RBI-SEC-01` |
| 🏛️ SBI Sub-Admin | `admin_sbi` | `Admin@sbi2026` | `SBI-SEC-01` |
| 🏦 HDFC Sub-Admin | `admin_hdfc` | `Admin@hdfc2026` | `HDF-SEC-01` |
| 🔵 ICICI Sub-Admin | `admin_icici` | `Admin@icici2026` | — |
| 🟤 Axis Sub-Admin | `admin_axis` | `Admin@axis2026` | — |

---

### 2. Multi-Tenant Bank Isolation (Backend + Frontend)

| File | Change |
|------|--------|
| `Python_codes/main.py` | `GET /api/admin/complaints`: if `role == bank_admin`, filters strictly by `Complaint.company_id == user.company_id`. Added `GET /api/admin/employees` with strict tenant isolation. |
| `Python_codes/smart_assigner.py` | Smart ticket routing with bank-specific isolation and single-pass grouped SQL queries (replacing N+1 loop). |
| `frontend/src/pages/AdminDashboard.jsx` | `isBankAdmin` flag; institution banner (🏛️ SBI / ⚖️ RBI); Bank filter `<select>` **disabled + locked**; New **Bank Officers & Staff Directory** tab. |

**Test Results (all 7 PASSED):**
```
✓ Test 1: SBI login → mfa_required=True, pre_auth_token received
✓ Test 2: pre_auth_token blocked on protected API (401)
✓ Test 3: Invalid TOTP rejected (400)
✓ Test 4: Valid TOTP accepted → scoped JWT issued
✓ Test 5: 100% SBI complaints returned — 0 data leakage to other banks
✓ Test 6: RBI Admin sees all 6 banks nationwide
✓ Test 7: Employee Directory Isolation — 100% of listed staff belong strictly to SBI (RBI sees all 13 staff across banks)
```

---

### 3. PII Document Masking (Client-Side, pre-HTTP)

| File | Purpose |
|------|---------|
| `frontend/src/utils/piiMasker.js` | Strips Aadhaar (12-digit), PAN (10-char), 16-digit card numbers from `description` and `reference_id` before `axios.post` |
| `frontend/src/pages/SubmitComplaint.jsx` | Calls `maskPII()` + `sanitizeImageCanvas()` before transmitting form data |

---

### 4. Production Docker Stack

| File | Description |
|------|-------------|
| `Dockerfile` | Backend: multi-stage Python 3.12-slim, unprivileged `appuser`, 4 Uvicorn workers |
| `Dockerfile.frontend` | Frontend: multi-stage Node 20 → Nginx 1.27-alpine |
| `docker-compose.yml` | 5 services: `db` (PostgreSQL 16), `redis` (7-alpine), `backend`, `frontend`, `nginx` with isolated `backend_net` (internal) + `proxy_net` |
| `nginx/nginx.conf` | TLS 1.3-only, rate-limit zones (login: 10 req/min, MFA: 5 req/min, API: 100 req/min), HSTS, CSP, X-Frame-Options: DENY |
| `nginx/frontend.conf` | SPA fallback `try_files`, gzip, 1-year asset caching |
| `nginx/ssl/generate-dev-certs.sh` | Self-signed cert generator for local dev |
| `.env.example` | Template — copy to `.env` and fill in secrets |
| `.gitignore` | Excludes `.env`, `*.db`, `*.pkl`, `*.key`, `node_modules/` |
| `requirements.txt` | Pinned production Python dependencies |

---

## 🚀 How to Run (Development)

```bash
# 1. Clone & setup backend
cd Python_codes
python seed_bank_admins.py        # seeds RBI + bank sub-admins
uvicorn main:app --reload --port 8000

# 2. Frontend dev server
cd frontend
npm install
npm run dev                        # runs on http://localhost:5173
```

## 🐳 How to Run (Docker Production)

```bash
# 1. Generate dev TLS certs (first time only)
bash nginx/ssl/generate-dev-certs.sh

# 2. Copy and fill in .env
cp .env.example .env               # → fill POSTGRES_PASSWORD, SECRET_KEY, REDIS_PASSWORD

# 3. Build + Start entire stack
docker compose up --build -d

# 4. Check health
docker compose ps
docker compose logs -f backend

# 5. Access
#   Frontend:  https://localhost/
#   API docs:  https://localhost/api/docs
```

---

## 🔐 Security Architecture Summary

```
Browser (HTTPS TLS 1.3)
      │
      ▼
  Nginx Gateway
  ├─ Rate Limiter (login: 10/min, MFA: 5/min, API: 100/min)
  ├─ HSTS + CSP + X-Frame-Options: DENY
  ├─ /api/auth/mfa/* → strictest zone
  └─ Reverse Proxy → FastAPI
         │
         ▼
  FastAPI (backend_net — internal, NOT internet-exposed)
  ├─ JWT: mfa_pending scope → blocked on all admin APIs
  ├─ TOTP: RFC 6238 (pyotp), ±30s clock drift tolerated
  ├─ Backup codes: SHA-256 hashed, single-use
  └─ Tenant guard: bank_admin → query filtered by company_id
         │
         ▼
  PostgreSQL (backend_net internal only)
  Redis     (backend_net internal only)
```

---

## 📁 File Structure

```
Mini_project/
├── Python_codes/          ← FastAPI backend
│   ├── main.py            ← Core API (MFA + multi-tenancy endpoints)
│   ├── create_db.py       ← SQLAlchemy models (mfa_secret, company_id added)
│   ├── seed_bank_admins.py
│   ├── test_mfa_and_multitenancy.py   ← 6/6 PASSING
│   └── requirements.txt
├── frontend/              ← React (Vite)
│   ├── src/pages/Login.jsx            ← 2FA card UI complete
│   ├── src/pages/AdminDashboard.jsx   ← Tenant banner + locked filter
│   └── src/utils/piiMasker.js
├── nginx/
│   ├── nginx.conf         ← Reverse proxy, TLS 1.3, rate-limiting
│   ├── frontend.conf      ← SPA routing, caching
│   └── ssl/
│       └── generate-dev-certs.sh
├── Dockerfile             ← Backend multi-stage
├── Dockerfile.frontend    ← Frontend multi-stage
├── docker-compose.yml     ← Full 5-service stack
├── .env.example           ← Secrets template
├── .gitignore
└── requirements.txt
```
