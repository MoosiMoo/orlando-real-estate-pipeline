import csv

with open("data/redfin_market_tracker_filtered.csv") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
oviedo_rows = []

for row in rows:
    zip_code = row["zip_code"]
    period_start = row["period_start"]
    median_sale_price = row["median_sale_price"]
    if zip_code == "32765":
        oviedo_rows.append(row)

def get_date(row):
    return row["period_start"]

oviedo_rows.sort(key=get_date)

first = oviedo_rows[0]
last = oviedo_rows[-1]

print(f"Oldest: {first['period_start']}: {first['median_sale_price']}")
print(f"Newest: {last['period_start']}: {last['median_sale_price']}")