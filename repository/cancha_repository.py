from models.cancha import Cancha

class CanchaRepository:
    def __init__(self):
        self._store: list[Cancha] = []
        self._next_id = 1
        self._seed()

    def _seed(self):
        for nombre, tipo, precio in [
            ("Cancha Norte",   "Fútbol",  20.0),
            ("Cancha Sur",     "Tenis",   15.0),
            ("Cancha Central", "Básquet", 18.0),
        ]:
            self.guardar(Cancha(self._next_id, nombre, tipo, precio))

    def guardar(self, cancha: Cancha) -> Cancha:
        cancha.id = self._next_id
        self._next_id += 1
        self._store.append(cancha)
        return cancha

    def obtener_todas(self) -> list[Cancha]:
        return list(self._store)

    def obtener_activas(self) -> list[Cancha]:
        return [c for c in self._store if c.activa]

    def obtener_por_id(self, id: int) -> Cancha | None:
        return next((c for c in self._store if c.id == id), None)