import sqlite3
from pathlib import Path


# Ubicación de la base de datos
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "tecnova.db"


def crear_base_datos():

    conexion = sqlite3.connect(DB_PATH)

    cursor = conexion.cursor()

    # ========================================================
    # TABLA ROLES
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS roles (
            idRol INTEGER PRIMARY KEY AUTOINCREMENT,
            nombreRol TEXT NOT NULL UNIQUE
        )
    """)

    # ========================================================
    # TABLA PERMISOS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS permisos (
            idPermiso INTEGER PRIMARY KEY AUTOINCREMENT,
            nombrePermiso TEXT NOT NULL UNIQUE
        )
    """)

    # ========================================================
    # TABLA USUARIOS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            idUsuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            idRol INTEGER NOT NULL,
            FOREIGN KEY (idRol) REFERENCES roles(idRol)
        )
    """)
    
    # ========================================================
    # TABLA PRODUCTOS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            idProducto INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            categoria TEXT,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL,
            estado INTEGER NOT NULL DEFAULT 1
        )
    """)
    # ========================================================
    # DATOS INICIALES - ROLES
    # ========================================================

    cursor.execute("""
        INSERT OR IGNORE INTO roles (idRol, nombreRol)
        VALUES (1, 'Administrador')
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO roles (idRol, nombreRol)
        VALUES (2, 'Vendedor')
    """)


    # ========================================================
    # DATOS INICIALES - PERMISOS
    # ========================================================

    permisos = [
        (1, "consultar_usuarios"),
        (2, "crear_usuarios"),
        (3, "modificar_usuarios"),
        (4, "desactivar_usuarios"),
        (5, "gestionar_productos")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO permisos
        (idPermiso, nombrePermiso)
        VALUES (?, ?)
    """, permisos)


    # ========================================================
    # DATOS INICIALES - USUARIOS
    # ========================================================

    cursor.execute("""
        INSERT OR IGNORE INTO usuarios
        (idUsuario, nombre, username, password, idRol)
        VALUES (1, 'Admin General', 'admin', '123', 1)
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO usuarios
        (idUsuario, nombre, username, password, idRol)
        VALUES (2, 'Juan Pérez', 'perez', '123', 2)
    """) 

    conexion.commit()
    conexion.close()


    print("Base de datos SQLite creada correctamente.")
    print(f"Ubicación: {DB_PATH}")


if __name__ == "__main__":
    crear_base_datos()