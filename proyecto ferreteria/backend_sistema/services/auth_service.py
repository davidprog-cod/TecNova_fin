from fastapi import HTTPException, status
from database.connection import db_usuarios, tokens_validos
from models.schemas import LoginRequest

class AuthService:
    @staticmethod
    def login(credenciales: LoginRequest):
        usuario = next(
            (u for u in db_usuarios if u.username == credenciales.username and u.password == credenciales.password), 
            None
        )

        if not usuario or not usuario.activo:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail="Credenciales incorrectas o usuario inactivo"
            )

        token = f"token_secret_{usuario.idUsuario}"
        tokens_validos[token] = usuario

        return {
            "mensaje": "Inicio de sesión exitoso",
            "token": token,
            "usuario": {
                "idUsuario": usuario.idUsuario,
                "nombre": usuario.nombre,
                "rol": usuario.rol.nombreRol if usuario.rol else None
            }
        }