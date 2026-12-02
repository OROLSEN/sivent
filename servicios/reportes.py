import oracledb
from db import obtener_conexion


def _leer_cursor(ref_cursor):
    cursor = ref_cursor.getvalue()
    columnas = [col[0].lower() for col in cursor.description]
    filas = cursor.fetchall()
    return [dict(zip(columnas, fila)) for fila in filas]


# ---------------- PKG_REPORTES ----------------

def reporte_general():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_REPORTES.ReporteGeneral", [ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def reporte_inventario():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_REPORTES.ReporteInventario", [ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def reporte_ventas():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_REPORTES.ReporteVentas", [ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def reporte_pagos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_REPORTES.ReportePagos", [ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


# ---------------- Funciones (FN_*) ----------------

def total_productos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_PRODUCTOS", oracledb.NUMBER)


def total_clientes():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_CLIENTES", oracledb.NUMBER)


def stock_producto(id_producto):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_STOCK_PRODUCTO", oracledb.NUMBER, [id_producto])


def total_venta_fn(id_venta):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_VENTA", oracledb.NUMBER, [id_venta])


def total_proveedores():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_PROVEEDORES", oracledb.NUMBER)


def total_usuarios():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_USUARIOS", oracledb.NUMBER)


def total_roles():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_ROLES", oracledb.NUMBER)


def total_ventas():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_VENTAS", oracledb.NUMBER)


def total_movimientos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_MOVIMIENTOS", oracledb.NUMBER)


def productos_bajo_stock():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_PRODUCTOS_BAJO_STOCK", oracledb.NUMBER)


def total_pagos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_PAGOS", oracledb.NUMBER)


def total_stock():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_STOCK", oracledb.NUMBER)


def productos_activos_fn():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_PRODUCTOS_ACTIVOS", oracledb.NUMBER)


def ventas_confirmadas():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_VENTAS_CONFIRMADAS", oracledb.NUMBER)


def total_monto_pagos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            return cur.callfunc("FN_TOTAL_MONTO_PAGOS", oracledb.NUMBER)


# ---------------- Procedimientos con Cursor (PRC_*) ----------------

def _ejecutar_prc_cursor(nombre_prc):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc(nombre_prc, [ref_cursor])
            return _leer_cursor(ref_cursor)


def prc_listar_clientes():
    return _ejecutar_prc_cursor("PRC_LISTAR_CLIENTES")


def prc_listar_productos():
    return _ejecutar_prc_cursor("PRC_LISTAR_PRODUCTOS")


def prc_listar_ventas():
    return _ejecutar_prc_cursor("PRC_LISTAR_VENTAS")


def prc_listar_proveedores():
    return _ejecutar_prc_cursor("PRC_LISTAR_PROVEEDORES")


def prc_listar_usuarios():
    return _ejecutar_prc_cursor("PRC_LISTAR_USUARIOS")


def prc_listar_roles():
    return _ejecutar_prc_cursor("PRC_LISTAR_ROLES")


def prc_listar_pagos():
    return _ejecutar_prc_cursor("PRC_LISTAR_PAGOS")


def prc_listar_movimientos():
    return _ejecutar_prc_cursor("PRC_LISTAR_MOVIMIENTOS")


def prc_productos_activos():
    return _ejecutar_prc_cursor("PRC_PRODUCTOS_ACTIVOS")


def prc_productos_bajo_stock():
    return _ejecutar_prc_cursor("PRC_PRODUCTOS_BAJO_STOCK")


def prc_ventas_borrador():
    return _ejecutar_prc_cursor("PRC_VENTAS_BORRADOR")


def prc_clientes_correo():
    return _ejecutar_prc_cursor("PRC_CLIENTES_CORREO")


def prc_proveedores_contacto():
    return _ejecutar_prc_cursor("PRC_PROVEEDORES_CONTACTO")


def prc_stock_actual():
    return _ejecutar_prc_cursor("PRC_STOCK_ACTUAL")


def prc_detalle_ventas():
    return _ejecutar_prc_cursor("PRC_DETALLE_VENTAS")