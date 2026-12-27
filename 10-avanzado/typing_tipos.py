"""
typing: anotaciones de tipos para código más claro y seguro.

No cambian la ejecución, pero los editores y herramientas como mypy
detectan errores antes de ejecutar. Sintaxis moderna (3.10+):
list[int], dict[str, int], int | None (opcional).
"""
from typing import Optional

def promedio(notas: list[float]) -> float:
    return sum(notas) / len(notas) if notas else 0.0

def buscar_usuario(usuarios: dict[int, str], id_usuario: int) -> Optional[str]:
    return usuarios.get(id_usuario)

def formatear_precio(precio: float, moneda: str = "€") -> str:
    return f"{precio:.2f} {moneda}"

def main():
    print(promedio([7.5, 8.0, 9.5]))           # 8.333...
    print(buscar_usuario({1: "Ana"}, 1))       # Ana
    print(buscar_usuario({1: "Ana"}, 99))      # None
    print(formatear_precio(49.9))              # 49.90 €

    # Variables anotadas
    nombres: list[str] = ["Ana", "Luis"]
    activo: bool = True
    print(nombres, activo)

if __name__ == "__main__":
    main()
