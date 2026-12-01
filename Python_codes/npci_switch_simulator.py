"""
npci_switch_simulator.py - Realistic NPCI & CBS Clearing Switch Simulator
Simulates retail payment switch reconciliation (UPI, IMPS, ATM, NACH)
per RBI DPSS Harmonisation of TAT circular guidelines.
"""
import hashlib
from datetime import datetime

SWITCH_CODES = {
    "00": {"desc": "Approved or completed successfully", "reversal": False},
    "U69": {"desc": "Remitter CBS debited; Beneficiary timeout (Decline)", "reversal": True},
    "91": {"desc": "Switch inoperative / destination bank unreachable", "reversal": True},
    "U16": {"desc": "Risk Decline / velocity limit exceeded", "reversal": False},
    "12": {"desc": "Invalid transaction / mismatched routing code", "reversal": False}
}

def query_npci_switch(reference_id: str, service_type: str, amount: float = 0.0) -> dict:
    """Simulates ISO 8583 NPCI switch query for a transaction reference."""
    ref_clean = (reference_id or "TXN998877").strip()
    h = int(hashlib.md5(ref_clean.encode()).hexdigest()[:6], 16)
    
    # Deterministic switch response based on hash
    code_keys = ["U69", "00", "91", "U69", "00"]
    code = code_keys[h % len(code_keys)]
    meta = SWITCH_CODES[code]
    
    rrn = f"4{str(h).zfill(11)[:11]}"
    rev_ref = f"REV-{rrn}" if meta["reversal"] else None
    
    return {
        "switch_name": "NPCI Central Switch (Unified Settlement Gateway)",
        "protocol": "ISO 8583 / UPI 2.0 XML",
        "rrn": rrn,
        "response_code": f"NPCI-{code}",
        "response_description": meta["desc"],
        "reversal_initiated": meta["reversal"],
        "reversal_reference": rev_ref,
        "remitter_cbs_status": "DEBITED",
        "beneficiary_cbs_status": "CREDITED" if code == "00" else "TIMEOUT_FAILED",
        "clearing_timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        "statutory_tat": "T+1 Business Day per RBI/2019-20/67",
        "compensation_applicable": meta["reversal"]
    }
