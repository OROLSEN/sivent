import os
from flask import Flask, render_template, request, redirect, url_for, flash
from servicios.reportes import (
    reporte_general,
    reporte_inventario,
    reporte_ventas,
    reporte_pagos,
    prc_productos_bajo_stock,
)
from servicios.catalogos import (
    insertar_rol,
    obtener_rol,
    listar_roles,
    actualizar_rol,
    eliminar_rol,
    insertar_usuario,
    obtener_usuario,
    listar_usuarios,
    actualizar_usuario,
    eliminar_usuario,
    insertar_cliente,
    obtener_cliente,
    listar_clientes,
    actualizar_cliente,
    eliminar_cliente,
    insertar_proveedor,
    obtener_proveedor,
    listar_proveedores,
    actualizar_proveedor,
    eliminar_proveedor,
)
from servicios.inventario import (
    insertar_producto,
    obtener_producto,
    listar_productos,
    actualizar_producto,
    eliminar_producto,
    insertar_movimiento,
    listar_movimientos,
    listar_movimientos_por_producto,
    eliminar_movimiento,
)
from servicios.ventas_pagos import (
    insertar_venta,
    obtener_venta,
    listar_ventas,
    actualizar_venta,
    eliminar_venta,
    insertar_detalle_venta,
    listar_detalles_por_venta,
    eliminar_detalle_venta,
    insertar_pago,
    listar_pagos_por_venta,
    eliminar_pago,
)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "sivent-dev-key-local")

SECCIONES_VALIDAS = {"productos", "clientes", "proveedores", "usuarios", "roles"}


def _limpiar_texto(valor):
    texto = (valor or "").strip()
    return texto if texto else None


@app.route("/")
def dashboard():
    resumen = {}
    inventario_info = {}
    ventas_info = {}
    pagos_info = {}
    bajo_stock = []

    try:
        resumen = reporte_general() or {}
        inventario_info = reporte_inventario() or {}
        ventas_info = reporte_ventas() or {}
        pagos_info = reporte_pagos() or {}
        bajo_stock = prc_productos_bajo_stock() or []
    except Exception as exc:
        flash(f"Error al consultar la base de datos: {exc}", "error")

    return render_template(
        "dashboard.html",
        resumen=resumen,
        inventario_info=inventario_info,
        ventas_info=ventas_info,
        pagos_info=pagos_info,
        bajo_stock=bajo_stock,
    )


