def user_info():
    name = input("enter your name:") 
    surname = input("enter your surname:")
    age = int(input("enter your age:"))
    if age >=18:
        print ("you are allowed to vote.")
    else:
        print("you are NOT allowed to vote.")
    for i in range(3):
        print(name and surname)