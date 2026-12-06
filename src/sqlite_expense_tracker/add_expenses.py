import sqlite3
from pathlib import Path

db_path = Path("./expenses.db")


def store_data_to_db(conn: sqlite3.Connection, expense: tuple):
    with sqlite3.connect(db_path) as con:
        cursor = con.cursor()

        cursor.execute("INSERT INTO expenses (amount, category, item) VALUES (?, ?, ?)", expense)
        con.commit()


with sqlite3.connect(db_path) as con:
    while True:
        amount = int(input("Enter amount > "))
        category = input("Enter category > ")
        item = input("Enter item name > ")

        result = (amount, category, item)

        store_data_to_db(con, result)

        choice = input("Want to add more entry (y/n) >> ")
        if choice not in ('y', "yes"):
            break

