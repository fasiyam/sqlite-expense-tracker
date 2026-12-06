import sqlite3
from pathlib import Path

table_name = "expenses"
db_path = Path('./expenses.db')

con = sqlite3.connect(db_path)

try:
    with con:
        con.execute(f"""CREATE TABLE IF NOT EXISTS {table_name} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount INTEGER NO NULL,
            category TEXT NO NULL,
            item TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")

        cursor = con.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ? LIMIT 1", (table_name,)
        )
        exists = cursor.fetchone() is not None
        if exists:
            print(f"Database '{table_name}' already exists")
finally:
    con.close()

