"""
SQLite con sqlite3: base de datos en un archivo, sin servidor.

CRUD completo: Create (INSERT), Read (SELECT), Update, Delete.
REGLA DE ORO: usa siempre parámetros (?) en las consultas, nunca
concatenes texto del usuario (evita la inyección SQL).
"""
import sqlite3

def main():
    # ":memory:" crea la BD en RAM (ideal para practicar);
    # para guardarla usa un nombre: sqlite3.connect("datos.db")
    conexion = sqlite3.connect(":memory:")
    conexion.row_factory = sqlite3.Row     # filas accesibles por nombre
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER DEFAULT 0
        )
    """)

    # CREATE
    productos = [("Teclado", 49.90, 10), ("Ratón", 19.95, 25), ("Monitor", 149.00, 5)]
    cursor.executemany(
        "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)", productos)
    conexion.commit()

    # READ
    print("Todos los productos:")
    for fila in cursor.execute("SELECT * FROM productos ORDER BY precio"):
        print(f"  {fila['id']}: {fila['nombre']} - {fila['precio']:.2f} € (stock {fila['stock']})")

    barato = cursor.execute(
        "SELECT nombre FROM productos WHERE precio < ?", (50,)).fetchall()
    print("Por menos de 50 €:", [f["nombre"] for f in barato])

    # UPDATE
    cursor.execute("UPDATE productos SET stock = stock - 1 WHERE nombre = ?", ("Teclado",))
    # DELETE
    cursor.execute("DELETE FROM productos WHERE stock = 0")
    conexion.commit()

    total = cursor.execute("SELECT COUNT(*), SUM(precio * stock) FROM productos").fetchone()
    print(f"Productos: {total[0]}, valor del inventario: {total[1]:.2f} €")

    conexion.close()

if __name__ == "__main__":
    main()
