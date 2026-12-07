"""Programa que calcula el doble de un numero"""
texto = input("Numero entero:")
try:
    numero= int(texto)
except ValueError:
    print("El dato no es entero")
else:
    print(f"El doble es{numero*2}")        