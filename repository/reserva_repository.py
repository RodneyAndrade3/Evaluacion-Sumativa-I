from models.reserva import Reserva

class ReservaRepository:
    def __init__(self):
        self._store: list[Reserva] = []
        self._next_id = 1

    def guardar(self, reserva: Reserva) -> Reserva:
        reserva.id = self._next_id
        self._next_id += 1
        self._store.append(reserva)
        return reserva

    def obtener_todas(self) -> list[Reserva]:
        return list(self._store)

    def obtener_por_id(self, id: int) -> Reserva | None:
        return next((r for r in self._store if r.id == id), None)

    def obtener_por_cancha_y_fecha(self, cancha_id: int, fecha: str) -> list[Reserva]:
        return [r for r in self._store
                if r.cancha_id == cancha_id and r.fecha == fecha and r.estado != "cancelada"]

    def obtener_pendientes_pago(self) -> list[Reserva]:
        return [r for r in self._store if not r.pagado and r.estado != "cancelada"]