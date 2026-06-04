from domain.value_objects.dinero import Dinero

class Cancha:
    """Entidad de dominio: representa una cancha deportiva."""

    def __init__(self, id: int, nombre: str, tipo: str, precio_hora: Dinero, activa: bool = True):
        if not nombre.strip():
            raise ValueError("El nombre de la cancha no puede estar vacío.")
        self._id          = id
        self._nombre      = nombre.strip()
        self._tipo        = tipo
        self._precio_hora = precio_hora
        self._activa      = activa

    @property
    def id(self) -> int: return self._id

    @id.setter
    def id(self, value: int): self._id = value

    @property
    def nombre(self) -> str: return self._nombre

    @property
    def tipo(self) -> str: return self._tipo

    @property
    def precio_hora(self) -> Dinero: return self._precio_hora

    @property
    def activa(self) -> bool: return self._activa

    def calcular_costo(self, horas: float) -> Dinero:
        return Dinero(self._precio_hora.monto * horas)

    def __repr__(self):
        return f"Cancha(id={self._id}, nombre={self._nombre})"