"""Eliminar un borrado y un avisar si el archivo no existe"""
import os #Permite eliminar un archivo con os.remove()
try:
    #Buscar el archivo en la carpeta de trabajo e intertar eliminar
    os.remove("grupo_nuevo.txt")
except FileExistsError:
    #Si python no encuentra el archivo nuestra este aviso
    print("El archivo ya no existe")