@app.route("/catalogos", methods=["GET", "POST"])
def catalogos():
    seccion = request.args.get("seccion", "productos").lower()
    if seccion not in SECCIONES_VALIDAS:
        seccion = "productos"

    if request.method == "POST":
        accion = request.form.get("accion", "")
        try:
            if seccion == "productos":
                if accion == "crear":
                    insertar_producto(
                        int(request.form["id_proveedor"]),
                        request.form["nombre"].strip(),
                        _limpiar_texto(request.form.get("descripcion")),
                        float(request.form["precio_venta"]),
                        int(request.form["cantidad_disponible"]),
                        int(request.form["stock_minimo"]),
                        request.form.get("estado", "A"),
                    )
                    flash("Producto registrado correctamente.", "exito")
                elif accion == "actualizar":
                    actualizar_producto(
                        int(request.form["id_producto"]),
                        int(request.form["id_proveedor"]),
                        request.form["nombre"].strip(),
                        _limpiar_texto(request.form.get("descripcion")),
                        float(request.form["precio_venta"]),
                        int(request.form["cantidad_disponible"]),
                        int(request.form["stock_minimo"]),
                        request.form.get("estado", "A"),
                    )
                    flash("Producto actualizado correctamente.", "exito")
                elif accion == "eliminar":
                    eliminar_producto(int(request.form["id_producto"]))
                    flash("Producto eliminado correctamente.", "exito")

            elif seccion == "clientes":
                if accion == "crear":
                    insertar_cliente(
                        request.form["nombre"].strip(),
                        request.form["identificacion"].strip(),
                        _limpiar_texto(request.form.get("telefono")),
                        _limpiar_texto(request.form.get("correo")),
                    )
                    flash("Cliente registrado correctamente.", "exito")
                elif accion == "actualizar":
                    actualizar_cliente(
                        int(request.form["id_cliente"]),
                        request.form["nombre"].strip(),
                        request.form["identificacion"].strip(),
                        _limpiar_texto(request.form.get("telefono")),
                        _limpiar_texto(request.form.get("correo")),
                    )
                    flash("Cliente actualizado correctamente.", "exito")
                elif accion == "eliminar":
                    eliminar_cliente(int(request.form["id_cliente"]))
                    flash("Cliente eliminado correctamente.", "exito")

            elif seccion == "proveedores":
                if accion == "crear":
                    insertar_proveedor(
                        request.form["nombre"].strip(),
                        _limpiar_texto(request.form.get("telefono")),
                        _limpiar_texto(request.form.get("correo")),
                        _limpiar_texto(request.form.get("direccion")),
                    )
                    flash("Proveedor registrado correctamente.", "exito")
                elif accion == "actualizar":
                    actualizar_proveedor(
                        int(request.form["id_proveedor"]),
                        request.form["nombre"].strip(),
                        _limpiar_texto(request.form.get("telefono")),
                        _limpiar_texto(request.form.get("correo")),
                        _limpiar_texto(request.form.get("direccion")),
                    )
                    flash("Proveedor actualizado correctamente.", "exito")
                elif accion == "eliminar":
                    eliminar_proveedor(int(request.form["id_proveedor"]))
                    flash("Proveedor eliminado correctamente.", "exito")

            elif seccion == "usuarios":
                if accion == "crear":
                    insertar_usuario(
                        int(request.form["id_rol"]),
                        request.form["nombre"].strip(),
                        request.form["correo"].strip(),
                        request.form["hash_contrasena"],
                        request.form.get("estado", "A"),
                    )
                    flash("Usuario registrado correctamente.", "exito")
                elif accion == "actualizar":
                    actualizar_usuario(
                        int(request.form["id_usuario"]),
                        int(request.form["id_rol"]),
                        request.form["nombre"].strip(),
                        request.form["correo"].strip(),
                        request.form["hash_contrasena"],
                        request.form.get("estado", "A"),
                    )
                    flash("Usuario actualizado correctamente.", "exito")
                elif accion == "eliminar":
                    eliminar_usuario(int(request.form["id_usuario"]))
                    flash("Usuario eliminado correctamente.", "exito")

            elif seccion == "roles":
                if accion == "crear":
                    insertar_rol(
                        request.form["nombre_rol"].strip(),
                        _limpiar_texto(request.form.get("descripcion")),
                    )
                    flash("Rol registrado correctamente.", "exito")
                elif accion == "actualizar":
                    actualizar_rol(
                        int(request.form["id_rol"]),
                        request.form["nombre_rol"].strip(),
                        _limpiar_texto(request.form.get("descripcion")),
                    )
                    flash("Rol actualizado correctamente.", "exito")
                elif accion == "eliminar":
                    eliminar_rol(int(request.form["id_rol"]))
                    flash("Rol eliminado correctamente.", "exito")

        except Exception as exc:
            flash(f"No se pudo completar la operación: {exc}", "error")

        return redirect(url_for("catalogos", seccion=seccion))

    productos = []
    clientes = []
    proveedores = []
    usuarios = []
    roles = []
    registro_editar = None

    editar_id = request.args.get("editar")

    try:
        if seccion == "productos":
            productos = listar_productos() or []
            proveedores = listar_proveedores() or []
            if editar_id:
                registro_editar = obtener_producto(int(editar_id))
        elif seccion == "clientes":
            clientes = listar_clientes() or []
            if editar_id:
                registro_editar = obtener_cliente(int(editar_id))
        elif seccion == "proveedores":
            proveedores = listar_proveedores() or []
            if editar_id:
                registro_editar = obtener_proveedor(int(editar_id))
        elif seccion == "usuarios":
            usuarios = listar_usuarios() or []
            roles = listar_roles() or []
            if editar_id:
                registro_editar = obtener_usuario(int(editar_id))
        elif seccion == "roles":
            roles = listar_roles() or []
            if editar_id:
                registro_editar = obtener_rol(int(editar_id))
    except Exception as exc:
        flash(f"Error al cargar datos del catálogo: {exc}", "error")

    return render_template(
        "catalogos.html",
        seccion=seccion,
        productos=productos,
        clientes=clientes,
        proveedores=proveedores,
        usuarios=usuarios,
        roles=roles,
        registro_editar=registro_editar,
    )


