"""
indian_nlp_extractor.py - Multilingual & Hinglish Entity Extractor for Indian BFSI Grievances.
Extracts transaction amounts, 12-digit UTR/RRN, failure semantics, and urgency from vernacular text.
"""
import re

PATTERNS = {
    "UPI": [r'(?i)\bupi\b', r'(?i)\bgpay\b', r'(?i)\bphonepe\b', r'(?i)\bpaytm\b', r'(?i)\bpaise\s+kat\b', r'(?i)\bqr\s*code\b'],
    "ATM": [r'(?i)\batm\b', r'(?i)\bcash\s+nahi\s+nikla\b', r'(?i)\bnot\s+dispensed\b', r'(?i)\bmachine\b'],
    "CREDIT_CARD": [r'(?i)\bcredit\s*card\b', r'(?i)\bcard\s*block\b', r'(?i)\botp\s*fraud\b', r'(?i)\bunauthorized\b'],
    "LOAN": [r'(?i)\bloan\b', r'(?i)\bemi\b', r'(?i)\binterest\b', r'(?i)\bnoc\b', r'(?i)\bcibil\b', r'(?i)\bforeclosure\b']
}

def extract_indian_bfsi_entities(text: str) -> dict:
    """Extracts structured banking entities from raw English/Hinglish complaint text."""
    if not text:
        return {"service": "General Banking", "amount": None, "utr": None, "failure_mode": "INQUIRY"}

    # 1. Detect Service Type
    service = "General Banking"
    for s_name, pats in PATTERNS.items():
        if any(re.search(p, text) for p in pats):
            service = s_name
            break

    # 2. Extract Disputed Amount (e.g. ₹5,000, Rs. 2500, 10k, INR 450, or standalone after UPI/ATM/transfer)
    amt = None
    amt_match = re.search(r'(?:₹|rs\.?|inr)\s*([\d,]+(?:\.\d{2})?)', text, re.I)
    if amt_match:
        try:
            amt = float(amt_match.group(1).replace(',', ''))
        except ValueError:
            pass
    if amt is None:
        k_match = re.search(r'\b(\d+)\s*k\b', text, re.I)
        if k_match:
            amt = float(k_match.group(1)) * 1000.0
        else:
            num_match = re.search(r'(?:upi|atm|transfer|amount|se|ka)\s*(\d{3,7})\b', text, re.I)
            if num_match:
                amt = float(num_match.group(1))

    # 3. Extract 12-digit UTR or RRN
    utr = None
    utr_match = re.search(r'\b(\d{12})\b', text)
    if utr_match:
        utr = utr_match.group(1)

    # 4. Failure Mode Identification
    failure = "STANDARD_DISPUTE"
    if re.search(r'(?i)kat\s+gaya|deducted|debited', text) and re.search(r'(?i)nahi\s+(?:mila|nikla)|failed|timeout', text):
        failure = "DEBITED_BUT_NOT_CREDITED"
    elif re.search(r'(?i)fraud|stolen|unauthorized|scam|dhokhadhadi', text):
        failure = "UNAUTHORIZED_TRANSACTION"

    return {
        "service": service,
        "extracted_amount": amt,
        "extracted_utr": utr,
        "failure_mode": failure,
        "is_hinglish": bool(re.search(r'(?i)\b(?:mera|meri|paise|nahi|gaya|mila|nikla|hua|karo)\b', text))
    }
