
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

try:
    nombre = input("introduce texto: ")
    print(f"¡hola, {nombre}!bienbenido al programa.")
    
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: "))

    print("Suma:", sumar(num1, num2))
    print("Resta:", restar(num1, num2))
    print("Multiplicación:", multiplicar(num1, num2))
    print("División:", dividir(num1, num2))

except ValueError:
    print("Error: Debes introducir números.")

except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")

except Exception as e:
    print("Error inesperado:", e)

finally:
    print("Programa finalizado.")