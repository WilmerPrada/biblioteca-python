"""
Métodos especiales (dunder): __str__, __repr__, __len__, __eq__,
__add__... Permiten que tus objetos se comporten como los tipos
integrados: imprimir, comparar, sumar, medir con len(), etc.
"""

class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):                 # texto para el usuario (print)
        return f"({self.x}, {self.y})"

    def __repr__(self):                # texto para depurar
        return f"Vector({self.x}, {self.y})"

    def __add__(self, otro):           # operador +
        return Vector(self.x + otro.x, self.y + otro.y)

    def __eq__(self, otro):            # operador ==
        return (self.x, self.y) == (otro.x, otro.y)

    def __len__(self):                 # len()
        return 2

    @property                          # atributo calculado de solo lectura
    def modulo(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    @classmethod                       # constructor alternativo
    def desde_lista(cls, datos):
        return cls(datos[0], datos[1])

    @staticmethod                      # función auxiliar sin self
    def es_valido(x, y):
        return isinstance(x, (int, float)) and isinstance(y, (int, float))

def main():
    v1, v2 = Vector(3, 4), Vector(1, 2)
    print(v1, repr(v1))                # (3, 4) Vector(3, 4)
    print(v1 + v2)                     # (4, 6)
    print(v1 == Vector(3, 4))          # True
    print(len(v1), v1.modulo)          # 2 5.0
    print(Vector.desde_lista([7, 8]))
    print(Vector.es_valido(1, "a"))    # False

if __name__ == "__main__":
    main()
