"""
Controlador encargado del inicio de sesión.
"""

from services.api_service import ApiService
from models.usuario import Usuario


class LoginController:

    def __init__(self, view):
        self.view = view

    def iniciar_sesion(self, usuario, password):

        if not usuario or not password:
            self.view.mostrar_error(
                "Complete todos los campos."
            )
            return

        respuesta = ApiService.iniciar_sesion(
            usuario,
            password
        )

        if respuesta is None:
            self.view.mostrar_error(
                "No se pudo conectar con el servidor."
            )
            return

        if respuesta.status_code != 200:
            self.view.mostrar_error(
                "Usuario o contraseña incorrectos."
            )
            return

        try:
            datos = respuesta.json()

            self.view.mostrar_login_exitoso(datos)

        except ValueError:
            self.view.mostrar_error(
                "El servidor devolvió una respuesta inválida."
            )