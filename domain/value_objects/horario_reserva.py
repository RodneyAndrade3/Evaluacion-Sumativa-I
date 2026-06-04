import datetime

class HorarioReserva:
    """Value Object: encapsula y valida el rango horario de una reserva."""

    def __init__(self, hora_inicio: str, hora_fin: str):
        try:
            self._inicio = datetime.datetime.strptime(hora_inicio, "%H:%M")
            self._fin    = datetime.datetime.strptime(hora_fin,    "%H:%M")
        except ValueError:
            raise ValueError("Formato de hora inválido. Use HH:MM.")
        if self._fin <= self._inicio:
            raise ValueError("La hora de fin debe ser mayor a la de inicio.")

    @property
    def hora_inicio(self) -> str:
        return self._inicio.strftime("%H:%M")

    @property
    def hora_fin(self) -> str:
        return self._fin.strftime("%H:%M")

    @property
    def duracion_horas(self) -> float:
        return (self._fin - self._inicio).seconds / 3600

    def se_solapa_con(self, otro: "HorarioReserva") -> bool:
        return not (self._fin <= otro._inicio or self._inicio >= otro._fin)

    def __eq__(self, otro):
        return (isinstance(otro, HorarioReserva) and
                self._inicio == otro._inicio and self._fin == otro._fin)

    def __repr__(self):
        return f"HorarioReserva({self.hora_inicio}–{self.hora_fin})"