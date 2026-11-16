def min_max_score(value, low, high):
    
    return (value - low) / (high - low) * 100

print(min_max_score(-11.8, -11.8, 26.9))
print(min_max_score(-8.6, -11.8, 26.9))
print(min_max_score(26.9, -11.8, 26.9))

yoy_values = [-11.8, -8.6, 26.9]
low = min(yoy_values)
high = max(yoy_values)

for value in yoy_values:
    score = min_max_score(value, low, high)
    print (score)
