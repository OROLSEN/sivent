import oracledb
from db import obtener_conexion


def _leer_cursor(ref_cursor):
    cursor = ref_cursor.getvalue()
    columnas = [col[0].lower() for col in cursor.description]
    filas = cursor.fetchall()
    return [dict(zip(columnas, fila)) for fila in filas]


# ---------------- PKG_PRODUCTO ----------------

def insertar_producto(
    id_proveedor,
    nombre,
    descripcion,
    precio_venta,
    cantidad_disponible,
    stock_minimo,
    estado="A",
):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_producto = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_PRODUCTO.InsertarProducto",
                [
                    id_proveedor,
                    nombre,
                    descripcion,
                    precio_venta,
                    cantidad_disponible,
                    stock_minimo,
                    estado,
                    id_producto,
                ],
            )
        conn.commit()
        return id_producto.getvalue()


def obtener_producto(id_producto):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PRODUCTO.ObtenerProducto", [id_producto, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_productos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PRODUCTO.ListarProductos", [ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_producto(
    id_producto,
    id_proveedor,
    nombre,
    descripcion,
    precio_venta,
    cantidad_disponible,
    stock_minimo,
    estado,
):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_PRODUCTO.ActualizarProducto",
                [
                    id_producto,
                    id_proveedor,
                    nombre,
                    descripcion,
                    precio_venta,
                    cantidad_disponible,
                    stock_minimo,
                    estado,
                ],
            )
        conn.commit()


def eliminar_producto(id_producto):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_PRODUCTO.EliminarProducto", [id_producto])
        conn.commit()


# ---------------- PKG_MOVIMIENTO_INVENTARIO ----------------

def insertar_movimiento(
    id_producto,
    id_usuario,
    id_venta,
    tipo_movimiento,
    cantidad,
    observacion,
):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_movimiento = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_MOVIMIENTO_INVENTARIO.InsertarMovimiento",
                [
                    id_producto,
                    id_usuario,
                    id_venta,
                    tipo_movimiento,
                    cantidad,
                    observacion,
                    id_movimiento,
                ],
            )
        conn.commit()
        return id_movimiento.getvalue()


def obtener_movimiento(id_movimiento):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc(
                "PKG_MOVIMIENTO_INVENTARIO.ObtenerMovimiento",
                [id_movimiento, ref_cursor],
            )
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_movimientos():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_MOVIMIENTO_INVENTARIO.ListarMovimientos", [ref_cursor])
            return _leer_cursor(ref_cursor)


def listar_movimientos_por_producto(id_producto):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc(
                "PKG_MOVIMIENTO_INVENTARIO.ListarMovimientosPorProducto",
                [id_producto, ref_cursor],
            )
            return _leer_cursor(ref_cursor)


def actualizar_movimiento(
    id_movimiento,
    id_producto,
    id_usuario,
    id_venta,
    tipo_movimiento,
    cantidad,
    observacion,
):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_MOVIMIENTO_INVENTARIO.ActualizarMovimiento",
                [
                    id_movimiento,
                    id_producto,
                    id_usuario,
                    id_venta,
                    tipo_movimiento,
                    cantidad,
                    observacion,
                ],
            )
        conn.commit()


def eliminar_movimiento(id_movimiento):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_MOVIMIENTO_INVENTARIO.EliminarMovimiento", [id_movimiento])
        conn.commit()