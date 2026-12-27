"""
JSON: el formato estándar para intercambiar datos (APIs, configuración).

json.dumps()  -> objeto Python a texto JSON
json.loads()  -> texto JSON a objeto Python
json.dump() / json.load() -> lo mismo pero con archivos
"""
import json
import tempfile
from pathlib import Path

def main():
    datos = {
        "nombre": "Wilmer",
        "ciudad": "Madrid",
        "habilidades": ["Python", "Flask", "SQLite"],
        "activo": True,
        "edad": 32,
    }

    texto = json.dumps(datos, ensure_ascii=False, indent=2)
    print(texto)

    recuperado = json.loads(texto)
    print(recuperado["habilidades"][0])     # Python

    # Guardar y leer de un archivo
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "datos.json"
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        with open(ruta, encoding="utf-8") as f:
            print(json.load(f)["ciudad"])   # Madrid

    # Correspondencia: dict<->objeto, list<->array, True<->true, None<->null

if __name__ == "__main__":
    main()
