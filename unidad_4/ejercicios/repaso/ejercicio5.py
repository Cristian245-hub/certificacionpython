def cm_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print(f"Aviso: '{texto}' no es un valor numérico válido.")
        return None
    else:
        metros = centimetros / 100
        print(metros)
        return metros
    finally:
        print("Fin del intento de conversión.")


# --- Pruebas ---
cm_a_metros("250")
cm_a_metros("dos")