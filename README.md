
# Sistema de Gestión de Inventario

## Proyecto Final – Programación Avanzada en Python

**Autora:** Alejandra Griselda Zalazar  
**Año:** 2026  
**Lenguaje:** Python  
**Base de datos:** SQLite  

---

## 1. Descripción del proyecto

El presente proyecto consiste en el desarrollo de un Sistema de Gestión de Inventario mediante el lenguaje de programación Python y la utilización de una base de datos SQLite.

El sistema está orientado a facilitar la administración, organización, consulta y actualización de productos, permitiendo almacenar información de manera persistente.

La aplicación utiliza una estructura modular que facilita la comprensión, el mantenimiento y la incorporación de futuras mejoras.

## 2. Objetivo general

Desarrollar una aplicación funcional para gestionar el inventario de productos, aplicando los conocimientos adquiridos durante el curso de Programación Avanzada en Python.

## 3. Objetivos específicos

- Implementar una base de datos relacional mediante SQLite.
- Aplicar programación modular y funciones.
- Gestionar el registro y la consulta de productos.
- Implementar operaciones de actualización y eliminación.
- Validar los datos ingresados por el usuario.
- Aplicar el manejo de excepciones.
- Incorporar pruebas para verificar el funcionamiento del sistema.
- Documentar el proyecto mediante GitHub.

## 4. Funcionalidades del sistema

El sistema está diseñado para realizar las siguientes operaciones:

- Registrar nuevos productos.
- Visualizar los productos registrados.
- Actualizar información de productos.
- Eliminar productos del inventario.
- Buscar productos por nombre.
- Buscar productos por categoría.
- Gestionar la información mediante SQLite.
- Validar los datos ingresados.

## 5. Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje de programación |
| SQLite | Base de datos relacional |
| SQL | Consultas y gestión de datos |
| Visual Studio Code | Entorno de desarrollo |
| GitHub | Control de versiones y publicación |
| Markdown | Documentación del proyecto |

## 6. Estructura del proyecto

```text
Proyecto-Final-Python-Alejandra-Zalazar/
│
├── main.py
├── base_datos.py
├── productos.py
├── validaciones.py
├── test_inventario.py
├── inventario.db
└── README.md
```

### Descripción de los archivos

| Archivo | Descripción |
|---|---|
| main.py | Archivo principal de ejecución del sistema. |
| base_datos.py | Conexión, creación y gestión de la base de datos. |
| productos.py | Funciones relacionadas con la gestión de productos. |
| validaciones.py | Validación de los datos ingresados. |
| test_inventario.py | Pruebas del sistema de inventario. |
| inventario.db | Base de datos SQLite. |
| README.md | Documentación general del proyecto. |

## 7. Requisitos de ejecución

- Python 3.
- Visual Studio Code o cualquier editor compatible con Python.
- Terminal o consola de comandos.

SQLite se encuentra disponible mediante el módulo sqlite3 de la biblioteca estándar de Python.

## 8. Instalación y ejecución

### Paso 1. Descargar el proyecto

Clonar el repositorio mediante el siguiente comando:

```bash
git clone https://github.com/AlejandraGZalazar/Proyecto-Final-Python-Alejandra-Zalazar.git
```

También es posible descargar el proyecto desde GitHub mediante la opción Code > Download ZIP.

### Paso 2. Abrir la carpeta del proyecto

Abrir la carpeta descargada en Visual Studio Code.

### Paso 3. Inicializar la base de datos

Ejecutar en la terminal:

```bash
python base_datos.py
```

### Paso 4. Ejecutar el programa principal

```bash
python main.py
```

## 9. Gestión de la base de datos

El sistema utiliza SQLite para almacenar y gestionar la información de los productos.

Las operaciones de gestión de datos contemplan:

- CREATE TABLE: creación de tablas.
- INSERT: incorporación de registros.
- SELECT: consulta de registros.
- UPDATE: actualización de registros.
- DELETE: eliminación de registros.

## 10. Validación y calidad del software

El proyecto contempla la validación de datos y la incorporación de pruebas para contribuir a la confiabilidad del sistema.

El archivo test_inventario.py está destinado a verificar el comportamiento de las funcionalidades implementadas.

Se aplican criterios de calidad relacionados con:

- Organización del código.
- Modularidad.
- Legibilidad.
- Validación de entradas.
- Mantenibilidad.
- Documentación.
- Verificación del funcionamiento.


## 11. Autora

**Alejandra Griselda Zalazar**

Formación e intereses profesionales:

- Programación Python.
- QA Tester Manual.
- QA Tester Automation.
- Auditoría Interna ISO 9001.
- Gestión de Calidad.
- Mejora continua.

---






