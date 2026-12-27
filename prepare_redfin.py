import csv
from config import ZIP_CODES, REDFIN_DOWNLOAD, REDFIN_CSV

def run():
    with open(REDFIN_DOWNLOAD) as file:
        reader = csv.DictReader(file)
        raw_rows = list(reader)

    clean_rows = []
    for row in raw_rows:
        zip_code = row["REGION NAME"]
        if zip_code in ZIP_CODES:
            clean_row = {
                "zip_code": zip_code,
                "period_start": row["PERIOD BEGIN"],
                "median_sale_price": row["MEDIAN SALE PRICE NSA ($)"],
                "active_inventory": row["INVENTORY"],
                "homes_sold": row["HOMES SOLD"],
                "sale_to_list_ratio": float(row["AVERAGE SALE TO LIST RATIO (%)"]) / 100,
                "days_on_market": row["MEDIAN DAYS ON MARKET (DAYS)"],
            }
            clean_rows.append(clean_row)

    columns = ["zip_code", "period_start", "median_sale_price",
               "active_inventory", "homes_sold", "sale_to_list_ratio", "days_on_market"]

    with open(REDFIN_CSV, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(clean_rows)

    print(f"Prepared {len(clean_rows)} rows from {len(raw_rows)} in the download")

if __name__ == "__main__":
    run()