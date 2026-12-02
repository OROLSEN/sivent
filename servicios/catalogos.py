import oracledb
from db import obtener_conexion


def _leer_cursor(ref_cursor):
    cursor = ref_cursor.getvalue()
    columnas = [col[0].lower() for col in cursor.description]
    filas = cursor.fetchall()
    return [dict(zip(columnas, fila)) for fila in filas]


# ---------------- PKG_ROL ----------------

def insertar_rol(nombre_rol, descripcion):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_rol = cur.var(oracledb.NUMBER)
            cur.callproc("PKG_ROL.InsertarRol", [nombre_rol, descripcion, id_rol])
        conn.commit()
        return id_rol.getvalue()


def obtener_rol(id_rol):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_ROL.ObtenerRol", [id_rol, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_roles():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_ROL.ListarRoles", [ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_rol(id_rol, nombre_rol, descripcion):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_ROL.ActualizarRol", [id_rol, nombre_rol, descripcion])
        conn.commit()


def eliminar_rol(id_rol):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_ROL.EliminarRol", [id_rol])
        conn.commit()


# ---------------- PKG_USUARIO ----------------

def insertar_usuario(id_rol, nombre, correo, hash_contrasena, estado="A"):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_usuario = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_USUARIO.InsertarUsuario",
                [id_rol, nombre, correo, hash_contrasena, estado, id_usuario],
            )
        conn.commit()
        return id_usuario.getvalue()


def obtener_usuario(id_usuario):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_USUARIO.ObtenerUsuario", [id_usuario, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_usuarios():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_USUARIO.ListarUsuarios", [ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_usuario(id_usuario, id_rol, nombre, correo, hash_contrasena, estado):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_USUARIO.ActualizarUsuario",
                [id_usuario, id_rol, nombre, correo, hash_contrasena, estado],
            )
        conn.commit()


def eliminar_usuario(id_usuario):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_USUARIO.EliminarUsuario", [id_usuario])
        conn.commit()


# ---------------- PKG_CLIENTE ----------------

def insertar_cliente(nombre, identificacion, telefono, correo):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_cliente = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_CLIENTE.InsertarCliente",
                [nombre, identificacion, telefono, correo, id_cliente],
            )
        conn.commit()
        return id_cliente.getvalue()


def obtener_cliente(id_cliente):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_CLIENTE.ObtenerCliente", [id_cliente, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_clientes():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_CLIENTE.ListarClientes", [ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_cliente(id_cliente, nombre, identificacion, telefono, correo):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_CLIENTE.ActualizarCliente",
                [id_cliente, nombre, identificacion, telefono, correo],
            )
        conn.commit()


def eliminar_cliente(id_cliente):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_CLIENTE.EliminarCliente", [id_cliente])
        conn.commit()


# ---------------- PKG_PROVEEDOR ----------------

def insertar_proveedor(nombre, telefono, correo, direccion):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            id_proveedor = cur.var(oracledb.NUMBER)
            cur.callproc(
                "PKG_PROVEEDOR.InsertarProveedor",
                [nombre, telefono, correo, direccion, id_proveedor],
            )
        conn.commit()
        return id_proveedor.getvalue()


def obtener_proveedor(id_proveedor):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PROVEEDOR.ObtenerProveedor", [id_proveedor, ref_cursor])
            filas = _leer_cursor(ref_cursor)
            return filas[0] if filas else None


def listar_proveedores():
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            ref_cursor = cur.var(oracledb.CURSOR)
            cur.callproc("PKG_PROVEEDOR.ListarProveedores", [ref_cursor])
            return _leer_cursor(ref_cursor)


def actualizar_proveedor(id_proveedor, nombre, telefono, correo, direccion):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc(
                "PKG_PROVEEDOR.ActualizarProveedor",
                [id_proveedor, nombre, telefono, correo, direccion],
            )
        conn.commit()


def eliminar_proveedor(id_proveedor):
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.callproc("PKG_PROVEEDOR.EliminarProveedor", [id_proveedor])
        conn.commit()