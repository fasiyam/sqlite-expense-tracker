
def update_expenes(con, new_amount, new_category, new_item, entry_id):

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


