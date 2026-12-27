"""
Argumentos de funciones: posicionales, con nombre, por defecto,
*args (tupla de extras) y **kwargs (diccionario de extras con nombre).
"""

def presentar(nombre, ciudad="Madrid", profesion="programador"):
    return f"{nombre}, {profesion} en {ciudad}"

def sumar_todos(*numeros):
    """*args recoge cualquier cantidad de argumentos en una tupla."""
    return sum(numeros)

def crear_usuario(**datos):
    """**kwargs recoge argumentos con nombre en un diccionario."""
    return datos

def main():
    print(presentar("Wilmer"))
    print(presentar("Ana", "Getafe"))
    print(presentar("Luis", profesion="docente"))   # por nombre

    print(sumar_todos(1, 2, 3))        # 6
    print(sumar_todos())               # 0

    print(crear_usuario(nombre="Ana", edad=30, activo=True))

    # Desempaquetar al llamar: * para listas, ** para diccionarios
    valores = [4, 5, 6]
    print(sumar_todos(*valores))       # 15
    datos = {"nombre": "Eva", "ciudad": "Toledo"}
    print(presentar(**datos))

    # Error común: usar una lista como valor por defecto.
    # def f(x, lista=[]):  -> la lista se comparte entre llamadas.
    # Correcto:
    def agregar(valor, lista=None):
        if lista is None:
            lista = []
        lista.append(valor)
        return lista
    print(agregar(1), agregar(2))      # [1] [2]

if __name__ == "__main__":
    main()
