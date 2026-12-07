"""Demuestra como crear, verificar y eliminar un archivo de Prueba."""
import os
from tempfile import TemporaryDirectory
#Crear una carpeta temporal que se limpia al salir del bloque with.

with TemporaryDirectory() as carpeta:
    ruta = os.path.join(carpeta, "borrador.txt")
    
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminaciones\n")
        
    print("Existe:", os.path.exists(ruta))
    print("Es archivo:", os.path.isfile(ruta))
    
    os.remove(ruta) 
    print("Existe despues:", os.path.exists(ruta))   