
# Proyecto Final - Programación Python
# Autora: Alejandra Griselda Zalazar
# Sistema de Gestión de Inventario
# Programa principal

import sqlite3
import base_datos as db
import productos as p


def mostrar_menu():
    """Muestra las opciones del menú principal."""

    print("\n" + "=" * 45)
    print("     SISTEMA DE GESTIÓN DE INVENTARIO")
    print("=" * 45)

    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Buscar producto por ID")
    print("6. Reporte de stock bajo")
    print("7. Buscar por nombre")
    print("8. Buscar por categoría")
    print("0. Salir")

    print("=" * 45)


def main():
    """Ejecuta el sistema de gestión de inventario."""

    # Crear la base de datos y la tabla
    try:
        db.inicializar()

    except sqlite3.Error as error:
        print(f"Error al iniciar la base de datos: {error}")
        return

    # Menú principal
    while True:

        mostrar_menu()

        opcion = input("Seleccioná una opción: ").strip()

        try:

            if opcion == "1":
                p.registrar_producto()

            elif opcion == "2":
                p.listar_productos()

            elif opcion == "3":
                p.actualizar_producto()

            elif opcion == "4":
                p.eliminar_producto()

            elif opcion == "5":
                p.buscar_producto()

            elif opcion == "6":
                p.reporte_stock()

            elif opcion == "7":
                p.buscar_por_nombre()

            elif opcion == "8":
                p.buscar_por_categoria()

            elif opcion == "0":
                print("\nGracias por utilizar el sistema.")
                print("Los datos permanecen guardados.")
                break

            else:
                print("\nOpción incorrecta. Intentá nuevamente.")

        except sqlite3.Error as error:
            print(f"\nError en la base de datos: {error}")

        except KeyboardInterrupt:
            print("\nOperación cancelada.")

        input("\nPresioná Enter para continuar...")


# Punto de entrada del programa
if __name__ == "__main__":
    main()


