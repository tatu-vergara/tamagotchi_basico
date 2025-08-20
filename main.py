from Persona_tamagotchi import Persona
from Tamagotchi import Palmon, Biyomon, Tentomon

def main():
# Crear tres tamagotchis
    pal = Palmon("Palmon", "verde")
    biy = Biyomon("Piyomon", "rosado")
    ten = Tentomon("Tentomon", "rojo")

    p = Persona("Tatu", "Vergara", [pal, biy, ten])

    print(p)  

# Acciones
    p.darles_comida()
    for t in p.tamagotchis:
        print("Después de comer:", t)

    p.curarlos()
    for t in p.tamagotchis:
        print("Después de curar:", t)

    p.jugar_con_todos()
    for t in p.tamagotchis:
        print("Después de jugar:", t)

if __name__ == "__main__":
    main()
