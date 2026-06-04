from domain.entities.cancha import Cancha
from domain.aggregates.reserva_aggregate import ReservaAggregate
from domain.entities.pago import Pago

class CanchaRepository:
    def __init__(self):
        self._store: list[Cancha] = []
        self._next_id = 1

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


class ReservaRepository:
    def __init__(self):
        self._store: list[ReservaAggregate] = []
        self._next_id = 1

    def guardar(self, reserva: ReservaAggregate) -> ReservaAggregate:
        reserva.id = self._next_id
        self._next_id += 1
        self._store.append(reserva)
        return reserva

    def obtener_todas(self) -> list[ReservaAggregate]:
        return list(self._store)

    def obtener_por_id(self, id: int) -> ReservaAggregate | None:
        return next((r for r in self._store if r.id == id), None)

    def obtener_por_cancha_y_fecha(self, cancha_id: int, fecha: str) -> list[ReservaAggregate]:
        return [r for r in self._store
                if r.cancha_id == cancha_id and r.fecha == fecha and r.estado != "cancelada"]

    def obtener_pendientes_pago(self) -> list[ReservaAggregate]:
        return [r for r in self._store if not r.pagado and r.estado != "cancelada"]


class PagoRepository:
    def __init__(self):
        self._store: list[Pago] = []
        self._next_id = 1

    def guardar(self, pago: Pago) -> Pago:
        pago.id = self._next_id
        self._next_id += 1
        self._store.append(pago)
        return pago

    def obtener_todos(self) -> list[Pago]:
        return list(self._store)