#Ejemplo x crear un archivo nuevo,si el archivo nuevo
#ya existe se genera un error
try:
    with open("asistentes.txt","x",encoding="utf-8") as archivo:
        archivo.write("Hola :3")
        archivo.write("carro\n")
        print("archivo creado")
except FileExistsError:
    print("El archivo ya existe")        