@app.route("/inventario", methods=["GET", "POST"])
def inventario():
    filtro_producto = request.args.get("filtro_producto", "").strip()

    if request.method == "POST":
        accion = request.form.get("accion", "")
        try:
            if accion == "crear":
                id_venta_raw = request.form.get("id_venta", "").strip()
                id_venta = int(id_venta_raw) if id_venta_raw else None
                insertar_movimiento(
                    int(request.form["id_producto"]),
                    int(request.form["id_usuario"]),
                    id_venta,
                    request.form["tipo_movimiento"],
                    int(request.form["cantidad"]),
                    _limpiar_texto(request.form.get("observacion")),
                )
                flash("Movimiento de inventario registrado correctamente.", "exito")
            elif accion == "eliminar":
                eliminar_movimiento(int(request.form["id_movimiento"]))
                flash("Movimiento eliminado correctamente.", "exito")
        except Exception as exc:
            flash(f"No se pudo completar la operación de inventario: {exc}", "error")

        return redirect(url_for("inventario", filtro_producto=filtro_producto or None))

    productos = []
    usuarios = []
    ventas = []
    movimientos = []

    try:
        productos = listar_productos() or []
        usuarios = listar_usuarios() or []
        ventas = listar_ventas() or []
        if filtro_producto:
            movimientos = listar_movimientos_por_producto(int(filtro_producto)) or []
        else:
            movimientos = listar_movimientos() or []
    except Exception as exc:
        flash(f"Error al cargar los datos de inventario: {exc}", "error")

    return render_template(
        "inventario.html",
        productos=productos,
        usuarios=usuarios,
        ventas=ventas,
        movimientos=movimientos,
        filtro_producto=filtro_producto,
    )


@app.route("/ventas-pagos", methods=["GET", "POST"])
def ventas_pagos():
    venta_id_param = request.args.get("venta_id", "").strip()
    venta_id = int(venta_id_param) if venta_id_param.isdigit() else None

    if request.method == "POST":
        accion = request.form.get("accion", "")
        try:
            if accion == "crear_venta":
                nueva_id = insertar_venta(
                    int(request.form["id_cliente"]),
                    int(request.form["id_usuario"]),
                    request.form.get("estado", "BORRADOR"),
                )
                flash(f"Venta #{nueva_id} creada correctamente.", "exito")
                return redirect(url_for("ventas_pagos", venta_id=nueva_id))

            elif accion == "actualizar_venta":
                id_v = int(request.form["id_venta"])
                actualizar_venta(
                    id_v,
                    int(request.form["id_cliente"]),
                    int(request.form["id_usuario"]),
                    request.form["estado"],
                )
                flash("Estado de la venta actualizado.", "exito")
                return redirect(url_for("ventas_pagos", venta_id=id_v))

            elif accion == "eliminar_venta":
                eliminar_venta(int(request.form["id_venta"]))
                flash("Venta eliminada correctamente.", "exito")
                return redirect(url_for("ventas_pagos"))

            elif accion == "agregar_detalle":
                id_v = int(request.form["id_venta"])
                insertar_detalle_venta(
                    id_v,
                    int(request.form["id_producto"]),
                    int(request.form["cantidad"]),
                    float(request.form["precio_unitario"]),
                )
                flash("Producto agregado al detalle de la venta.", "exito")
                return redirect(url_for("ventas_pagos", venta_id=id_v))

            elif accion == "eliminar_detalle":
                eliminar_detalle_venta(int(request.form["id_detalle"]))
                flash("Detalle eliminado de la venta.", "exito")
                return redirect(url_for("ventas_pagos", venta_id=venta_id))

            elif accion == "agregar_pago":
                id_v = int(request.form["id_venta"])
                insertar_pago(
                    id_v,
                    float(request.form["monto"]),
                    request.form["metodo_pago"],
                )
                flash("Pago registrado correctamente.", "exito")
                return redirect(url_for("ventas_pagos", venta_id=id_v))

            elif accion == "eliminar_pago":
                eliminar_pago(int(request.form["id_pago"]))
                flash("Pago eliminado correctamente.", "exito")
                return redirect(url_for("ventas_pagos", venta_id=venta_id))

        except Exception as exc:
            flash(f"No se pudo completar la operación: {exc}", "error")
            return redirect(url_for("ventas_pagos", venta_id=venta_id))

    clientes = []
    usuarios = []
    productos = []
    ventas = []
    venta_activa = None
    detalles = []
    pagos = []

    try:
        clientes = listar_clientes() or []
        usuarios = listar_usuarios() or []
        productos = listar_productos() or []
        ventas = listar_ventas() or []
        if venta_id:
            venta_activa = obtener_venta(venta_id)
            detalles = listar_detalles_por_venta(venta_id) or []
            pagos = listar_pagos_por_venta(venta_id) or []
    except Exception as exc:
        flash(f"Error al cargar ventas y pagos: {exc}", "error")

    return render_template(
        "ventas_pagos.html",
        clientes=clientes,
        usuarios=usuarios,
        productos=productos,
        ventas=ventas,
        venta_activa=venta_activa,
        detalles=detalles,
        pagos=pagos,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)