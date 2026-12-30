import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("streetlight.db")

def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                location TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                department TEXT NOT NULL,
                recommended_action TEXT NOT NULL,
                acknowledgement TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Open',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def add_report(name, location, description, category, priority, department, action, acknowledgement):
    with connect() as con:
        cur = con.execute("""
            INSERT INTO reports
            (name, location, description, category, priority, department, recommended_action, acknowledgement)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, location, description, category, priority, department, action, acknowledgement))
        return cur.lastrowid

def get_reports():
    with connect() as con:
        rows = con.execute("SELECT * FROM reports ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]

def get_report(report_id):
    with connect() as con:
        row = con.execute("SELECT * FROM reports WHERE id = ?", (report_id,)).fetchone()
        return dict(row) if row else None

def update_status(report_id, status):
    with connect() as con:
        con.execute("UPDATE reports SET status = ? WHERE id = ?", (status, report_id))
