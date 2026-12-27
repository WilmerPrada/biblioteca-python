"""
Conjuntos (set): colección SIN duplicados y sin orden.

Perfectos para eliminar repetidos y para operaciones matemáticas:
unión |, intersección &, diferencia -, diferencia simétrica ^.
"""

def main():
    numeros = {1, 2, 2, 3, 3, 3}
    print(numeros)                     # {1, 2, 3} (sin duplicados)

    # Eliminar duplicados de una lista
    palabras = ["sol", "luna", "sol", "mar", "luna"]
    print(sorted(set(palabras)))       # ['luna', 'mar', 'sol']

    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(a | b)                       # unión:        {1,2,3,4,5,6}
    print(a & b)                       # intersección: {3, 4}
    print(a - b)                       # diferencia:   {1, 2}
    print(a ^ b)                       # simétrica:    {1, 2, 5, 6}

    a.add(10)
    a.discard(99)                      # no da error si no existe
    print(10 in a, len(a))             # True 5

    print({1, 2}.issubset(a))          # True (subconjunto)

    # frozenset: conjunto inmutable, usable como clave de diccionario
    fijo = frozenset([1, 2, 3])
    print(fijo)

    # Nota: {} crea un diccionario vacío; un conjunto vacío es set().

if __name__ == "__main__":
    main()
