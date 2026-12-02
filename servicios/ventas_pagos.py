import oracledb
from db import obtener_conexion


def _leer_cursor(ref_cursor):
    cursor = ref_cursor.getvalue()
    columnas = [col[0].lower() for col in cursor.description]
    filas = cursor.fetchall()
    return [dict(zip(columnas, fila)) for fila in filas]


# ---------------- PKG_VENTA ----------------

def insertar_venta(id_cliente, id_usuario, estado="BORRADOR"):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_venta = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_VENTA.InsertarVenta",
                [id_cliente, id_usuario, estado, id_venta],
            )
        conn.commit()
        return id_venta.getvalue()


def obtener_venta(id_venta):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_VENTA.ObtenerVenta", [id_venta, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_ventas():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_VENTA.ListarVentas", [ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_venta(id_venta, id_cliente, id_usuario, estado):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_VENTA.ActualizarVenta",
                [id_venta, id_cliente, id_usuario, estado],
            )
        conn.commit()


def actualizar_total_venta(id_venta):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_VENTA.ActualizarTotalVenta", [id_venta])
        conn.commit()


def eliminar_venta(id_venta):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_VENTA.EliminarVenta", [id_venta])
        conn.commit()


# ---------------- PKG_DETALLE_VENTA ----------------

def insertar_detalle_venta(id_venta, id_producto, cantidad, precio_unitario):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_detalle = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_DETALLE_VENTA.InsertarDetalleVenta",
                [id_venta, id_producto, cantidad, precio_unitario, id_detalle],
            )
        conn.commit()
        return id_detalle.getvalue()


def obtener_detalle_venta(id_detalle):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc(
                "PKG_DETALLE_VENTA.ObtenerDetalleVenta",
                [id_detalle, ref_cursor],
            )
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_detalles_por_venta(id_venta):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc(
                "PKG_DETALLE_VENTA.ListarDetallesPorVenta",
                [id_venta, ref_cursor],
            )
            return _leer_cursor(ref_cursor)


def actualizar_detalle_venta(id_detalle, id_producto, cantidad, precio_unitario):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_DETALLE_VENTA.ActualizarDetalleVenta",
                [id_detalle, id_producto, cantidad, precio_unitario],
            )
        conn.commit()


def eliminar_detalle_venta(id_detalle):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_DETALLE_VENTA.EliminarDetalleVenta", [id_detalle])
        conn.commit()


# ---------------- PKG_PAGO ----------------

def insertar_pago(id_venta, monto, metodo_pago):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_pago = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_PAGO.InsertarPago",
                [id_venta, monto, metodo_pago, id_pago],
            )
        conn.commit()
        return id_pago.getvalue()


def obtener_pago(id_pago):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PAGO.ObtenerPago", [id_pago, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_pagos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PAGO.ListarPagos", [ref_cursor])
            return _leer_cursor(ref_cursor)


def listar_pagos_por_venta(id_venta):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PAGO.ListarPagosPorVenta", [id_venta, ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_pago(id_pago, id_venta, monto, metodo_pago):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_PAGO.ActualizarPago",
                [id_pago, id_venta, monto, metodo_pago],
            )
        conn.commit()


def eliminar_pago(id_pago):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_PAGO.EliminarPago", [id_pago])
        conn.commit()