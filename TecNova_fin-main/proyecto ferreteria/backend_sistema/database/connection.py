"""
Conexión a la base de datos SQLite de TechNova.
"""

import sqlite3
from pathlib import Path


# ============================================================
# UBICACIÓN DE LA BASE DE DATOS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "tecnova.db"


# ============================================================
# CONEXIÓN
# ============================================================

def obtener_conexion():

    conexion = sqlite3.connect(DB_PATH)

    conexion.row_factory = sqlite3.Row

    return conexion


# ============================================================
# TOKENS DE SESIÓN
# ============================================================

tokens_validos = {}