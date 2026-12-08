""" Organiza de archivo"""
import os
carpeta= "laboratorio_os"
print("Directtorio de trabajo" , os.getcwd)
os.makedirs(carpeta, exist_ok=True)

origen = os.path.join(carpeta,"borrador.txt")
destino = os.path.join(carpeta,"reporte.txt")
with open (origen, "w", encoding="uft-8")as archivo:
    archivo.write ("Inventario de practicas")
    os.replace(origen,destino)
    print(sorted(os.listdir(carpeta)))