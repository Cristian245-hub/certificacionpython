from edades import validar_edad

casos = (0, 120, 121)

for valor in casos:
    try:
        resultado = validar_edad(valor)
    except ValueError as error:
        print(f"validar_edad({valor}) -> Excepción lanzada: ValueError ({error})")
    else:
        print(f"validar_edad({valor}) -> Valor devuelto: {resultado}")