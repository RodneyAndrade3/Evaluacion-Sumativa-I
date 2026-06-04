class Dinero:
    """Value Object: representa un monto monetario inmutable."""

    def __init__(self, monto: float):
        if monto < 0:
            raise ValueError("El monto no puede ser negativo.")
        self._monto = round(monto, 2)

    @property
    def monto(self) -> float:
        return self._monto

    def sumar(self, otro: "Dinero") -> "Dinero":
        return Dinero(self._monto + otro._monto)

    def restar(self, otro: "Dinero") -> "Dinero":
        if otro._monto > self._monto:
            raise ValueError(f"Monto insuficiente. Faltan ${otro._monto - self._monto:.2f}.")
        return Dinero(self._monto - otro._monto)

    def es_mayor_o_igual(self, otro: "Dinero") -> bool:
        return self._monto >= otro._monto

    def __eq__(self, otro):
        return isinstance(otro, Dinero) and self._monto == otro._monto

    def __repr__(self):
        return f"Dinero(${self._monto:.2f})"