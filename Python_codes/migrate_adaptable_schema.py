"""
migrate_adaptable_schema.py - Adds adaptable metadata and tamper-proof hash-chain columns
"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "grievanceiq.db")
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

def add_col(table, col_def):
    try:
        c.execute(f"ALTER TABLE {table} ADD COLUMN {col_def};")
        print(f"Added {col_def} to {table}")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e).lower():
            print(f"Column already exists: {col_def} in {table}")
        else:
            raise e

# 1. AuditLog hash chain columns
add_col("audit_logs", "previous_hash VARCHAR(64)")
add_col("audit_logs", "record_hash VARCHAR(64)")

# 2. Complaint adaptable columns
add_col("complaints", "metadata_payload TEXT")
add_col("complaints", "parent_complaint_id INTEGER")
add_col("complaints", "statutory_escalated_at DATETIME")
add_col("complaints", "statutory_compensation_amount FLOAT DEFAULT 0.0")

conn.commit()
conn.close()
print("Migration completed successfully.")
