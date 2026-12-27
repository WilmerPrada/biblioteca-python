"""
FastAPI: framework web moderno, rápido y con documentación automática.

Instalación:  pip install fastapi uvicorn
Ejecución:    uvicorn fastapi_ejemplo:app --reload
Docs auto:    http://127.0.0.1:8000/docs

Ventajas: validación automática con Pydantic, tipos de Python y
soporte nativo de async/await.
"""

try:
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel
except ImportError:
    FastAPI = None

if FastAPI is not None:
    app = FastAPI(title="API de ejemplo")

    class Producto(BaseModel):
        nombre: str
        precio: float
        stock: int = 0

    productos = [{"id": 1, "nombre": "Teclado", "precio": 49.90, "stock": 10}]

    @app.get("/")
    def inicio():
        return {"mensaje": "Hola desde FastAPI"}

    @app.get("/productos")
    def listar():
        return productos

    @app.get("/productos/{producto_id}")
    def obtener(producto_id: int):
        for p in productos:
            if p["id"] == producto_id:
                return p
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    @app.post("/productos", status_code=201)
    def crear(producto: Producto):
        nuevo = {"id": len(productos) + 1, **producto.model_dump()}
        productos.append(nuevo)
        return nuevo

def main():
    if FastAPI is None:
        print("Instala FastAPI con: pip install fastapi uvicorn")
        return
    print("Ejecuta: uvicorn fastapi_ejemplo:app --reload")
    print("Documentación automática en http://127.0.0.1:8000/docs")

if __name__ == "__main__":
    main()
