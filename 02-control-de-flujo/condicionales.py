"""
Condicionales: if / elif / else.

Python usa la INDENTACIÓN (4 espacios) para agrupar bloques, no llaves.
Valores que se consideran falsos: False, None, 0, 0.0, "", [], {}, set().
"""

def clasificar_nota(nota):
    if nota >= 9:
        return "Sobresaliente"
    elif nota >= 7:
        return "Notable"
    elif nota >= 5:
        return "Aprobado"
    else:
        return "Suspenso"

def main():
    for nota in (9.5, 7.2, 5.0, 3.8):
        print(nota, "->", clasificar_nota(nota))

    # Condiciones combinadas
    edad, tiene_carnet = 20, True
    if edad >= 18 and tiene_carnet:
        print("Puede conducir")
    elif edad >= 18:
        print("Mayor de edad, pero sin carnet")
    else:
        print("Menor de edad")

    # Operador ternario: valor_si / valor_no en una línea
    estado = "adulto" if edad >= 18 else "menor"
    print(estado)                              # adulto

    # Comprobar si algo está vacío
    lista = []
    if not lista:
        print("La lista está vacía")

    # match (Python 3.10+): alternativa limpia a muchos elif
    dia = "sabado"
    match dia:
        case "sabado" | "domingo":
            print("Fin de semana")
        case _:
            print("Día laboral")

if __name__ == "__main__":
    main()
