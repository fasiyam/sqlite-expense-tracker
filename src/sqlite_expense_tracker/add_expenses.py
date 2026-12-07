
def store_data_to_db(con, expense: tuple):
    cursor = con.cursor()

    cursor.execute("INSERT INTO expenses (amount, category, item) VALUES (?, ?, ?)", expense)
    con.commit()


def add_expense(con):
    while True:
        amount = int(input("Enter amount > "))
        category = input("Enter category > ")
        item = input("Enter item name > ")

        result = (amount, category, item)

        store_data_to_db(con, result)

        choice = input("Want to add more entry (y/n) >> ")
        if choice not in ('y', "yes"):
            break

