texto = input("Divisor de 12:")
try:
    print(12/ int(texto) )
except ValueError:
    print("Escribe un numero entero")    
except ZeroDivisionError:
    print("Es divisor debe ser diferente a 0")
    