from fastapi import HTTPException, status

from ..database.connection import obtener_conexion, tokens_validos
from ..models.schemas import LoginRequest


class AuthService:

    @staticmethod
    def login(credenciales: LoginRequest):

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
            WHERE u.username = ?
              AND u.password = ?
        """, (
            credenciales.username,
            credenciales.password
        ))

        usuario = cursor.fetchone()

        conexion.close()

        # ====================================================
        # USUARIO NO ENCONTRADO
        # ====================================================

        if not usuario:

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas o usuario inactivo"
            )

        # ====================================================
        # TOKEN
        # ====================================================

        token = f"token_secret_{usuario['idUsuario']}"

        tokens_validos[token] = dict(usuario)

        # ====================================================
        # RESPUESTA
        # ====================================================

        return {
            "mensaje": "Inicio de sesión exitoso",
            "token": token,
            "usuario": {
                "idUsuario": usuario["idUsuario"],
                "nombre": usuario["nombre"],
                "rol": usuario["nombreRol"]
            }
        }