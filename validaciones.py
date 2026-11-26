
# Proyecto Final - Programación Python
# Autora: Alejandra Griselda Zalazar
# Módulo de validaciones

import math


def texto_obligatorio(mensaje):
    """Solicita un texto que no puede estar vacío."""

    while True:
        valor = input(mensaje).strip()

        if valor:
            return valor

        print("Error: este campo no puede estar vacío.")


def entero(mensaje, minimo=0):
    """Valida el ingreso de números enteros."""

    while True:
        try:
            valor = int(input(mensaje))

            if valor >= minimo:
                return valor

            print(f"Error: ingresá un número mayor o igual a {minimo}.")

        except ValueError:
            print("Error: ingresá un número entero válido.")


def decimal(mensaje, minimo=0):
    """Valida el ingreso de números decimales."""

    while True:
        try:
            entrada = input(mensaje).replace(",", ".")
            valor = float(entrada)

            if math.isfinite(valor) and valor >= minimo:
                return valor

            print(f"Error: ingresá un número válido mayor o igual a {minimo}.")

        except ValueError:
            print("Error: ingresá un número válido.")


def confirmar(mensaje):
    """Solicita una confirmación al usuario."""

    while True:
        respuesta = input(mensaje).strip().lower()

        if respuesta in ("s", "si", "sí"):
            return True

        elif respuesta in ("n", "no"):
            return False

        else:
            print("Ingresá S para confirmar o N para cancelar.")
