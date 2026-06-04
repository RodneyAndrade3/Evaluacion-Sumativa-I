from domain.entities.cancha              import Cancha
from domain.entities.pago                import Pago
from domain.aggregates.reserva_aggregate import ReservaAggregate
from domain.value_objects.dinero          import Dinero
from domain.value_objects.horario_reserva import HorarioReserva
from infrastructure.repositories.repositories import (
    CanchaRepository, ReservaRepository, PagoRepository
)

# ──  Agregar Cancha ────────────────────────────────────
class AgregarCancha:
    def __init__(self, repo: CanchaRepository):
        self._repo = repo

    def ejecutar(self, nombre: str, tipo: str, precio_hora: float) -> Cancha:
        cancha = Cancha(0, nombre, tipo, Dinero(precio_hora))
        return self._repo.guardar(cancha)


# ──  Crear Reserva ─────────────────────────────────────
class CrearReserva:
    def __init__(self, cancha_repo: CanchaRepository, reserva_repo: ReservaRepository):
        self._canchas  = cancha_repo
        self._reservas = reserva_repo

    def ejecutar(self, cancha_id: int, cliente: str,
                 fecha: str, hora_inicio: str, hora_fin: str) -> ReservaAggregate:
        cancha = self._canchas.obtener_por_id(cancha_id)
        if not cancha or not cancha.activa:
            raise ValueError("Cancha no encontrada o inactiva.")
        if not cliente.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")

        horario = HorarioReserva(hora_inicio, hora_fin)

        # Invariante de dominio: no solapamiento
        existentes = self._reservas.obtener_por_cancha_y_fecha(cancha_id, fecha)
        for r in existentes:
            if horario.se_solapa_con(r.horario):
                raise ValueError(
                    f"Horario ocupado: ya existe reserva de "
                    f"{r.horario.hora_inicio} a {r.horario.hora_fin}.")

        costo = cancha.calcular_costo(horario.duracion_horas)
        reserva = ReservaAggregate(0, cancha_id, cancha.nombre,
                                   cliente.strip(), fecha, horario, costo)
        return self._reservas.guardar(reserva)


# ──  Cancelar Reserva ──────────────────────────────────
class CancelarReserva:
    def __init__(self, repo: ReservaRepository):
        self._repo = repo

    def ejecutar(self, reserva_id: int) -> ReservaAggregate:
        reserva = self._repo.obtener_por_id(reserva_id)
        if not reserva:
            raise ValueError("Reserva no encontrada.")
        reserva.cancelar()
        return reserva


# ── Registrar Pago ────────────────────────────────────
class RegistrarPago:
    def __init__(self, reserva_repo: ReservaRepository, pago_repo: PagoRepository):
        self._reservas = reserva_repo
        self._pagos    = pago_repo

    def ejecutar(self, reserva_id: int, metodo: str, monto_recibido: float) -> Pago:
        reserva = self._reservas.obtener_por_id(reserva_id)
        if not reserva:
            raise ValueError("Reserva no encontrada.")

        monto = Dinero(monto_recibido)
        vuelto = reserva.registrar_pago(monto, metodo)   # lógica en el aggregate

        # Recoger eventos de dominio emitidos
        eventos = reserva.pull_events()
        for evento in eventos:
            print(f"[DomainEvent] {type(evento).__name__}: {evento}")

        pago = Pago(0, reserva_id, reserva.cliente,
                    reserva.costo, metodo, vuelto)
        return self._pagos.guardar(pago)