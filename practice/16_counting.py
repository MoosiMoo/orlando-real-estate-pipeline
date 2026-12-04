supply = {"32814": 1.8, "32804": 2.5, "32765": 2.6, "32827": 5.1, "32801": 8.1}

counter = 0 

for zip_code in supply:
    months = supply[zip_code]
    if months < 3:
        counter += 1
print(counter)
        