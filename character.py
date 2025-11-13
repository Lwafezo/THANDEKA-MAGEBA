ch = input("Enter a single character: ")

if ch.isupper():
    print("The character is uppercase.")
elif ch.islower():
    print("The character is lowercase.")
else:
    print("The input is not an alphabet character.")