class Reserva:
    def __init__(self, id: int, cancha_id: int, cancha_nombre: str,
                 cliente: str, fecha: str, hora_inicio: str, hora_fin: str,
                 horas: float, costo: float):
        self.id             = id
        self.cancha_id      = cancha_id
        self.cancha_nombre  = cancha_nombre
        self.cliente        = cliente
        self.fecha          = fecha
        self.hora_inicio    = hora_inicio
        self.hora_fin       = hora_fin
        self.horas          = horas
        self.costo          = costo
        self.estado         = "pendiente"
        self.pagado         = False
 
    def cancelar(self):
        self.estado = "cancelada"
 
    def confirmar_pago(self):
        self.pagado = True
        self.estado = "confirmada"
 
    def __repr__(self):
        return f"Reserva(id={self.id}, cliente={self.cliente}, fecha={self.fecha})"
 