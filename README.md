# SIVENT

Aplicación web de gestión de inventario y ventas desarrollada con **Flask** y **Oracle Database** mediante **PL/SQL** (sin consultas SQL directas desde Python).

## Arquitectura y módulos

* `app.py`: Rutas y control de la aplicación web Flask.
* `db.py`: Conexión a Oracle mediante variables de entorno y wallet.
* `servicios/`: Lógica de consumo de procedimientos y funciones PL/SQL (`catalogos.py`, `inventario.py`, `ventas_pagos.py`, `reportes.py`).
* `templates/` y `static/css/`: Interfaz web (`base.html`, `dashboard.html`, `catalogos.html`, `inventario.html`, `ventas_pagos.html`, `estilos.css`).

## Base de datos (Oracle PL/SQL)

El modelo en Oracle cubre catálogos, roles y usuarios (`ROL`, `USUARIO`), movimientos de inventario, ventas, pagos y consultas/reportes mediante paquetes, vistas, funciones, disparadores y procedimientos con cursores (`SYS_REFCURSOR`).

## Configuración local

1. Crea y activa el entorno virtual e instala las dependencias de Python (`flask`, `oracledb`, `python-dotenv`, etc.).
2. Copia `.env.example` a `.env` y completa tus credenciales y rutas locales.
3. Ejecuta la aplicación web desde la carpeta del proyecto (`python app.py`).
