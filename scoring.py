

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