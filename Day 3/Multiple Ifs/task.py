print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    valor = 0

    if age <= 12:
        valor = 5
        print("Please pay $5.")
    elif age <= 18:
        valor = 7
        print("Please pay $7.")
    else:
        valor = 12
        print("Please pay $12.")

    wants_photo = input("do you want to have a photo take? Type y for yes n for no.")
    if wants_photo == "y":
        print(f"{valor + 3}")
    else:
        print(f"valor: {valor}")

else:
    print("Sorry you have to grow taller before you can ride.")
