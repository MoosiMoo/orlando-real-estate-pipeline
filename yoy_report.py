import sqlite3
from config import ZIP_CODES, DATABASE

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row
rows = conn.execute("SELECT * FROM redfin").fetchall()
conn.close()

def get_date(row):
    return row["period_start"]

def get_zip_rows(rows, zip_code):
    zip_rows = []

    for row in rows:
        row_zip = row["zip_code"]
        if row_zip == zip_code:
            zip_rows.append(row)

    zip_rows.sort(key=get_date)
    return zip_rows

def yoy_change(rows, zip_code):
    zip_rows = get_zip_rows(rows, zip_code)
    newest_row = zip_rows[-1]
    year_ago_row = zip_rows[-13]

    newest_price = float(newest_row["median_sale_price"])
    year_ago_price = float(year_ago_row["median_sale_price"])
    change = (newest_price - year_ago_price) / year_ago_price * 100
    return change

def months_of_supply(rows, zip_code):
    zip_rows = get_zip_rows(rows, zip_code)
    newest_row = zip_rows[-1]
    inventory = float(newest_row["active_inventory"])
    sold = float(newest_row["homes_sold"])
    return inventory/ (sold/3)

def sale_to_list(rows, zip_code):
    zip_rows = get_zip_rows(rows, zip_code)
    newest_row = zip_rows[-1]
    ratio = float(newest_row["sale_to_list_ratio"])
    return ratio * 100

for zip_code in ZIP_CODES:
    change = yoy_change(rows, zip_code)
    supply = months_of_supply(rows, zip_code)
    stl = sale_to_list(rows, zip_code)
    print(f"{zip_code}: {change:.1f}%  |  {supply:.1f} months supply | {stl:.1f} % sale-to-list")