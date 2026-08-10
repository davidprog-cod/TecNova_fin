"""
Servicio encargado de comunicarse con el backend FastAPI.
"""

import requests

from config.configuracion import API_URL


class ApiService:

    @staticmethod
    def iniciar_sesion(usuario, password):
        """
        Envía las credenciales al backend.
        """

        url = f"{API_URL}/auth/login"

        datos = {
            "username": usuario,
            "password": password
        }

        try:

            respuesta = requests.post(
                url,
                json=datos,
                timeout=5
            )

            return respuesta

        except requests.exceptions.ConnectionError:
            return None

        except requests.exceptions.Timeout:
            return None

        except requests.exceptions.RequestException:
            return None