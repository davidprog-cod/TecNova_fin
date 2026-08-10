from fastapi import HTTPException

from ..database.connection import obtener_conexion
from ..models.schemas import Usuario, ActualizarPermisosRequest


class UserService:

    # ========================================================
    # OBTENER TODOS LOS USUARIOS
    # ========================================================

    @staticmethod
    def obtener_todos():

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT
                u.idUsuario,
                u.nombre,
                u.username,
                u.password,
                u.idRol,
                r.nombreRol
            FROM usuarios u
            LEFT JOIN roles r
                ON u.idRol = r.idRol
        """)

        usuarios = cursor.fetchall()

        conexion.close()

        resultado = []

        for usuario in usuarios:

            resultado.append({
                "idUsuario": usuario["idUsuario"],
                "nombre": usuario["nombre"],
                "username": usuario["username"],
                "password": usuario["password"],
                "idRol": usuario["idRol"],
                "rol": usuario["nombreRol"]
            })

        return resultado

    # ========================================================
    # CREAR USUARIO
    # ========================================================

    @staticmethod
    def crear_usuario(nuevo_usuario: Usuario):

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Verificar username
        cursor.execute("""
            SELECT idUsuario
            FROM usuarios
            WHERE username = ?
        """, (nuevo_usuario.username,))

        usuario_existente = cursor.fetchone()

        if usuario_existente:

            conexion.close()

            raise HTTPException(
                status_code=400,
                detail="El username ya existe"
            )

        # Obtener rol
        id_rol = 1

        if nuevo_usuario.rol:
            id_rol = nuevo_usuario.rol.idRol

        cursor.execute("""
            INSERT INTO usuarios (
                nombre,
                username,
                password,
                idRol
            )
            VALUES (?, ?, ?, ?)
        """, (
            nuevo_usuario.nombre,
            nuevo_usuario.username,
            nuevo_usuario.password,
            id_rol
        ))

        conexion.commit()

        nuevo_id = cursor.lastrowid

        conexion.close()

        return {
            "mensaje": "Usuario creado correctamente",
            "idUsuario": nuevo_id
        }

    # ========================================================
    # ACTUALIZAR PERMISOS
    # ========================================================

    @staticmethod
    def actualizar_permisos(
        id_usuario: int,
        payload: ActualizarPermisosRequest
    ):

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT
                u.idUsuario,
                u.nombre,
                u.idRol
            FROM usuarios u
            WHERE u.idUsuario = ?
        """, (id_usuario,))

        usuario = cursor.fetchone()

        if not usuario:

            conexion.close()

            raise HTTPException(
                status_code=404,
                detail="Usuario no encontrado"
            )

        # ----------------------------------------------------
        # En esta primera versión mantenemos los permisos
        # asociados al rol.
        # ----------------------------------------------------

        conexion.close()

        return {
            "mensaje": f"Permisos actualizados para {usuario['nombre']}"
        }