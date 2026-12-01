"""
smart_assigner.py - Smart Agent & Department Assignment Engine
Routes escalated grievances to the optimal active officer in the matching
banking department based on current workload.
"""

from sqlalchemy.orm import Session
from sqlalchemy import func
from create_db import User, Complaint, AssignmentHistory
from datetime import datetime

def assign_optimal_officer(
    db: Session,
    complaint: Complaint,
    reason: str = "Automated Department Routing upon Escalation",
    assigned_by_id: int = None
) -> User:
    """
    Finds active officers in complaint.department_id and assigns the one
    with the fewest open/in-progress tickets (workload balancing).
    """
    # 1. Query candidate officers with Bank-specific isolation
    query = db.query(User).filter(
        User.is_active == True,
        User.role.in_(["officer", "staff", "admin"])
    )
    if complaint.company_id:
        bank_matches = query.filter(User.company_id == complaint.company_id).all()
        if bank_matches:
            query = query.filter(User.company_id == complaint.company_id)

    if complaint.department_id:
        candidates = query.filter(User.department_id == complaint.department_id).all() or query.all()
    else:
        candidates = query.all()

    if not candidates:
        return None

    # 2. Workload balancing: Single-pass group_by instead of N+1 loop queries
    workloads = dict(
        db.query(Complaint.current_assigned_officer_id, func.count(Complaint.complaint_id))
        .filter(
            Complaint.current_assigned_officer_id.in_([o.user_id for o in candidates]),
            Complaint.status.in_(["open", "in_progress", "escalated", "reopened"])
        )
        .group_by(Complaint.current_assigned_officer_id).all()
    )
    best_officer = min(candidates, key=lambda o: workloads.get(o.user_id, 0))

    # 3. Apply assignment
    prev_officer_id = complaint.current_assigned_officer_id
    complaint.current_assigned_officer_id = best_officer.user_id

    # 4. Log in AssignmentHistory
    now = datetime.utcnow()
    # Close previous assignment if exists
    if prev_officer_id and prev_officer_id != best_officer.user_id:
        last_assignment = db.query(AssignmentHistory).filter(
            AssignmentHistory.complaint_id == complaint.complaint_id,
            AssignmentHistory.officer_id == prev_officer_id,
            AssignmentHistory.unassigned_at == None
        ).first()
        if last_assignment:
            last_assignment.unassigned_at = now

    new_hist = AssignmentHistory(
        complaint_id=complaint.complaint_id,
        officer_id=best_officer.user_id,
        assigned_at=now,
        reason=reason,
        assigned_by=assigned_by_id
    )
    db.add(new_hist)
    db.commit()

    return best_officer
