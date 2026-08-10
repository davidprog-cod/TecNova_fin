from fastapi import FastAPI, HTTPException, Header, Depends, status
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Backend HU-01: Autenticación y Control de Acceso")

# ==========================================
# 1. MODELOS DE DATOS (Diagrama de Clases)
# ==========================================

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

# ==========================================
# 2. BASE DE DATOS EN MEMORIA
# ==========================================

PERMISO_VER = Permiso(idPermiso=1, nombrePermiso="consultar_usuarios")
PERMISO_CREAR = Permiso(idPermiso=2, nombrePermiso="crear_usuarios")

ROL_ADMIN = Rol(idRol=1, nombreRol="Administrador", permisos=[PERMISO_VER, PERMISO_CREAR])
ROL_OPERADOR = Rol(idRol=2, nombreRol="Operador", permisos=[PERMISO_VER])

db_usuarios = [
    Usuario(idUsuario=1, nombre="Admin General", username="admin", password="123", rol=ROL_ADMIN),
    Usuario(idUsuario=2, nombre="Juan Perez", username="jperez", password="123", rol=ROL_OPERADOR)
]

tokens_validos = {}

# ==========================================
# 3. CONTROL DE ACCESO
# ==========================================

def obtener_usuario_actual(authorization: Optional[str] = Header(None)) -> Usuario:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token no proporcionado o inválido")
    
    token = authorization.split(" ")[1]
    if token not in tokens_validos:
        raise HTTPException(status_code=401, detail="Token no válido")
    
    return tokens_validos[token]

def requerir_rol(rol_nombre: str):
    def dependencia_rol(usuario: Usuario = Depends(obtener_usuario_actual)):
        if not usuario.rol or not usuario.rol.verificarRoles(rol_nombre):
            raise HTTPException(status_code=403, detail=f"Acceso denegado: Requiere rol {rol_nombre}")
        return usuario
    return dependencia_rol

# ==========================================
# 4. ENDPOINTS (Diagrama de Secuencia)
# ==========================================

# 1. Iniciar sesión (POST /auth/login)
@app.post("/auth/login")
def iniciar_sesion(credenciales: LoginRequest):
    usuario_encontrado = next(
        (u for u in db_usuarios if u.username == credenciales.username and u.password == credenciales.password), 
        None
    )

    if not usuario_encontrado or not usuario_encontrado.activo:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = f"token_secret_{usuario_encontrado.idUsuario}"
    tokens_validos[token] = usuario_encontrado

    return {
        "mensaje": "Inicio de sesión exitoso",
        "token": token,
        "usuario": {
            "idUsuario": usuario_encontrado.idUsuario,
            "nombre": usuario_encontrado.nombre,
            "rol": usuario_encontrado.rol.nombreRol if usuario_encontrado.rol else None
        }
    }

# 2. Consultar usuarios (GET /usuarios)
@app.get("/usuarios", response_model=List[Usuario])
def consultar_usuarios(usuario_actual: Usuario = Depends(requerir_rol("Administrador"))):
    return db_usuarios

# 3. Crear usuario (POST /usuarios)
@app.post("/usuarios", status_code=201)
def registrar_usuario(
    nuevo_usuario: Usuario, 
    usuario_actual: Usuario = Depends(requerir_rol("Administrador"))
):
    if any(u.idUsuario == nuevo_usuario.idUsuario for u in db_usuarios):
        raise HTTPException(status_code=400, detail="El ID ya existe")

    db_usuarios.append(nuevo_usuario)
    return {"mensaje": "Usuario creado correctamente", "idUsuario": nuevo_usuario.idUsuario}

# 4. Gestionar permisos (PUT /usuarios/{id}/permisos)
@app.put("/usuarios/{id_usuario}/permisos")
def actualizar_permisos(
    id_usuario: int, 
    payload: ActualizarPermisosRequest, 
    usuario_actual: Usuario = Depends(requerir_rol("Administrador"))
):
    usuario_objetivo = next((u for u in db_usuarios if u.idUsuario == id_usuario), None)
    if not usuario_objetivo or not usuario_objetivo.rol:
        raise HTTPException(status_code=404, detail="Usuario no encontrado o sin rol")

    usuario_objetivo.rol.permisos = payload.nuevos_permisos
    return {"mensaje": f"Permisos actualizados para {usuario_objetivo.nombre}"}