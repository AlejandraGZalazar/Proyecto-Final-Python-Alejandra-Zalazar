import sqlite3
from pathlib import Path
from contextlib import contextmanager

# Ubicación de la base de datos
RUTA_DB = Path(__file__).resolve().parent / "inventario.db"


@contextmanager
def conectar():
    """Establece y administra la conexión con SQLite."""

    conexion = sqlite3.connect(RUTA_DB)
    conexion.row_factory = sqlite3.Row

    try:
        yield conexion
        conexion.commit()

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()


def inicializar():
    """Crea la tabla productos si no existe."""

    with conectar() as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL CHECK(cantidad >= 0),
                precio REAL NOT NULL CHECK(precio >= 0),
                categoria TEXT
            )
        """)


def agregar(nombre, descripcion, cantidad, precio, categoria):
    """Registra un nuevo producto."""

    with conectar() as conexion:
        cursor = conexion.execute("""
            INSERT INTO productos
            (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        return cursor.lastrowid


def listar():
    """Obtiene todos los productos registrados."""

    with conectar() as conexion:
        return conexion.execute("""
            SELECT * FROM productos ORDER BY id
        """).fetchall()


def buscar(id_producto):
    """Busca un producto mediante su ID."""

    with conectar() as conexion:
        return conexion.execute("""
            SELECT * FROM productos WHERE id = ?
        """, (id_producto,)).fetchone()


def actualizar(id_producto, nombre, descripcion,
               cantidad, precio, categoria):
    """Actualiza los datos de un producto existente."""

    with conectar() as conexion:
        cursor = conexion.execute("""
            UPDATE productos
            SET nombre = ?, descripcion = ?, cantidad = ?,
                precio = ?, categoria = ?
            WHERE id = ?
        """, (nombre, descripcion, cantidad,
              precio, categoria, id_producto))

        return cursor.rowcount > 0


def eliminar(id_producto):
    """Elimina un producto mediante su ID."""

    with conectar() as conexion:
        cursor = conexion.execute("""
            DELETE FROM productos WHERE id = ?
        """, (id_producto,))

        return cursor.rowcount > 0


def stock_bajo(limite):
    """Obtiene productos con stock igual o inferior al límite."""

    with conectar() as conexion:
        return conexion.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad, id
        """, (limite,)).fetchall()


def buscar_nombre(nombre):
    """Busca productos por nombre."""

    with conectar() as conexion:
        return conexion.execute("""
            SELECT * FROM productos WHERE nombre LIKE ?
            ORDER BY id
        """, ("%" + nombre + "%",)).fetchall()


def buscar_categoria(categoria):
    """Busca productos por categoría."""

    with conectar() as conexion:
        return conexion.execute("""
            SELECT * FROM productos WHERE categoria LIKE ?
            ORDER BY id
        """, ("%" + categoria + "%",)).fetchall()


# Permite comprobar la creación de la base de datos
if __name__ == "__main__":
    inicializar()
    print("Base de datos creada correctamente.")