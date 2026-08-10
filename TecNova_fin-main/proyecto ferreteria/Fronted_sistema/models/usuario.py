"""
Modelo de usuario del frontend.
"""


class Usuario:
    def __init__(
        self,
        id_usuario=None,
        nombre="",
        usuario="",
        rol="",
        estado=True
    ):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.usuario = usuario
        self.rol = rol
        self.estado = estado

    def es_administrador(self):
        return self.rol == "Administrador"

    def es_operador(self):
        return self.rol == "Operador"

    def __str__(self):
        return f"{self.nombre} - {self.usuario} - {self.rol}"