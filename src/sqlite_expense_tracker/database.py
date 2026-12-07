

def create_db(con, table_name):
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
                print(f"Database '{table_name} table' already exists")
    finally:
        con.close()

