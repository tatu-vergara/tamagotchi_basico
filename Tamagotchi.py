
def _clamp(x: int, minimo: int = 0, maximo: int = 100) -> int:
    # Con esto limitamos el rango X, evitando potenciales problemas.
    return max(minimo, min(maximo, x))


class Tamagotchi:

    def __init__(self, nombre: str, color: str,
        salud: int = 70, felicidad: int = 50, energia: int = 60) -> None:
        self.nombre = nombre
        self.color = color
        self.salud = _clamp(salud)
        self.felicidad = _clamp(felicidad)
        self.energia = _clamp(energia)


    def jugar(self) -> None:
        self.felicidad = _clamp(self.felicidad + 10)
        self.salud = _clamp(self.salud - 5)

    def comer(self) -> None:
        self.felicidad = _clamp(self.felicidad + 5)
        self.salud = _clamp(self.salud + 10)

    def curar(self) -> None:
        self.salud = _clamp(self.salud + 20)
        self.felicidad = _clamp(self.felicidad - 5)

    def estado(self) -> dict:
        return {
            "salud": self.salud,
            "felicidad": self.felicidad,
            "energia": self.energia,
        }

    def __str__(self) -> str:
        return (f"{self.__class__.__name__}({self.nombre}, {self.color}) -> "
                f"Salud: {self.salud} | Felicidad: {self.felicidad} | Energía: {self.energia}")


#Subclases 

class Palmon(Tamagotchi):
    """Palmon parte un poco más sana y feliz."""
    def __init__(self, nombre: str, color: str) -> None:
        super().__init__(nombre, color, salud=80, felicidad=55, energia=60)


class Biyomon(Tamagotchi):
    """Biyomon parte con felicidad alta y buena energía."""
    def __init__(self, nombre: str, color: str) -> None:
        super().__init__(nombre, color, salud=65, felicidad=65, energia=70)


class Tentomon(Tamagotchi):
    """Tentomon parte con energía alta y salud sólida."""
    def __init__(self, nombre: str, color: str) -> None:
        super().__init__(nombre, color, salud=75, felicidad=50, energia=80)