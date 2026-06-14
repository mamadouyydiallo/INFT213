# Day 4 - For Loops Pratice

#Example 1 - Loop through a list

characters = ["Luke", "Leia", "Han", "Chewie", "Vader", "Yoda"]
for character in characters:
    print(character)

#Example 2 - Revenue Trackers
transactions = [100.05, -20.00, 50.25, -5.00, 200.00, 15.65]
total_revenue = 0

for transaction in transactions:
    if transaction > 0:
        total_revenue += transaction
        print(f"Added: {transaction}")

print(f"Total revenue: {total_revenue}")

#Example 3 - Display Numbers
numbers = [12, 75, 150, 180, 145, 525, 50]

for number in numbers:
  if number > 500:
        break
  elif number > 150:
       continue
  if number % 5 == 0:
    print(number)
  
  
  
