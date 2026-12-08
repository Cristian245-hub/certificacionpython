import os
carpeta=os. path.join("catalogo","reportes")
os.makedirs(carpeta, exist_ok=True)
ruta = os.path.join(carpeta,"mayo.csc")
with open(ruta, "w", encoding="utf-8") as archivo:
 archivo.write("Productos, total/n")
nombre= os.path.basename(ruta)
base,extension =os.path.splitext(nombre)
print("Ruta absoluta", os. path.abspath(ruta))
print("Nombre base", base, "Exyension",extension)
print("Archivo", os.path.isfile(ruta))
print("carpeta", os.path. isdir(ruta))
print("carpeta padre", os. path. isdir(os. path.dirname(ruta)))