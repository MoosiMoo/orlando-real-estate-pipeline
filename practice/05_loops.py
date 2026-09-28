prices = [615000, 890000, 470000, 385000]

for home_price in prices:
    print(f"${home_price:,}")
    if home_price >= 500000:
        print("Above $500k")
  