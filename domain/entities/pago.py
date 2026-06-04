import datetime
from domain.value_objects.dinero import Dinero

class Pago:
    """Entidad de dominio: representa el pago de una reserva."""

    METODOS_VALIDOS = {"Efectivo", "Tarjeta", "Transferencia"}

    def __init__(self, id: int, reserva_id: int, cliente: str,
                 monto: Dinero, metodo: str, vuelto: Dinero):
        if metodo not in self.METODOS_VALIDOS:
            raise ValueError(f"Método de pago inválido. Use: {self.METODOS_VALIDOS}")
        self._id         = id
        self._reserva_id = reserva_id
        self._cliente    = cliente
        self._monto      = monto
        self._metodo     = metodo
        self._vuelto     = vuelto
        self._fecha_pago = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    @property
    def id(self) -> int: return self._id

    @id.setter
    def id(self, value: int): self._id = value

    @property
    def reserva_id(self) -> int: return self._reserva_id

    @property
    def cliente(self) -> str: return self._cliente

    @property
    def monto(self) -> Dinero: return self._monto

    @property
    def metodo(self) -> str: return self._metodo

    @property
    def vuelto(self) -> Dinero: return self._vuelto

    @property
    def fecha_pago(self) -> str: return self._fecha_pago

    def __repr__(self):
        return f"Pago(id={self._id}, reserva={self._reserva_id}, monto={self._monto})"