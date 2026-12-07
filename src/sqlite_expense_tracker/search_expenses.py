import sqlite3
from pathlib import Path

db_path = Path("./expenses.db")
search_text = "dinn"


def list_all_expenses():
    with sqlite3.connect(db_path) as con:
        cursor = con.cursor()
        cursor.execute("SELECT * FROM expenses")
        rows = cursor.fetchall()

        for row in rows:
            print(row)

def search_entry(text):
    with sqlite3.connect(db_path) as con:
        cursor = con.cursor()
        cursor.execute("SELECT * FROM expenses WHERE amount LIKE :term OR category LIKE :term OR item LIKE :term", {"term": f"%{text}%"})
        rows = cursor.fetchall()

        # for row in rows:
        #     print(row)

        return rows
