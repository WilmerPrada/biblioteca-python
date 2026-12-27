"""
Funciones lambda y de orden superior.

lambda crea funciones pequeñas de una línea: lambda x: x * 2
Las funciones son objetos: se pueden guardar en variables y pasar
como argumento a otras funciones (map, filter, sorted con key...).
"""

def main():
    doble = lambda x: x * 2
    print(doble(21))                   # 42

    numeros = [1, 2, 3, 4, 5, 6]
    print(list(map(lambda n: n ** 2, numeros)))        # cuadrados
    print(list(filter(lambda n: n % 2 == 0, numeros))) # pares

    # sorted con key: ordenar por un criterio
    personas = [("Ana", 30), ("Luis", 25), ("Eva", 35)]
    print(sorted(personas, key=lambda p: p[1]))        # por edad
    palabras = ["python", "sol", "programación"]
    print(sorted(palabras, key=len))                   # por longitud

    # Función que devuelve otra función (clausura / closure)
    def multiplicador(factor):
        return lambda n: n * factor
    por_tres = multiplicador(3)
    print(por_tres(10))                # 30

    # Consejo: si la lambda necesita más de una expresión, usa def.

if __name__ == "__main__":
    main()
