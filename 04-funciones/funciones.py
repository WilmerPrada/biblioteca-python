"""
Funciones: bloques de código reutilizables con def.

Buenas prácticas: nombres descriptivos en snake_case, una sola
responsabilidad por función y docstring explicando qué hace.
"""

def saludar(nombre):
    """Devuelve un saludo personalizado."""
    return f"Hola, {nombre}"

def area_rectangulo(base, altura):
    """Calcula el área de un rectángulo."""
    return base * altura

def es_par(numero):
    return numero % 2 == 0

def main():
    print(saludar("Wilmer"))           # Hola, Wilmer
    print(area_rectangulo(5, 3))       # 15
    print(es_par(10), es_par(7))       # True False

    # Una función sin return devuelve None
    def avisar():
        print("Aviso importante")
    resultado = avisar()
    print(resultado)                   # None

    # Alcance (scope): las variables internas no salen de la función
    x = 10
    def cambiar():
        x = 99                         # variable local, no toca la de fuera
        return x
    print(cambiar(), x)                # 99 10

    # Anotaciones de tipos (opcionales, ayudan a leer y a los editores)
    def sumar(a: int, b: int) -> int:
        return a + b
    print(sumar(2, 3))

if __name__ == "__main__":
    main()
