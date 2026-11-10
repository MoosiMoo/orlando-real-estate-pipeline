import csv
import sqlite3
from config import REDFIN_CSV, DATABASE

with open(REDFIN_CSV) as file:
    reader = csv.DictReader(file)
    rows = list(reader)

conn = sqlite3.connect(DATABASE)
conn.execute("CREATE TABLE IF NOT EXISTS redfin (zip_code TEXT, period_start TEXT, median_sale_price REAL)")
conn.execute("DELETE FROM redfin")
for row in rows:
    zip_code = row["zip_code"]
    period_start = row["period_start"]
    median = row["median_sale_price"]
    conn.execute("INSERT INTO redfin VALUES (?, ?, ?)", (zip_code, period_start, median))

conn.commit()
count = conn.execute("SELECT COUNT(*) FROM redfin").fetchone()
print(count[0])

conn.close()