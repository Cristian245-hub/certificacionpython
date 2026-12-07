import sys
import math
numero=10
numero=int(input)
if len (sys.argv) != 2:
    sys.exit("Uso: python ejercio9.py NUMERO")
numero= float(sys.argv[1])    
resultado=math.sqrt(numero)
print(f"La raiz cuadrada de {numero} es {resultado}")
