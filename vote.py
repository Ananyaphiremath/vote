try:
    age = int(input("Enter an age: "))
    if age >= 18:
        print("You are eligible")
    else:
        print("You are not eligible")
except ValueError:
    print("Please enter a valid age")
