
# Proyecto Final - Programación Python
# Autora: Alejandra Griselda Zalazar
# Módulo de gestión de productos

import base_datos as db
from validaciones import texto_obligatorio, entero, decimal, confirmar


def mostrar_productos(productos):
    """Muestra los datos de los productos."""

    if not productos:
        print("\nNo se encontraron productos.")
        return

    for producto in productos:
        print("-" * 45)
        print(f"ID: {producto['id']}")
        print(f"Nombre: {producto['nombre']}")
        print(f"Descripción: {producto['descripcion']}")
        print(f"Cantidad: {producto['cantidad']}")
        print(f"Precio: ${producto['precio']:.2f}")
        print(f"Categoría: {producto['categoria']}")

    print("-" * 45)
    print(f"Total de productos encontrados: {len(productos)}")


def solicitar_datos():
    """Solicita y valida los datos de un producto."""

    nombre = texto_obligatorio("Nombre: ")
    descripcion = input("Descripción: ").strip()
    cantidad = entero("Cantidad: ")
    precio = decimal("Precio: $")
    categoria = input("Categoría: ").strip()

    return nombre, descripcion, cantidad, precio, categoria


def registrar_producto():
    """Registra un nuevo producto."""

    print("\n=== REGISTRAR PRODUCTO ===")

    nombre, descripcion, cantidad, precio, categoria = solicitar_datos()

    id_producto = db.agregar(
        nombre, descripcion, cantidad, precio, categoria
    )

    print("\nProducto registrado correctamente.")
    print(f"ID asignado: {id_producto}")


def listar_productos():
    """Muestra todos los productos registrados."""

    print("\n=== LISTADO DE PRODUCTOS ===")

    productos = db.listar()
    mostrar_productos(productos)


def actualizar_producto():
    """Modifica un producto mediante su ID."""

    print("\n=== ACTUALIZAR PRODUCTO ===")

    id_producto = entero("Ingresá el ID del producto: ", 1)
    producto = db.buscar(id_producto)

    if producto is None:
        print("El producto no existe.")
        return

    print("\nDatos actuales:")
    mostrar_productos([producto])

    print("\nIngresá los nuevos datos:")

    nombre, descripcion, cantidad, precio, categoria = solicitar_datos()

    resultado = db.actualizar(
        id_producto, nombre, descripcion,
        cantidad, precio, categoria
    )

    if resultado:
        print("Producto actualizado correctamente.")
    else:
        print("No se pudo actualizar el producto.")


def eliminar_producto():
    """Elimina un producto mediante su ID."""

    print("\n=== ELIMINAR PRODUCTO ===")

    id_producto = entero("Ingresá el ID del producto: ", 1)
    producto = db.buscar(id_producto)

    if producto is None:
        print("El producto no existe.")
        return

    mostrar_productos([producto])

    if confirmar("¿Confirmás la eliminación? (S/N): "):
        if db.eliminar(id_producto):
            print("Producto eliminado correctamente.")
        else:
            print("No se pudo eliminar el producto.")
    else:
        print("Eliminación cancelada.")


def buscar_producto():
    """Busca un producto mediante su ID."""

    print("\n=== BUSCAR PRODUCTO POR ID ===")

    id_producto = entero("Ingresá el ID del producto: ", 1)
    producto = db.buscar(id_producto)

    if producto is None:
        print("El producto no existe.")
    else:
        mostrar_productos([producto])


def reporte_stock():
    """Genera un reporte de productos con stock bajo."""

    print("\n=== REPORTE DE STOCK BAJO ===")

    limite = entero("Ingresá el límite de stock: ")

    productos = db.stock_bajo(limite)

    print(f"\nProductos con cantidad igual o inferior a {limite}:")

    mostrar_productos(productos)


def buscar_por_nombre():
    """Busca productos por nombre."""

    print("\n=== BUSCAR POR NOMBRE ===")

    nombre = texto_obligatorio("Ingresá el nombre: ")

    mostrar_productos(db.buscar_nombre(nombre))


def buscar_por_categoria():
    """Busca productos por categoría."""

    print("\n=== BUSCAR POR CATEGORÍA ===")

    categoria = texto_obligatorio("Ingresá la categoría: ")

    mostrar_productos(db.buscar_categoria(categoria))
