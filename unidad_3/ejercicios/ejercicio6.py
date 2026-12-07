with open("asitentes.txt", "r", encoding="uft-8") as archivo:
   primera = archivo.realine()
   print("primera linea:", repr(primera))
   resto = archivo.read()
   print("texto restante:", repr(resto))
   print("lectura al final:", repr(archivo. readline()))
   archivo.seek(0)
   for linea in archivo:
       print(linea.rstrip("\n"))