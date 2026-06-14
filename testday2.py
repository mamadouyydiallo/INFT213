name = "John DoE"
age = '28'
city = "new york"
print(name)
print(age)
print(city)
nospacename = name.strip()
finalname = nospacename.title()
finalcity = city.title()

print(f"My name is {name}, I am {age} years old and I live in {city}")

first_initial = name[0]
last_initial = name[name.index(" ") + 1]

print(f"your initials are: {first_initial.upper()} . {last_initial.upper()}.")
# print(f"name: {first_name.Lower()} . {last_initial.Lower()}.")