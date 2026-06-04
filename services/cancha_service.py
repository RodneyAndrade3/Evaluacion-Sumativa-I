from models.cancha import Cancha
from repository.cancha_repository import CanchaRepository

class CanchaService:
    def __init__(self, repo: CanchaRepository):
        self._repo = repo

    def agregar_cancha(self, nombre: str, tipo: str, precio_hora: float) -> Cancha:
        if not nombre.strip():
            raise ValueError("El nombre de la cancha no puede estar vacío.")
        if precio_hora <= 0:
            raise ValueError("El precio por hora debe ser mayor a 0.")
        return self._repo.guardar(Cancha(0, nombre.strip(), tipo, precio_hora))

    def listar_canchas(self) -> list[Cancha]:
        return self._repo.obtener_todas()

    def listar_activas(self) -> list[Cancha]:
        return self._repo.obtener_activas()