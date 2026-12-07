import sqlite3
from pathlib import Path
from search_expenes import search_expense_entry

db_path = Path("./expenses.db")
search_text = "dinner"

con = sqlite3.connect(db_path)

def update_expenes(text, con, db_path, new_amount=None, new_category=None, new_item=None):
    search_expense_entry(text)

    entry_id = int(input("Enter the exact entry id >> "))

    cursor = con.cursor()
    cursor.execute("""
        UPDATE expenses
        SET amount = COALESCE(?, amount), category = COALESCE(?, category), 
        item = COALESCE(?, item)
        WHERE id = ?
    """,
        (new_amount, new_category, new_item, entry_id)
    )

    con.commit()

