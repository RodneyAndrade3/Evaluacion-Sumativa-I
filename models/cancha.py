class Cancha:
    def __init__(self, id: int, nombre: str, tipo: str, precio_hora: float, activa: bool = True):
        self.id          = id
        self.nombre      = nombre
        self.tipo        = tipo
        self.precio_hora = precio_hora
        self.activa      = activa
 
    def __repr__(self):
        return f"Cancha(id={self.id}, nombre={self.nombre}, tipo={self.tipo}, precio={self.precio_hora})"