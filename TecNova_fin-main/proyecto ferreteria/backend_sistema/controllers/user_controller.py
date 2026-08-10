from fastapi import APIRouter, Depends, Header, HTTPException, status
from typing import List, Optional
from ..models.schemas import Usuario, ActualizarPermisosRequest
from ..services.user_service import UserService
from ..database.connection import tokens_validos

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

def requerir_rol_admin(authorization: Optional[str] = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token requerido")
    
    token = authorization.split(" ")[1]
    usuario = tokens_validos.get(token)
    
    if not usuario or not usuario.rol or usuario.rol.nombreRol != "Administrador":
        raise HTTPException(status_code=403, detail="Acceso denegado: Se requiere rol de Administrador")
    
    return usuario

@router.get("", response_model=List[Usuario])
def consultar_usuarios(admin: Usuario = Depends(requerir_rol_admin)):
    return UserService.obtener_todos()

@router.post("", status_code=status.HTTP_201_CREATED)
def registrar_usuario(nuevo_usuario: Usuario, admin: Usuario = Depends(requerir_rol_admin)):
    return UserService.crear_usuario(nuevo_usuario)

@router.put("/{id_usuario}/permisos")
def actualizar_permisos(id_usuario: int, payload: ActualizarPermisosRequest, admin: Usuario = Depends(requerir_rol_admin)):
    return UserService.actualizar_permisos(id_usuario, payload)