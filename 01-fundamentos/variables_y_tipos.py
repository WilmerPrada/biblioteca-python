"""
Variables y tipos de datos en Python.

Una variable es un nombre que guarda un valor. Python deduce el tipo
automáticamente (tipado dinámico): no hay que declararlo.

Tipos básicos:
    int    -> números enteros          (42)
    float  -> números decimales        (3.14)
    str    -> texto                    ("hola")
    bool   -> verdadero / falso        (True, False)
    None   -> ausencia de valor
"""

def main():
    nombre = "Wilmer"          # str
    edad = 32                  # int
    altura = 1.75              # float
    es_programador = True      # bool
    apodo = None               # NoneType

    # type() devuelve el tipo de un valor
    print(nombre, type(nombre))        # Wilmer <class 'str'>
    print(edad, type(edad))            # 32 <class 'int'>
    print(altura, type(altura))        # 1.75 <class 'float'>
    print(es_programador, type(es_programador))  # True <class 'bool'>
    print(apodo, type(apodo))          # None <class 'NoneType'>

    # Asignación múltiple y reasignación (el tipo puede cambiar)
    x, y = 10, 20
    x, y = y, x                # intercambio sin variable temporal
    print(x, y)                # 20 10

    # Conversión de tipos (casting)
    print(int("42") + 8)       # 50
    print(float("3.5") * 2)    # 7.0
    print(str(2026) + " es el año")  # 2026 es el año
    print(bool(0), bool("hola"))     # False True

    # Constantes: por convención, en MAYÚSCULAS (Python no las bloquea)
    PI = 3.14159
    print("Área de un círculo r=2:", PI * 2 ** 2)

    # Errores comunes:
    #   int("hola")   -> ValueError
    #   "edad: " + 32 -> TypeError (hay que convertir con str())

if __name__ == "__main__":
    main()
