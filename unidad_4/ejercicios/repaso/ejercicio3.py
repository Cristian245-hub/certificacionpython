def repartir(total, personas_str):
    try:
        # Intentamos convertir la cadena a un número entero
        personas = int(personas_str)
        # Realizamos la división
        resultado = total / personas
        return resultado
    except ValueError:
        print(f"Excepción capturada (ValueError): '{personas_str}' no es un número entero válido.")
        return None
    except ZeroDivisionError:
        print("Excepción capturada (ZeroDivisionError): No se puede dividir entre cero.")
        return None

# --- Pruebas solicitadas ---
print("1. Prueba repartir(20, '5'):")
res1 = repartir(20, "5")
print("   Devuelve:", res1, "\n")

print("2. Prueba repartir(20, '0'):")
res2 = repartir(20, "0")
print("   Devuelve:", res2, "\n")

print("3. Prueba repartir(20, '5.5'):")
res3 = repartir(20, "5.5")
print("   Devuelve:", res3)