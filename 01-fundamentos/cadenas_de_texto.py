"""
Cadenas de texto (str) en Python.

Las cadenas son inmutables: cada método devuelve una cadena NUEVA.
Se pueden indexar (desde 0, y con negativos desde el final) y cortar
con [inicio:fin:paso].
"""

def main():
    texto = "Python es genial"
    print(texto[0], texto[-1])        # P l
    print(texto[0:6])                 # Python
    print(texto[::-1])                # laineg se nohtyP (invertida)
    print(len(texto))                 # 16

    # Métodos más usados
    print(texto.upper())              # PYTHON ES GENIAL
    print(texto.lower())              # python es genial
    print("  hola  ".strip())         # hola (sin espacios extremos)
    print(texto.replace("genial", "poderoso"))  # Python es poderoso
    print(texto.split())              # ['Python', 'es', 'genial']
    print("-".join(["a", "b", "c"]))  # a-b-c
    print(texto.startswith("Py"), texto.endswith("al"))  # True True
    print(texto.find("es"))           # 7 (posición; -1 si no está)
    print("123".isdigit(), "abc".isalpha())  # True True

    # f-strings: la forma moderna de formatear
    nombre, precio = "teclado", 49.9
    print(f"El {nombre} cuesta {precio:.2f} €")   # El teclado cuesta 49.90 €
    print(f"{1234567:,}")                          # 1,234,567
    print(f"{0.856:.1%}")                          # 85.6%

    # Concatenar y repetir
    print("ja" * 3)                   # jajaja
    print("Hola " + nombre)           # Hola teclado

    # Error común: texto[0] = "p" -> TypeError (las cadenas no se modifican)

if __name__ == "__main__":
    main()
