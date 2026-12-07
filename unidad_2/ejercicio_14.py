def mostrar_pares(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            print(numero)

    print("Revision terminada")

mostrar_pares([8,11,14,17,20,23,26,29])