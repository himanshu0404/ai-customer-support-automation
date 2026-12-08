import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "leads.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, email TEXT NOT NULL,
            company TEXT, requirement TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

def save_lead(name: str, email: str, company: str = "", requirement: str = "") -> int:
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(
            "INSERT INTO leads(name,email,company,requirement) VALUES(?,?,?,?)",
            (name, email, company, requirement),
        )
        return int(cur.lastrowid)

def list_leads():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute("SELECT * FROM leads ORDER BY id DESC")]
