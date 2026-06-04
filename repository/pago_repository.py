from models.pago import Pago
 
class PagoRepository:
    def __init__(self):
        self._store: list[Pago] = []
        self._next_id = 1
 
    def guardar(self, pago: Pago) -> Pago:
        pago.id = self._next_id
        self._next_id += 1
        self._store.append(pago)
        return pago
 
    def obtener_todos(self) -> list[Pago]:
        return list(self._store)