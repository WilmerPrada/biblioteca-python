"""
random: números y elecciones aleatorias.

Útil para juegos, sorteos y datos de prueba. Para seguridad
(contraseñas, tokens) usa el módulo secrets, no random.
"""
import random

def main():
    random.seed(42)                    # semilla: resultados reproducibles

    print(random.randint(1, 6))        # dado: entero entre 1 y 6
    print(round(random.uniform(0, 1), 3))   # decimal entre 0 y 1
    print(random.choice(["rojo", "verde", "azul"]))   # un elemento
    print(random.sample(range(1, 50), 6))             # 6 sin repetir

    cartas = ["as", "rey", "reina", "jota"]
    random.shuffle(cartas)             # baraja en el sitio
    print(cartas)

    # Simulación: lanzar un dado 1000 veces
    tiradas = [random.randint(1, 6) for _ in range(1000)]
    print("Seises en 1000 tiradas:", tiradas.count(6))

if __name__ == "__main__":
    main()
