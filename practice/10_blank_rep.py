sales = [
    {"zip_code": "32765", "price": 450000},
    {"zip_code": "32827", "price": 715000},
    {"zip_code": "32765", "price": 510000},
    {"zip_code": "32801", "price": 399500},
    {"zip_code": "32765", "price": 475000},
]

oviedo_sales = []


for sale in sales:
    row_zip = sale["zip_code"]
    if row_zip == "32765":
        oviedo_sales.append(sale)
print(len(oviedo_sales))