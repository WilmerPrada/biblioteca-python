"""
Tuplas (tuple): colección ordenada e INMUTABLE.

Ideales para datos que no deben cambiar (coordenadas, fechas) y como
claves de diccionario. Ocupan menos memoria que las listas.
"""

def main():
    punto = (10, 20)
    print(punto[0], punto[1], len(punto))   # 10 20 2

    # Desempaquetado: asignar cada elemento a una variable
    x, y = punto
    print(x, y)

    # Tupla de un solo elemento: la coma es obligatoria
    uno = (5,)
    print(type(uno), type((5)))        # tuple / int (sin coma no es tupla)

    # Intercambio de variables usando tuplas
    a, b = 1, 2
    a, b = b, a
    print(a, b)                        # 2 1

    # Las funciones pueden devolver varias valores como tupla
    def dividir(a, b):
        return a // b, a % b           # cociente y resto
    cociente, resto = dividir(17, 5)
    print(cociente, resto)             # 3 2

    # Desempaquetado con * (recoge el resto en una lista)
    primero, *resto = (1, 2, 3, 4)
    print(primero, resto)              # 1 [2, 3, 4]

    print(punto.count(10), punto.index(20))

    # Error común: punto[0] = 99 -> TypeError (inmutable)

if __name__ == "__main__":
    main()
