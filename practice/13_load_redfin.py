import csv
import sqlite3

with open("data/redfin_market_tracker_filtered.csv") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

conn = sqlite3.connect("data/market.db")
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

oviedo = conn.execute("SELECT COUNT(*) FROM redfin WHERE zip_code = '32765'").fetchone()
print(oviedo[0])

newest = conn.execute("SELECT period_start, median_sale_price FROM redfin WHERE zip_code = '32765' ORDER BY period_start DESC LIMIT 1").fetchone()
print(newest)

year_ago = conn.execute("SELECT period_start, median_sale_price FROM redfin WHERE zip_code = '32765' ORDER BY period_start DESC LIMIT 1 OFFSET 12").fetchone()
print(year_ago)

change = (newest[1] - year_ago[1]) / year_ago[1] * 100
print(f"{change:.1f}%")

def yoy_change_sql(conn, zip_code):
    newest = conn.execute(
        "SELECT period_start, median_sale_price FROM redfin WHERE zip_code = ? ORDER BY period_start DESC LIMIT 1",
        (zip_code,),).fetchone()
    year_ago = conn.execute(
        "SELECT period_start, median_sale_price FROM redfin WHERE zip_code = ? ORDER BY period_start DESC LIMIT 1 OFFSET 12",
        (zip_code,), ).fetchone()
    return (newest[1] - year_ago[1]) / year_ago[1] * 100

for zip_code in ["32765", "32827", "32789"]:
    change = yoy_change_sql(conn, zip_code)
    print(f"{zip_code}: {change:.1f}%")

conn.close()