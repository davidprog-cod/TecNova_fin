from fastapi import APIRouter

from ..database.connection import obtener_conexion


router = APIRouter(
    prefix="/productos",
    tags=["Productos"]
)


# ============================================================
# OBTENER PRODUCTOS
# ============================================================

@router.get("")
def obtener_productos():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            idProducto,
            codigo,
            nombre,
            descripcion,
            categoria,
            precio,
            stock,
            estado
        FROM productos
    """)

    productos = cursor.fetchall()

    conexion.close()

    return [dict(producto) for producto in productos]


# ============================================================
# CREAR PRODUCTO
# ============================================================

@router.post("")
def crear_producto(producto: dict):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos (
            codigo,
            nombre,
            descripcion,
            categoria,
            precio,
            stock,
            estado
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        producto["codigo"],
        producto["nombre"],
        producto.get("descripcion", ""),
        producto.get("categoria", ""),
        producto["precio"],
        producto["stock"],
        1
    ))

    conexion.commit()

    nuevo_id = cursor.lastrowid

    conexion.close()

    producto["idProducto"] = nuevo_id
    producto["estado"] = True

    return {
        "mensaje": "Producto creado correctamente",
        "producto": producto
    }


# ============================================================
# MODIFICAR PRODUCTO
# ============================================================

@router.put("/{id_producto}")
def modificar_producto(
    id_producto: int,
    producto_actualizado: dict
):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET
            codigo = ?,
            nombre = ?,
            descripcion = ?,
            categoria = ?,
            precio = ?,
            stock = ?
        WHERE idProducto = ?
    """, (
        producto_actualizado["codigo"],
        producto_actualizado["nombre"],
        producto_actualizado.get("descripcion", ""),
        producto_actualizado.get("categoria", ""),
        producto_actualizado["precio"],
        producto_actualizado["stock"],
        id_producto
    ))

    conexion.commit()

    filas_modificadas = cursor.rowcount

    conexion.close()

    if filas_modificadas == 0:

        return {
            "mensaje": "Producto no encontrado"
        }

    producto_actualizado["idProducto"] = id_producto

    return {
        "mensaje": "Producto modificado correctamente",
        "producto": producto_actualizado
    }


# ============================================================
# DESACTIVAR PRODUCTO
# ============================================================

@router.patch("/{id_producto}/desactivar")
def desactivar_producto(id_producto: int):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET estado = 0
        WHERE idProducto = ?
    """, (id_producto,))

    conexion.commit()

    filas_modificadas = cursor.rowcount

    conexion.close()

    if filas_modificadas == 0:

        return {
            "mensaje": "Producto no encontrado"
        }

    return {
        "mensaje": "Producto desactivado correctamente"
    }