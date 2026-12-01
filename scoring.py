

def min_max_score(value, low, high):
    
    return (value - low) / (high - low) * 100

def temperature_label(temperature):
    if temperature >= 75:
        return "Hot"
    elif temperature >= 50:
        return "Warm"
    elif temperature >= 25:
        return "Cool"
    else:
        return "Cold"

def supply_label(months):
    if months < 3:
        return "Seller's market"
    elif months <= 6:
        return "Balanced"
    else:
        return "Buyer's market"