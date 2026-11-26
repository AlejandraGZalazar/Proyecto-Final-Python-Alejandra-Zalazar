
# Proyecto Final - Programación Python
# Autora: Alejandra Griselda Zalazar
# Pruebas automatizadas

import unittest
import tempfile
import sqlite3
from pathlib import Path
import base_datos as db


class TestInventario(unittest.TestCase):

    def setUp(self):
        """Crea una base de datos temporal para cada prueba."""

        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta_original = db.RUTA_DB

        db.RUTA_DB = Path(self.carpeta.name) / "test.db"

        db.inicializar()

        self.id_producto = db.agregar(
            "Vestido", "Lino", 5, 35000, "Indumentaria"
        )

    def tearDown(self):
        """Restaura la base original y elimina los datos de prueba."""

        db.RUTA_DB = self.ruta_original
        self.carpeta.cleanup()

    def test_registrar_producto(self):
        producto = db.buscar(self.id_producto)
        self.assertEqual(producto["nombre"], "Vestido")

    def test_listar_productos(self):
        self.assertEqual(len(db.listar()), 1)

    def test_actualizar_producto(self):
        db.actualizar(
            self.id_producto, "Vestido premium",
            "Lino", 10, 40000, "Indumentaria"
        )

        producto = db.buscar(self.id_producto)

        self.assertEqual(producto["cantidad"], 10)
        self.assertEqual(producto["precio"], 40000)

    def test_eliminar_producto(self):
        db.eliminar(self.id_producto)
        self.assertIsNone(db.buscar(self.id_producto))

    def test_buscar_id_inexistente(self):
        self.assertIsNone(db.buscar(9999))

    def test_stock_bajo(self):
        productos = db.stock_bajo(5)
        self.assertEqual(len(productos), 1)

    def test_stock_superior_al_limite(self):
        productos = db.stock_bajo(4)
        self.assertEqual(len(productos), 0)

    def test_buscar_nombre(self):
        productos = db.buscar_nombre("Vestido")
        self.assertEqual(len(productos), 1)

    def test_buscar_categoria(self):
        productos = db.buscar_categoria("Indumentaria")
        self.assertEqual(len(productos), 1)

    def test_cantidad_negativa(self):
        with self.assertRaises(sqlite3.IntegrityError):
            db.agregar(
                "Saco", "Jacquard", -5, 45000, "Indumentaria"
            )


if __name__ == "__main__":
    unittest.main()
