#Declaracion texto base con {}
plantilla="|nombre|{}|edad| {}|peso| {:.2f}"
nombre="Alexis"
edad="15"
peso=50
expresion=plantilla.format(nombre,edad,peso)
print(expresion)


