def user_info():
    
    name = input("Enter your name:")
    surname = input("Enter surname:")
    age = int(input("Enter your age: "))

    
    if age >= 18:
        print("You are allowed to vote.")
    else:
        print("You are NOT allowed to vote.")

    
    for i in range(3):
        print(name)

user_info()