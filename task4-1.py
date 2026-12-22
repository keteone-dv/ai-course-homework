age = int(input("Please, Enter Your Age: "))

if age < 0:
    print("Invalid age entered")
else:
    if age < 5:
        price = 0
    elif age <= 12:
        price = 8
    elif age < 65:
        price = 15
    else:
        price = 10

    print(f"Your ticket price is {price}$")