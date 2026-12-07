
def list_all_expenses(con):
    cursor = con.cursor()
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    return rows

def search_entry(con, text):
    cursor = con.cursor()
    cursor.execute("SELECT * FROM expenses WHERE amount LIKE :term OR category LIKE :term OR item LIKE :term", {"term": f"%{text}%"})
    rows = cursor.fetchall()

    return rows
