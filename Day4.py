# # def greet_class(name):
# #     print(f"Hello {name}!")

# # greet_class("Diallo")



# # def game(username: str, level: int , xp: float) -> none:
# #     print(f"{username} and {level} and {xp}")
# # game("kf", 5, "20")




def bikelane(bike): 
    if bike>=30:
        print("this Street really need a bike lane")
    elif bike>=10 or bike==15: #this is used for between variables 
        print("this street is starting to get busy")
    else:
        print("this street is dead")
bikelane(12)