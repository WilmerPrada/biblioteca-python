"""
Generadores: producen valores uno a uno con yield, sin guardar
toda la secuencia en memoria. Ideales para datos grandes o infinitos.
"""

def cuenta_atras(n):
    while n > 0:
        yield n                        # pausa aquí y entrega el valor
        n -= 1

def fibonacci():
    """Generador infinito de la secuencia de Fibonacci."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def main():
    print(list(cuenta_atras(5)))       # [5, 4, 3, 2, 1]

    gen = cuenta_atras(3)
    print(next(gen), next(gen))       # 3 2 (avanza paso a paso)

    # Tomar solo los primeros 10 de un generador infinito
    fib = fibonacci()
    print([next(fib) for _ in range(10)])  # [0,1,1,2,3,5,8,13,21,34]

    # Expresión generadora: como una comprensión pero perezosa
    cuadrados = (n ** 2 for n in range(1000000))
    print(sum(cuadrados))              # sin crear una lista gigante

if __name__ == "__main__":
    main()
