"""
Programación orientada a objetos: clases y objetos.

Una clase es el molde; un objeto (instancia) es lo creado con ese molde.
__init__ es el constructor; self representa al objeto actual.
"""

class CuentaBancaria:
    """Cuenta sencilla con saldo y movimientos."""

    banco = "Banco Ejemplo"            # atributo de clase (compartido)

    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular         # atributos de instancia
        self.saldo = saldo_inicial
        self.movimientos = []

    def ingresar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self.saldo += cantidad
        self.movimientos.append(f"+{cantidad}")
        return self.saldo

    def retirar(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad
        self.movimientos.append(f"-{cantidad}")
        return self.saldo

    def resumen(self):
        return f"{self.titular}: {self.saldo} € ({len(self.movimientos)} movimientos)"

def main():
    cuenta = CuentaBancaria("Wilmer", 100)
    cuenta.ingresar(50)
    cuenta.retirar(30)
    print(cuenta.resumen())            # Wilmer: 120 € (2 movimientos)
    print(CuentaBancaria.banco)

    otra = CuentaBancaria("Ana")
    print(otra.resumen())              # Ana: 0 € (0 movimientos)

if __name__ == "__main__":
    main()
