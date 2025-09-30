Machine= {"01": "coca cola",
          "02": "coca cola",
          "03": "pepsi",
          "04": "pepsi",
          "05": "Helloda",
          "06": "7up",
          "07": "sprite"}

def choice_soda(choice, Machine):
    test=input("enter code")
    if choice in Machine:
        return (f"your gotten{Machine(test)}")
    else:
        return("your code isnt exist")


def get_info():
    return Machine.values()

is_running = True
while is_running:
    print("what do you want to do ?")
    print("1. buy")
    print("2. get info")
    print("3. exit")
    choice=input("your choice")
    if choice == "1":
        choice_soda(choice, Machine)
