"""
Archivos de texto: leer y escribir con open() y el bloque with.

with cierra el archivo automáticamente aunque haya errores.
Modos: "r" leer, "w" escribir (sobrescribe), "a" añadir al final.
Usa siempre encoding="utf-8" para acentos y eñes.
"""
import tempfile
from pathlib import Path

def main():
    # Usamos una carpeta temporal para que el ejemplo no deje basura
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "notas.txt"

        with open(ruta, "w", encoding="utf-8") as f:
            f.write("Primera línea\n")
            f.writelines(["Segunda línea\n", "Tercera línea\n"])

        with open(ruta, "a", encoding="utf-8") as f:
            f.write("Línea añadida al final\n")

        with open(ruta, encoding="utf-8") as f:
            contenido = f.read()
        print(contenido)

        with open(ruta, encoding="utf-8") as f:
            lineas = [linea.strip() for linea in f]
        print(lineas)

        print("Existe:", ruta.exists(), "| Tamaño:", ruta.stat().st_size, "bytes")

if __name__ == "__main__":
    main()
