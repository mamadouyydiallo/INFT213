# print(10 / 3)
# print(10 // 3) #floor division this rounds DOWN and drop the decimal
# print(10 % 3) # remainder
# print( 2 ** 4)

# x = 4
# y = 3

# print(x + y) #Addition

# print(x - y) #substraction

# print(x * y) # Multiplication

# x +=2
# print(x)


# x -=2
# print(x)


# x *=2
# print(x)

# print(x / y)
# print(x // y)
# print(x % y)
# print(x ** y)

name = input("Enter student name: ")
score = float(input("Enter score out of 100: "))

print(f"\n--- report card ---")
print(f"student name: {name}")
print(f"name type: {type(name)}")
print(f"score type: {type(score)}")
print(f"is name a string? {isinstance(name, str)}")
print(f"is score a float? {isinstance(score, float)}")
print(f"score as integer: {int(score)}")
