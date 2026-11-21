#weight converter program from pounds to kilograms or kilograms to pounds
weight = int(input("Weight: "))
unit = input('(L)bs or (K)g: ')
if unit.upper() == "L":
    converted = weight * 0.45
    print(f"You are {converted} kilos")
else:
    converted = weight //0.45
    print(f"You are {converted} pounds")