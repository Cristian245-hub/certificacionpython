import io

with io.StringIO() as registro:
    registro.write("Ana\n")
    registro.write("Luis\n")
    registro.seek(0)
    contenido = registro.read()

with io.open("asistencias_oi.txt", "w", encoding="utf-8") as archivo:
    archivo.write(contenido)

print(contenido, end="")
        
        
