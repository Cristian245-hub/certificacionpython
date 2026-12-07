import random

animales = [
    "Leon", "Elefante", "Jirafa", "Mono", "Perro",
    "Gato", "Caballo", "Serpiente", "Tortuga", "Conejo"
]

numeros = list(range(21, 31))

random.shuffle(animales)
actores = random.sample(numeros, 10)
usados = set()

for ronda, (actor, animales) in enumerate(zip(actores, animales), 1):
    candidatos = [n for n in numeros if n != actor and n not in usados]
    
        

    adivinador = random.choice(candidatos)
    usados.add(adivinador)

    print(f"\nRonda {ronda}")
    print(f"Hace mímica el número {actor}")
    print(f"Adivina el número {adivinador}")
    input("Pulsa Enter para continuar.")
    print(f"Animales para representar: {animales}")
    input("Cuando termine la ronda, pulsa Enter.")

print("\n¡Terminaron las 10 rondas!")