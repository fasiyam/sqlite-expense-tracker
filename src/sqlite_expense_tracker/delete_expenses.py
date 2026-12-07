import sqlite3
from pathlib import Path
from search_expenses import search_entry

db_path = Path("./expenses.db")
con = sqlite3.connect(db_path)

search_text = "lunch"

def delete_entry(text, con):
    search_result = search_entry(text)


    if len(search_result) != 0:

        for row in search_result:
            print(row)

        entry_id = int(input("Enter id to delete the entry >> "))

        cursor = con.cursor()
        cursor.execute("""
            DELETE FROM expenses
            WHERE id=?
        """, (entry_id,))

        con.commit()

        print("Entry successfully deleted")
    else:
        print("No match found. So nothing can be deleted")


delete_entry(search_text, con)
