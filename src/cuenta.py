
class Cuenta:
    def __init__(self) -> None:
        self.saldo: float = 0.0

    def ingresar(self, cantidad: float) -> None:
        if cantidad < 0:
            raise ValueError("Cantidad a ingresar debe ser positiva")
        self.saldo += cantidad

    def retirar(self, cantidad: float) -> None:
        if cantidad < 0:
            raise ValueError("Cantidad a retirar debe ser positiva")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad
    
    

        



