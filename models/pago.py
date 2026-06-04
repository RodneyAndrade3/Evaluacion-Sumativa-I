import datetime

class Pago:
    def __init__(self, id: int, reserva_id: int, cliente: str,
                 monto: float, metodo: str, vuelto: float):
        self.id         = id
        self.reserva_id = reserva_id
        self.cliente    = cliente
        self.monto      = monto
        self.metodo     = metodo
        self.vuelto     = vuelto
        self.fecha_pago = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    def __repr__(self):
        return f"Pago(id={self.id}, reserva_id={self.reserva_id}, monto={self.monto})"