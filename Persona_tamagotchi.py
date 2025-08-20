from Tamagotchi import Tamagotchi

class Persona:
    """
    Una Persona puede tener varios Tamagotchis.
    """
    def __init__(self, nombre: str, apellido: str, tamagotchis: list[Tamagotchi]) -> None:
        self.nombre = nombre
        self.apellido = apellido
        self.tamagotchis = tamagotchis  

    def jugar_con_todos(self):
        for t in self.tamagotchis:
            t.jugar()

    def darles_comida(self):
        for t in self.tamagotchis:
            t.comer()

    def curarlos(self):
        for t in self.tamagotchis:
            t.curar()

    def __str__(self) -> str:
        nombres = ", ".join(t.nombre for t in self.tamagotchis)
        return f"Persona({self.nombre} {self.apellido}) cuida a {nombres}"

