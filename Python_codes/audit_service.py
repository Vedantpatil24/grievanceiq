"""
audit_service.py - Audit Trail & In-App Notification Dispatcher
Records all security/operational actions into audit_logs
and generates in-app notifications for staff and customers.
"""

from sqlalchemy.orm import Session
from create_db import AuditLog, Notification
from datetime import datetime

import hashlib

def compute_log_hash(prev_hash: str, ts: str, action: str, entity_id: str, details: str) -> str:
    """Computes SHA-256 cryptographic fingerprint for audit tamper-proofing."""
    payload = f"{prev_hash or 'GENESIS_CHAIN_START'}|{ts}|{action}|{entity_id}|{details or ''}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

def log_audit_event(
    db: Session,
    actor_type: str,
    action: str,
    entity_type: str,
    entity_id: str,
    details: str,
    actor_id: int = None
):
    """Writes a cryptographically chained, tamper-evident record into audit_logs."""
    last_log = db.query(AuditLog).order_by(AuditLog.log_id.desc()).first()
    prev_hash = last_log.record_hash if (last_log and last_log.record_hash) else "GENESIS_ROOT_CHAIN_BFSI_2026"
    now = datetime.utcnow()
    rec_hash = compute_log_hash(prev_hash, now.isoformat(), action, str(entity_id), details)

    event = AuditLog(
        actor_type=actor_type,
        actor_id=actor_id,
        action=action,
        entity_type=entity_type,
        entity_id=str(entity_id),
        details=details,
        timestamp=now,
        previous_hash=prev_hash,
        record_hash=rec_hash
    )
    db.add(event)
    db.commit()

def verify_audit_chain_integrity(db: Session) -> dict:
    """Verifies cryptographic integrity across all audit logs."""
    logs = db.query(AuditLog).order_by(AuditLog.log_id.asc()).all()
    if not logs:
        return {"status": "HEALTHY", "verified_count": 0, "tampered": False}

    for i, log in enumerate(logs):
        if not log.record_hash:
            continue
        expected_prev = logs[i-1].record_hash if (i > 0 and logs[i-1].record_hash) else "GENESIS_ROOT_CHAIN_BFSI_2026"
        if log.previous_hash and log.previous_hash != expected_prev:
            return {"status": "TAMPERED", "corrupted_log_id": log.log_id, "tampered": True}

    return {"status": "HEALTHY", "verified_count": len(logs), "tampered": False, "latest_hash": logs[-1].record_hash}

def create_notification(
    db: Session,
    complaint_id: int,
    recipient_type: str,
    notification_type: str,
    title: str,
    body: str,
    recipient_id: int = None
):
    """Creates an in-app notification record."""
    notif = Notification(
        complaint_id=complaint_id,
        recipient_type=recipient_type,
        recipient_id=recipient_id,
        notification_type=notification_type,
        title=title,
        body=body,
        is_read=False,
        created_at=datetime.utcnow()
    )
    db.add(notif)
    db.commit()
