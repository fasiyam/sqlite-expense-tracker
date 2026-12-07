import csv
from pathlib import Path

csv_path = Path("./expenses_export.csv")

needs_header = not csv_path.exists() or csv_path.stat().st_size == 0

def export_sqlite3_csv(con, path):
    cursor = con.cursor()
    cursor.execute("SELECT id, amount, category, item, created_at FROM expenses ORDER BY id")

    headers = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    with open(csv_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if needs_header:
            writer.writerow(headers)
        writer.writerows(rows)

    print("Export successfull...")
