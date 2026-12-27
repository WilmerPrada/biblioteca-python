"""
Decoradores: funciones que envuelven a otra para añadir comportamiento
sin modificar su código (registro, tiempos, permisos, caché...).

Se aplican con @nombre_decorador encima de la función.
"""
import functools
import time

def registrar(funcion):
    """Decorador que anuncia cada llamada."""
    @functools.wraps(funcion)          # conserva nombre y docstring
    def envoltura(*args, **kwargs):
        print(f"Llamando a {funcion.__name__}{args}")
        resultado = funcion(*args, **kwargs)
        print(f"-> devuelve {resultado}")
        return resultado
    return envoltura

def cronometrar(funcion):
    @functools.wraps(funcion)
    def envoltura(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = funcion(*args, **kwargs)
        print(f"{funcion.__name__} tardó {time.perf_counter() - inicio:.4f}s")
        return resultado
    return envoltura

@registrar
def sumar(a, b):
    return a + b

@cronometrar
@functools.lru_cache(maxsize=None)     # caché: no repite cálculos
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def main():
    print(sumar(3, 4))
    print(fibonacci(30))               # rápido gracias a la caché

if __name__ == "__main__":
    main()
