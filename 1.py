numero = int(input("Coloque o valor: "))
for i in range (2, numero):
    if numero % i == 0:
        print(f"O numero {numero} não é primo ")
        break
    else:
        print(f"O numero {numero} é primo")
        break