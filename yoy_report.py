import sqlite3
from config import ZIP_CODES, ZIP_NAMES, DATABASE
from scoring import min_max_score
from scoring import min_max_score, temperature_label, supply_label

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

def days_on_market(rows, zip_code):
    zip_rows = get_zip_rows(rows, zip_code)
    newest_row = zip_rows[-1]
    return float(newest_row["days_on_market"])

def run():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM redfin").fetchall()
    latest = conn.execute("SELECT MAX(period_start) FROM redfin").fetchone()[0]
    print(f"Orlando market report, data through {latest}")
    print()
    conn.execute("DROP TABLE IF EXISTS scores")
    conn.execute("CREATE TABLE scores (zip_code TEXT, yoy_change REAL, months_supply REAL, sale_to_list REAL, temperature REAL, label TEXT, as_of TEXT, market_type TEXT, neighborhood TEXT, days_on_market)")
    
    yoy_values = []
    for zip_code in ZIP_CODES:
        yoy_values.append(yoy_change(rows, zip_code))

    yoy_low = min(yoy_values)
    yoy_high = max(yoy_values)

    supply_values = []
    for zip_code in ZIP_CODES:
        supply_values.append(months_of_supply(rows,zip_code))

    supply_low  = min(supply_values)
    supply_high = max(supply_values)

    stl_values = []
    for zip_code in ZIP_CODES:
        stl_values.append(sale_to_list(rows,zip_code))

    stl_low = min(stl_values)
    stl_high = max(stl_values)

    dom_values = []
    for zip_code in ZIP_CODES:
        dom_values.append(days_on_market(rows, zip_code))

    dom_low = min(dom_values)
    dom_high = max(dom_values)

    for zip_code in ZIP_CODES:
        change = yoy_change(rows, zip_code)
        supply = months_of_supply(rows, zip_code)
        stl = sale_to_list(rows, zip_code)
        yoy_score = min_max_score(change, yoy_low, yoy_high)
        supply_score = 100 - min_max_score(supply, supply_low, supply_high)
        stl_score = min_max_score(stl, stl_low, stl_high)
        dom = days_on_market(rows, zip_code)
        dom_score = 100 - min_max_score(dom, dom_low, dom_high)
        temperature = (yoy_score + supply_score + stl_score + dom_score) / 4
        label = temperature_label(temperature)
        market_type = supply_label(supply)
        neighborhood = ZIP_NAMES[zip_code]        

        print(f"{zip_code} {neighborhood}: {change:.1f}%  |  {supply:.1f} months supply | {stl:.1f} % sale-to-list | {dom:.0f} days on market |  YoY score {yoy_score:.0f} | Supply score {supply_score:.0f} | STL score {stl_score:.0f} | Temp {temperature:.0f} {label} | {market_type}")
        conn.execute("INSERT INTO scores (zip_code, yoy_change, months_supply, sale_to_list, temperature, label, as_of, market_type, neighborhood, days_on_market) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (zip_code, change, supply, stl, temperature, label, latest, market_type, neighborhood, dom))
    conn.commit()
    conn.close()
if __name__ == "__main__":
    run()