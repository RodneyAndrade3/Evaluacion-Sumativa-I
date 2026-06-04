from domain.value_objects.dinero          import Dinero
from domain.value_objects.horario_reserva import HorarioReserva
from domain.events.reserva_events         import ReservaCreada, ReservaCancelada, PagoRegistrado

class ReservaAggregate:
    """
    Aggregate Root: gestiona el ciclo de vida completo de una Reserva.
    Emite Domain Events ante cada cambio de estado relevante.
    """

    def __init__(self, id: int, cancha_id: int, cancha_nombre: str,
                 cliente: str, fecha: str,
                 horario: HorarioReserva, costo: Dinero):
        self._id            = id
        self._cancha_id     = cancha_id
        self._cancha_nombre = cancha_nombre
        self._cliente       = cliente
        self._fecha         = fecha
        self._horario       = horario
        self._costo         = costo
        self._estado        = "pendiente"
        self._pagado        = False
        self._eventos: list = []
        # Emitir evento de creación
        self._eventos.append(ReservaCreada(self._id, cliente, cancha_nombre, fecha, horario, costo))

    # ── Propiedades ──────────────────────────────────────────
    @property
    def id(self) -> int: return self._id

    @id.setter
    def id(self, value: int): self._id = value

    @property
    def cancha_id(self) -> int: return self._cancha_id

    @property
    def cancha_nombre(self) -> str: return self._cancha_nombre

    @property
    def cliente(self) -> str: return self._cliente

    @property
    def fecha(self) -> str: return self._fecha

    @property
    def horario(self) -> HorarioReserva: return self._horario

    @property
    def costo(self) -> Dinero: return self._costo

    @property
    def estado(self) -> str: return self._estado

    @property
    def pagado(self) -> bool: return self._pagado

    # ── Comportamiento de dominio ────────────────────────────
    def cancelar(self):
        if self._estado == "cancelada":
            raise ValueError("La reserva ya estaba cancelada.")
        self._estado = "cancelada"
        self._eventos.append(ReservaCancelada(self._id, self._cliente))

    def registrar_pago(self, monto_recibido: Dinero, metodo: str):
        if self._estado == "cancelada":
            raise ValueError("No se puede pagar una reserva cancelada.")
        if self._pagado:
            raise ValueError("Esta reserva ya fue pagada.")
        if not monto_recibido.es_mayor_o_igual(self._costo):
            raise ValueError(f"Monto insuficiente. Faltan ${self._costo.monto - monto_recibido.monto:.2f}.")
        vuelto = monto_recibido.restar(self._costo)
        self._pagado = True
        self._estado = "confirmada"
        self._eventos.append(PagoRegistrado(self._id, self._cliente, self._costo, metodo, vuelto))
        return vuelto

    def pull_events(self) -> list:
        eventos = list(self._eventos)
        self._eventos.clear()
        return eventos

    def __repr__(self):
        return f"ReservaAggregate(id={self._id}, cliente={self._cliente}, estado={self._estado})"