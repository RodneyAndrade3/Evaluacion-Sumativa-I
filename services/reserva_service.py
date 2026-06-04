import datetime
from models.reserva import Reserva
from repository.cancha_repository  import CanchaRepository
from repository.reserva_repository import ReservaRepository

class ReservaService:
    def __init__(self, cancha_repo: CanchaRepository, reserva_repo: ReservaRepository):
        self._canchas  = cancha_repo
        self._reservas = reserva_repo

    def crear_reserva(self, cancha_id: int, cliente: str,
                      fecha: str, hora_inicio: str, hora_fin: str) -> Reserva:
        cancha = self._canchas.obtener_por_id(cancha_id)
        if not cancha or not cancha.activa:
            raise ValueError("Cancha no encontrada o inactiva.")
        if not cliente.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")

        hi = datetime.datetime.strptime(hora_inicio, "%H:%M")
        hf = datetime.datetime.strptime(hora_fin,    "%H:%M")
        if hf <= hi:
            raise ValueError("La hora de fin debe ser mayor a la de inicio.")

        # Verificar conflictos de horario
        existentes = self._reservas.obtener_por_cancha_y_fecha(cancha_id, fecha)
        for r in existentes:
            ri = datetime.datetime.strptime(r.hora_inicio, "%H:%M")
            rf = datetime.datetime.strptime(r.hora_fin,    "%H:%M")
            if not (hf <= ri or hi >= rf):
                raise ValueError(f"Horario ocupado: ya existe reserva de {r.hora_inicio} a {r.hora_fin}.")

        horas = (hf - hi).seconds / 3600
        costo = round(horas * cancha.precio_hora, 2)
        reserva = Reserva(0, cancha_id, cancha.nombre, cliente.strip(),
                          fecha, hora_inicio, hora_fin, horas, costo)
        return self._reservas.guardar(reserva)

    def cancelar_reserva(self, reserva_id: int) -> Reserva:
        reserva = self._reservas.obtener_por_id(reserva_id)
        if not reserva:
            raise ValueError("Reserva no encontrada.")
        if reserva.estado == "cancelada":
            raise ValueError("La reserva ya estaba cancelada.")
        reserva.cancelar()
        return reserva

    def listar_reservas(self) -> list[Reserva]:
        return self._reservas.obtener_todas()

    def disponibilidad(self, fecha: str) -> dict:
        canchas  = self._canchas.obtener_activas()
        resultado = {}
        for c in canchas:
            ocupadas = self._reservas.obtener_por_cancha_y_fecha(c.id, fecha)
            resultado[c] = ocupadas
        return resultado

    def listar_pendientes_pago(self) -> list[Reserva]:
        return self._reservas.obtener_pendientes_pago()