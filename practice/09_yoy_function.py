import csv

with open("data/redfin_market_tracker_filtered.csv") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

def get_date(row):
    return row["period_start"]

def yoy_change(rows, zip_code):
    zip_rows = []

    for row in rows:
        row_zip = row["zip_code"]
        if row_zip == zip_code:
            zip_rows.append(row)

    zip_rows.sort(key=get_date)

    newest_row = zip_rows[-1]
    year_ago_row = zip_rows[-13]

    newest_price = float(newest_row["median_sale_price"])
    year_ago_price = float(year_ago_row["median_sale_price"])
    change = (newest_price - year_ago_price) / year_ago_price * 100

    return change
oviedo = yoy_change(rows, "32765")
print(f"Oviedo: {oviedo:.1f}%")

lake_nona = yoy_change(rows, "32827")
print(f"Lake Nona: {lake_nona:.1f}%")
# print(yoy_change(rows, "32765"))