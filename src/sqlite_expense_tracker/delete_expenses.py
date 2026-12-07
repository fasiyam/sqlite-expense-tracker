
def delete_entry(con, entry_id):
    cursor = con.cursor()
    cursor.execute("""
        DELETE FROM expenses
        WHERE id=?
    """, (entry_id,))

    con.commit()

    print("Entry successfully deleted")


