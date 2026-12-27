"""
dataclasses: clases de datos sin escribir __init__, __repr__ ni __eq__.

El decorador @dataclass genera esos métodos automáticamente.
frozen=True las hace inmutables (y usables como clave de diccionario).
"""
from dataclasses import dataclass, field

@dataclass
class Producto:
    nombre: str
    precio: float
    stock: int = 0
    etiquetas: list = field(default_factory=list)  # nunca [] directo

    def valor_inventario(self):
        return self.precio * self.stock

@dataclass(frozen=True)
class Coordenada:
    latitud: float
    longitud: float

def main():
    teclado = Producto("Teclado", 49.90, 10, ["oficina"])
    print(teclado)                     # Producto(nombre='Teclado', ...)
    print(teclado.valor_inventario())  # 499.0
    print(teclado == Producto("Teclado", 49.90, 10, ["oficina"]))  # True

    madrid = Coordenada(40.4168, -3.7038)
    print(madrid)
    # madrid.latitud = 0  -> FrozenInstanceError (inmutable)

if __name__ == "__main__":
    main()
