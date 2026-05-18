name = input("what is your name?")
item1 = float(input("Enter price of item 1:" ))
item2 = float(input("Enter price of item 2:" ))
item3 = float(input("Enter price of item 3:" ))

subtotal = item1 + item2 + item3
discount = subtotal * 0.10
final_total = subtotal - discount

print(f"name: {name}")
print(f"original subtotal: {subtotal}")
print(f"discount amount: {discount}")
print(f"final total: {final_total}")

first_initial = name[0]
last_initial = name[name.index(" ") + 1]

print(f"your initials are: {first_initial.upper()} . {last_initial.upper()}.")

last_letter_first = name[name.index (" ") - 1]
last_letter_last = name[-1]

print(f"last initials using negative indexing: {last_letter_first.upper()} . {last_letter_last.upper()}.")
