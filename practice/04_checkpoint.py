
homes = [
    {"zip_code": "32827", "price": 615000, "sqft": 2900},
    {"zip_code": "32789", "price": 890000, "sqft": 2400},
    {"zip_code": "32765", "price": 470000, "sqft": 2600},
    {"zip_code": "34747", "price": 385000, "sqft": 2100},
]

def price_per_sqft(price, sqft):
    return price / sqft

for home in homes:
    zip_code = home["zip_code"]
    price = home["price"]
    sqft = home["sqft"]
    sqft_price = price_per_sqft(price, sqft)
    if sqft_price >= 250:
        print("Above High") 
    print(f"{zip_code}: ${sqft_price:.2f} per sq ft.")
