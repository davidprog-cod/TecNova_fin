from pydantic import BaseModel
from typing import List, Optional

class Permiso(BaseModel):
    idPermiso: int
    nombrePermiso: str

class Rol(BaseModel):
    idRol: int
    nombreRol: str
    permisos: List[Permiso] = []

    def verificarRoles(self, rol_requerido: str) -> bool:
        return self.nombreRol == rol_requerido

class Usuario(BaseModel):
    idUsuario: int
    nombre: str
    username: str
    password: str
    activo: bool = True
    rol: Optional[Rol] = None

class LoginRequest(BaseModel):
    username: str
    password: str

class ActualizarPermisosRequest(BaseModel):
    nuevos_permisos: List[Permiso]