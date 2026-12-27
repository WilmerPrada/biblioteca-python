"""
os y pathlib: trabajar con rutas, carpetas y variables de entorno.

pathlib (Path) es la forma moderna y legible de manejar rutas.
"""
import os
from pathlib import Path

def main():
    actual = Path.cwd()
    print("Carpeta actual:", actual.name)
    print("Carpeta del usuario:", Path.home().name)

    ruta = Path("proyectos") / "python" / "app.py"   # une con /
    print(ruta)                        # proyectos/python/app.py
    print(ruta.name, ruta.suffix, ruta.parent)       # app.py .py proyectos/python
    print(ruta.stem)                   # app (nombre sin extensión)

    # Listar archivos .py de la carpeta actual (si los hay)
    print("Archivos .py aquí:", len(list(actual.glob("*.py"))))

    # Variables de entorno (nunca guardes claves en el código)
    print("Usuario del sistema:", os.environ.get("USER", "desconocido"))
    print("Separador de rutas:", os.sep)

    # Crear carpetas de forma segura:
    # Path("nueva_carpeta").mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    main()
