from models.schemas import Usuario, Rol, Permiso

# Instancias iniciales
PERMISO_VER = Permiso(idPermiso=1, nombrePermiso="consultar_usuarios")
PERMISO_CREAR = Permiso(idPermiso=2, nombrePermiso="crear_usuarios")

ROL_ADMIN = Rol(idRol=1, nombreRol="Administrador", permisos=[PERMISO_VER, PERMISO_CREAR])
ROL_OPERADOR = Rol(idRol=2, nombreRol="Operador", permisos=[PERMISO_VER])

# Base de datos local
db_usuarios = [
    Usuario(idUsuario=1, nombre="Admin General", username="admin", password="123", rol=ROL_ADMIN),
    Usuario(idUsuario=2, nombre="Juan Perez", username="jperez", password="123", rol=ROL_OPERADOR)
]

# Almacenamiento de tokens en sesión
tokens_validos = {}