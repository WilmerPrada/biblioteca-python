"""
Listas (list): colección ordenada y MUTABLE de elementos.

Se crean con corchetes. Admiten duplicados y tipos mezclados.
"""

def main():
    compras = ["pan", "leche", "huevos"]
    print(compras[0], compras[-1])     # pan huevos
    print(compras[1:])                 # ['leche', 'huevos']

    compras.append("queso")            # añade al final
    compras.insert(0, "fruta")         # añade en una posición
    compras.extend(["cafe", "te"])     # añade varios
    print(compras)

    compras.remove("te")               # borra por valor (error si no existe)
    ultimo = compras.pop()             # quita y devuelve el último
    print("Quitado:", ultimo)
    del compras[0]                     # borra por índice
    print(compras)

    print(len(compras), "leche" in compras)
    print(compras.index("leche"))      # posición de un elemento
    print(compras.count("pan"))        # cuántas veces aparece

    numeros = [5, 2, 8, 1]
    numeros.sort()                     # ordena la lista en el sitio
    print(numeros)                     # [1, 2, 5, 8]
    print(sorted(numeros, reverse=True))  # copia ordenada al revés
    numeros.reverse()
    print(numeros)

    # Copiar una lista: con [:] o .copy() (asignar = comparte la misma lista)
    copia = compras.copy()
    copia.append("extra")
    print(len(compras), len(copia))    # la original no cambia

    # Funciones útiles con listas de números
    notas = [7, 8, 9, 6]
    print(sum(notas), min(notas), max(notas), sum(notas) / len(notas))

if __name__ == "__main__":
    main()
