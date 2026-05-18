bikes_counted = 50
if bikes_counted > 30:
    print("This street URGENLY needs a bike lane!")
elif bikes_counted > 15:
    print("This street is getting busy")
else:
    print("Not much bike traffic here")

bike_counts = [10, 25, 8, 33, 17]

for count in bike_counts:
    print(f"Bikes counted: {count}")