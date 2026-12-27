"""
collections: estructuras especiales muy prácticas.

Counter    -> contar elementos
defaultdict-> diccionario con valor por defecto automático
deque      -> cola eficiente por ambos extremos
namedtuple -> tupla con campos con nombre
"""
from collections import Counter, defaultdict, deque, namedtuple

def main():
    # Counter: contar palabras
    palabras = "python es genial y python es rápido".split()
    conteo = Counter(palabras)
    print(conteo.most_common(2))       # [('python', 2), ('es', 2)]

    # defaultdict: agrupar sin comprobar si la clave existe
    por_inicial = defaultdict(list)
    for nombre in ["Ana", "Alberto", "Bea", "Bruno"]:
        por_inicial[nombre[0]].append(nombre)
    print(dict(por_inicial))

    # deque: cola (añadir/quitar por ambos lados es rápido)
    cola = deque(["primero", "segundo"])
    cola.append("tercero")
    cola.appendleft("cero")
    print(cola.popleft(), list(cola))  # cero ['primero', 'segundo', 'tercero']

    # namedtuple: datos con nombre, inmutables y ligeros
    Punto = namedtuple("Punto", ["x", "y"])
    p = Punto(3, 4)
    print(p.x, p.y, p)

if __name__ == "__main__":
    main()
