import csv
import sqlite3
from config import REDFIN_CSV, DATABASE

def run():
    with open(REDFIN_CSV) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    conn = sqlite3.connect(DATABASE)
    conn.execute("DROP TABLE IF EXISTS redfin")
    conn.execute("CREATE TABLE redfin (zip_code TEXT, period_start TEXT, median_sale_price REAL, active_inventory REAL, homes_sold REAL, sale_to_list_ratio REAL, days_on_market REAL)")
    for row in rows:
        zip_code = row["zip_code"]
        period_start = row["period_start"]
        median = row["median_sale_price"]
        active = row["active_inventory"]
        sold = row["homes_sold"]
        sale_to_list_ratio = row["sale_to_list_ratio"]
        days_on_market = row["days_on_market"]
        conn.execute("INSERT INTO redfin VALUES (?, ?, ?, ?, ?, ?, ?)", (zip_code, period_start, median, active, sold, sale_to_list_ratio, days_on_market))

    conn.commit()
    count = conn.execute("SELECT COUNT(*) FROM redfin").fetchone()
    print(count[0])

    conn.close()

if __name__ == "__main__":
    run()