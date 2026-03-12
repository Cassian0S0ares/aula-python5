import time
numero = input("par ou impar: ")
for i in range(1, 101):
    if numero == "par" and i % 2 == 0:
        print(f"O valor {i} é par")
    elif numero == "impar" and i % 2 != 0:
        print(f"O valor {i} é impar")
    else:
        print("É par ou impar")
        break