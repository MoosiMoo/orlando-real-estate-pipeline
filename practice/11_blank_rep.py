sales = [
    {"zip_code": "32765", "price": 450000},
    {"zip_code": "32827", "price": 715000},
    {"zip_code": "32765", "price": 510000},
    {"zip_code": "32801", "price": 399500},
    {"zip_code": "32765", "price": 475000},
]
def count_sales(sales, zip_code):
    matches = []

    for sale in sales:
        row_zip = sale["zip_code"]
        if row_zip == zip_code:
            matches.append(sale)
    return len(matches)    

for zip_code in ["32765", "32827", "32801"]:
    count = count_sales(sales, zip_code)
    print(f"{zip_code}: {count} sales")