"""
Comprensiones: crear listas/diccionarios/conjuntos en una línea.

Sintaxis:  [expresión for elemento in iterable if condición]
Son la forma idiomática (y rápida) de transformar y filtrar datos.
"""

def main():
    numeros = range(1, 11)

    cuadrados = [n ** 2 for n in numeros]
    print(cuadrados)                   # [1, 4, 9, ..., 100]

    pares = [n for n in numeros if n % 2 == 0]
    print(pares)                       # [2, 4, 6, 8, 10]

    # Con condición en la expresión (ternario)
    etiquetas = ["par" if n % 2 == 0 else "impar" for n in range(5)]
    print(etiquetas)

    # Diccionario por comprensión
    cuadrado_de = {n: n ** 2 for n in range(5)}
    print(cuadrado_de)                 # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

    # Conjunto por comprensión (sin duplicados)
    print({len(p) for p in ["sol", "luna", "mar", "rio"]})  # {3, 4}

    # Generador por comprensión: no crea la lista, ahorra memoria
    suma = sum(n ** 2 for n in range(1000))
    print(suma)

    # Aplanar una matriz
    matriz = [[1, 2], [3, 4], [5, 6]]
    print([x for fila in matriz for x in fila])  # [1, 2, 3, 4, 5, 6]

    # Consejo: si la comprensión se hace ilegible, usa un bucle normal.

if __name__ == "__main__":
    main()
