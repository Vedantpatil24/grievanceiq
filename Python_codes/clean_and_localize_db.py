"""
clean_and_localize_db.py - Sanitizes remaining US entities in grievanceiq.db with Indian BFSI standards.
"""
import sqlite3, re, os

DB_PATH = os.path.join(os.path.dirname(__file__), "grievanceiq.db")
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

REPLACEMENTS = [
    (r'(?i)\bJPMorgan\s+Chase\b|\bChase\s+Bank\b|\bChase\b', 'State Bank of India (SBI)'),
    (r'(?i)\bWells\s+Fargo\b', 'HDFC Bank'),
    (r'(?i)\bBank\s+of\s+America\b|\bBofA\b', 'Axis Bank'),
    (r'(?i)\bCitibank\b|\bCiti\b', 'ICICI Bank'),
    (r'(?i)\bCapital\s+One\b', 'Punjab National Bank (PNB)'),
    (r'(?i)\bU\.?S\.?\s+Bank\b', 'Bank of Baroda'),
    (r'(?i)\bDiscover(?:\s+Bank|\s+Card)?\b', 'HDFC Bank Cards'),
    (r'(?i)\bConsumer\s+Financial\s+Protection\s+Bureau\b|\bCFPB\b', 'Reserve Bank of India (RBI Ombudsman)'),
    (r'(?i)\bDodd-Frank\s*(?:Act)?\b', 'Banking Regulation Act, 1949'),
    (r'(?i)\bSocial\s+Security\s*(?:Number|No\.?)?\b|\bSSN\b', 'Aadhaar / PAN'),
    (r'(?i)\bFICO\s*(?:score)?\b', 'CIBIL score'),
    (r'(?i)\bEquifax\b', 'CIBIL / Equifax India'),
    (r'(?i)\bTransUnion\b', 'TransUnion CIBIL'),
    (r'(?i)\bExperian\b', 'Experian India'),
    (r'(?i)\bZelle\b|\bVenmo\b|\bCash\s*App\b', 'UPI (Google Pay / PhonePe)'),
    (r'(?i)\bwire\s+transfer\b', 'NEFT / RTGS transfer'),
    (r'(?i)\bchecking\s+account\b', 'savings bank account'),
    (r'(?i)\boverdraft\s+fee\b', 'minimum balance penalty'),
    (r'\$(\d+(?:,\d{3})*(?:\.\d{2})?)', r'₹\1'),
    (r'(?i)\bUSD\b|\bdollars?\b', 'INR'),
    (r'(?i)\bescrow(?:\s+account)?\b', 'linked loan account'),
    (r'(?i)\bpayday\s+loan\b', 'instant micro-personal loan'),
    (r'(?i)\bNelnet\b|\bSallie\s+Mae\b|\bNavient\b', 'Vidya Lakshmi Education Portal'),
    (r'(?i)\bsyncb\b|\bSynchrony(?:\s+Bank)?\b', 'Bajaj Finance'),
    (r'(?i)\bFDIC\b', 'DICGC (RBI)'),
    (r'\bIRS\b', 'Income Tax Department'),
    (r'(?i)\b401\(?k\)?\b', 'EPF / PPF account'),
    (r'(?i)\bMedicaid\b|\bMedicare\b', 'Ayushman Bharat PM-JAY'),
    (r'(?i)\bforeclosure\b', 'SARFAESI recovery action'),
    (r'(?i)\bstudent\s+loans?\b', 'education loan'),
    (r'(?i)\bbankruptcy\b', 'NCLT insolvency proceeding'),
    (r'(?i)\bzip\s*code\b', 'PIN code'),
    (r'(?i)\bCalifornia\b', 'Maharashtra'),
    (r'(?i)\bNew\s+York\b', 'Delhi NCR'),
    (r'(?i)\bTexas\b', 'Karnataka'),
    (r'(?i)\bFlorida\b', 'Gujarat'),
    (r'(?i)\bChicago\b', 'Mumbai'),
    (r'(?i)\bLos\s+Angeles\b', 'Bengaluru'),
    (r'(?i)\bHouston\b', 'Hyderabad'),
    (r'(?i)\bDallas\b', 'Chennai'),
    (r'(?i)\bSan\s+Francisco\b', 'Pune')
]

c.execute("SELECT complaint_id, description, raw_text FROM complaints;")
rows = c.fetchall()
modified = 0

for cid, desc, raw in rows:
    nd, nr = desc or "", raw or ""
    ch = False
    for pat, rep in REPLACEMENTS:
        if re.search(pat, nd):
            nd = re.sub(pat, rep, nd)
            ch = True
        if re.search(pat, nr):
            nr = re.sub(pat, rep, nr)
            ch = True
    if ch:
        c.execute("UPDATE complaints SET description = ?, raw_text = ? WHERE complaint_id = ?", (nd, nr, cid))
        modified += 1

conn.commit()
print(f"Sanitization complete: {modified} records updated.")
conn.close()
