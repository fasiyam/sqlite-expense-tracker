import sqlite3
from pathlib import Path
from database import create_db
from add_expenses import add_expense
from search_expenses import list_all_expenses, search_entry
from update_expenses import update_expenes
from show_results import show_result
from delete_expenses import delete_entry
from export_to_csv import export_sqlite3_csv

db_path = Path("./expenses.db")
needs_db = not db_path.exists() or db_path.stat().st_size == 0

con = sqlite3.connect(db_path)
table_name = "expenses"

if needs_db:
    create_db(con, table_name)

def main():
    print("Welcome to terminal expense tracker")

    while True:
        print("""Here are your options
    1. Add expenses
    2. Search expenses
    3. Update expenses
    4. Delete expenses     
    5. Export to CSV
    6. Exit
    """)

        choice = int(input(">> "))

        if choice == 6:
            con.close()
            break
        elif choice == 1:
            add_expense(con)
        elif choice == 2:
            print("""
Here are your search options
1. List all expenses
2. Search using keywords
            """)

            search_choice = int(input(">> "))

            if search_choice == 1:
                result = list_all_expenses(con)

                for row in result:
                    print(row)

            elif search_choice == 2:
                search_text = input("Enter keyword >> ")
                search_result = search_entry(con, search_text)   

                show_result(search_result)

        elif choice == 3:
            search_text = input("Enter keyword >> ")
            result = search_entry(con, search_text)

            show_result(result)

            entry_id = int(input("Enter the ID of entry you want to modify >> ").strip())


            amount = input("Enter new amount (Press enter to skip) >> ")

            new_amount = None

            if amount == "":
                new_amount = None
            else:
                new_amount = int(amount)

            
            category = input("Enter new category (Press enter to skip) >> ")
            new_category = category if category else None
            
            item = input("Enter new item (Press enter to skip) >> ")
            new_item = item if item else None

            update_expenes(con, new_amount, new_category, new_item, entry_id)

        elif choice == 4:
            text = input("First find the entry you want to delete (enter keyword) >> ")
            search_result = search_entry(con, text)

            show_result(search_result)

            delete_choice = int(input("Enter entry ID to delete >> "))

            if len(search_result) != 0:
                delete_entry(con, delete_choice)
            else:
                print("No matching entry found")

        elif choice == 5:
            export_sqlite3_csv(con, db_path)

        else:
            print("Invalid input!!")
            



if __name__ == "__main__":
    main()

