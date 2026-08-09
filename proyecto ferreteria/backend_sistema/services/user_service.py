from fastapi import HTTPException
from database.connection import db_usuarios
from models.schemas import Usuario, ActualizarPermisosRequest

class UserService:
    @staticmethod
    def obtener_todos():
        return db_usuarios

    @staticmethod
    def crear_usuario(nuevo_usuario: Usuario):
        if any(u.idUsuario == nuevo_usuario.idUsuario for u in db_usuarios):
            raise HTTPException(status_code=400, detail="El ID ya existe")
        db_usuarios.append(nuevo_usuario)
        return {"mensaje": "Usuario creado correctamente", "idUsuario": nuevo_usuario.idUsuario}

    @staticmethod
    def actualizar_permisos(id_usuario: int, payload: ActualizarPermisosRequest):
        usuario = next((u for u in db_usuarios if u.idUsuario == id_usuario), None)
        if not usuario or not usuario.rol:
            raise HTTPException(status_code=404, detail="Usuario no encontrado o sin rol")
        
        usuario.rol.permisos = payload.nuevos_permisos
        return {"mensaje": f"Permisos actualizados para {usuario.nombre}"}