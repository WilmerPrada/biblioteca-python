"""
Diccionarios (dict): pares clave -> valor.

Acceso rapidísimo por clave. Las claves deben ser inmutables
(texto, números, tuplas). Desde Python 3.7 conservan el orden de inserción.
"""

def main():
    persona = {"nombre": "Wilmer", "ciudad": "Madrid", "edad": 32}
    print(persona["nombre"])           # Wilmer
    print(persona.get("telefono", "sin teléfono"))  # valor por defecto

    persona["profesion"] = "Desarrollador Python"   # añadir
    persona["edad"] = 33                            # modificar
    del persona["ciudad"]                           # borrar
    print(persona)

    print(list(persona.keys()))
    print(list(persona.values()))
    print("nombre" in persona)         # True

    # Recorrer clave y valor
    for clave, valor in persona.items():
        print(f"{clave}: {valor}")

    # setdefault: crea la clave solo si no existe
    conteo = {}
    for letra in "banana":
        conteo[letra] = conteo.get(letra, 0) + 1
    print(conteo)                      # {'b': 1, 'a': 3, 'n': 2}

    # Fusionar diccionarios (Python 3.9+)
    base = {"a": 1, "b": 2}
    extra = {"b": 20, "c": 3}
    print(base | extra)                # {'a': 1, 'b': 20, 'c': 3}

    # Diccionario anidado (muy común en APIs y JSON)
    usuario = {"id": 1, "perfil": {"nombre": "Ana", "activo": True}}
    print(usuario["perfil"]["nombre"])

    # Error común: persona["no_existe"] -> KeyError; usa .get()

if __name__ == "__main__":
    main()
