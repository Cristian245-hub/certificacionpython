import sys
import math
if len (sys.argv) != 3:
    sys.exit("Uso: python  practica3.py NUMERO1 NUMERO2")
numero1= float(sys.argv[1])    
numero2= float(sys.argv[2])    
resultado= numero1 + numero2
print(f"La raiz cuadrada de {numero1} + (numero2) es {resultado}")
