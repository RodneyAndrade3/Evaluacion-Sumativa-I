import datetime
from dataclasses import dataclass, field
from domain.value_objects.dinero          import Dinero
from domain.value_objects.horario_reserva import HorarioReserva

@dataclass
class DomainEvent:
    """Base para todos los eventos de dominio."""
    ocurrido_en: str = field(default_factory=lambda: datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

@dataclass
class ReservaCreada(DomainEvent):
    """Evento emitido cuando se crea una nueva reserva."""
    reserva_id:     int             = 0
    cliente:        str             = ""
    cancha_nombre:  str             = ""
    fecha:          str             = ""
    horario:        HorarioReserva  = None
    costo:          Dinero          = None

@dataclass
class ReservaCancelada(DomainEvent):
    """Evento emitido cuando se cancela una reserva."""
    reserva_id: int = 0
    cliente:    str = ""

@dataclass
class PagoRegistrado(DomainEvent):
    """Evento emitido cuando se registra un pago exitoso."""
    reserva_id: int    = 0
    cliente:    str    = ""
    monto:      Dinero = None
    metodo:     str    = ""
    vuelto:     Dinero = None