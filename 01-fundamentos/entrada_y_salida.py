"""
Entrada y salida: print() e input().

print() muestra datos en pantalla. input() lee lo que escribe el usuario
y SIEMPRE devuelve texto (str): hay que convertirlo si se quiere un número.
"""

def main():
    # print con varios valores y separador personalizado
    print("Python", "3.13", sep=" - ")        # Python - 3.13
    print("sin salto", end=" ")
    print("de línea")                          # sin salto de línea

    # En un programa interactivo sería:
    #   nombre = input("¿Cómo te llamas? ")
    #   edad = int(input("¿Cuántos años tienes? "))
    # Aquí usamos valores fijos para que el ejemplo se ejecute solo:
    nombre = "Wilmer"
    edad_texto = "32"
    edad = int(edad_texto)                     # conversión necesaria
    print(f"Hola {nombre}, el año que viene tendrás {edad + 1}")

    # Validar la entrada antes de convertir
    entrada = "25"
    if entrada.isdigit():
        print("Número válido:", int(entrada))
    else:
        print("Eso no es un número")

    # Error común: sumar input() sin convertir -> "2" + "3" = "23"

if __name__ == "__main__":
    main()
