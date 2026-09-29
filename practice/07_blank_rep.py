listings = [
    {"zip_code": 32828, "beds": 4, "list_price": 525000},
    {"zip_code" : 32801, "beds" : 2, "list_price": 410000},
    {"zip_code" : 32837, "beds" : 4 , "list_price":449000},
]

for listing in listings:
    zip_code = listing["zip_code"]
    beds = listing["beds"]
    list_price = listing["list_price"]
    print(f"{zip_code}:, {beds}, ${list_price:,}")
    if beds >= 4:
        print("Family size")