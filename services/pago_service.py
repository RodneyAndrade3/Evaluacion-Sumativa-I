from models.pago import Pago
from repository.reserva_repository import ReservaRepository
from repository.pago_repository    import PagoRepository

class PagoService:
    def __init__(self, reserva_repo: ReservaRepository, pago_repo: PagoRepository):
        self._reservas = reserva_repo
        self._pagos    = pago_repo

    def registrar_pago(self, reserva_id: int, metodo: str, monto_recibido: float) -> Pago:
        reserva = self._reservas.obtener_por_id(reserva_id)
        if not reserva:
            raise ValueError("Reserva no encontrada.")
        if reserva.estado == "cancelada":
            raise ValueError("No se puede pagar una reserva cancelada.")
        if reserva.pagado:
            raise ValueError("Esta reserva ya fue pagada.")
        if monto_recibido < reserva.costo:
            raise ValueError(f"Monto insuficiente. Faltan ${reserva.costo - monto_recibido:.2f}.")

        vuelto = round(monto_recibido - reserva.costo, 2)
        reserva.confirmar_pago()
        pago = Pago(0, reserva_id, reserva.cliente, reserva.costo, metodo, vuelto)
        return self._pagos.guardar(pago)

    def listar_pagos(self) -> list[Pago]:
        return self._pagos.obtener_todos()