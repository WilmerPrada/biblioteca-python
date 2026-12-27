"""
Flask: microframework web para crear sitios y APIs en Python.

Instalación:  pip install flask
Ejecución:    python flask_ejemplo.py   (servidor en http://127.0.0.1:5000)

Conceptos: rutas con @app.route, parámetros en la URL, métodos HTTP,
respuestas JSON con jsonify y plantillas HTML con render_template.
"""

try:
    from flask import Flask, jsonify, request
except ImportError:  # permite leer el archivo sin tener Flask instalado
    Flask = None

if Flask is not None:
    app = Flask(__name__)

    productos = [
        {"id": 1, "nombre": "Teclado", "precio": 49.90},
        {"id": 2, "nombre": "Ratón", "precio": 19.95},
    ]

    @app.route("/")
    def inicio():
        return "<h1>Hola desde Flask</h1><p>Prueba /api/productos</p>"

    @app.route("/saludo/<nombre>")
    def saludo(nombre):
        return f"<p>Hola, {nombre}</p>"

    @app.route("/api/productos", methods=["GET"])
    def listar_productos():
        return jsonify(productos)

    @app.route("/api/productos", methods=["POST"])
    def crear_producto():
        datos = request.get_json(force=True)
        nuevo = {"id": len(productos) + 1,
                 "nombre": datos["nombre"], "precio": datos["precio"]}
        productos.append(nuevo)
        return jsonify(nuevo), 201

    @app.errorhandler(404)
    def no_encontrado(error):
        return jsonify({"error": "Ruta no encontrada"}), 404

def main():
    if Flask is None:
        print("Instala Flask con: pip install flask")
        return
    print("Arrancando en http://127.0.0.1:5000 (Ctrl+C para parar)")
    app.run(debug=True)

if __name__ == "__main__":
    main()
