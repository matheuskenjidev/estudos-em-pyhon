print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

valor = 0
if size == "S":
    valor = 15
    if pepperoni == "Y":
        valor += 2
    if extra_cheese == "Y":
        valor += 1
elif size == "M":
    valor = 20
    if pepperoni == "Y":
        valor += 3
    if extra_cheese == "Y":
        valor += 1
elif size == "L":
    valor = 25
    if pepperoni == "Y":
        valor += 3
    if extra_cheese == "Y":
        valor += 1
else:
    print("Digite um comendo valido!")

print(f"sua pizza vai custar {valor}")