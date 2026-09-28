neighborhoods = [
    {"name": "Oviedo", "county": "Seminole", "days_on_market": 34},
    {"name": "Lake Nona", "county": "Orange", "days_on_market": 21},
    {"name": "Kissimme", "county": "Osceola", "days_on_market": 45},]

for neighborhood in neighborhoods:
    name = neighborhood["name"]
    county = neighborhood["county"]
    days_on_market = neighborhood["days_on_market"]
    print(f"{name} ({county}): {days_on_market}")
    if days_on_market >= 45:
        print("Slow Market")