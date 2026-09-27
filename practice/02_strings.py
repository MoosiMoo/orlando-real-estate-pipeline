zip_code = "32820"
city = "Orlando"
median_price = 450000
sqft = 2800
price_per_sqft = median_price / sqft

print(zip_code + " " + city)
print(f"{zip_code} {city}: $ {price_per_sqft:.2f} per sq ft")
print(f"Median price in {zip_code}: ${median_price:,} ")
print(price_per_sqft)