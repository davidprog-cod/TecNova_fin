import tkinter as tk
from tkinter import messagebox

from controllers.login_controller import LoginController


class LoginView:

    def __init__(self, root):

        self.root = root

        self.root.title("TechNova - Inicio de Sesión")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        self.controller = LoginController(self)

        self.crear_interfaz()

    def crear_interfaz(self):

        # Título
        titulo = tk.Label(
            self.root,
            text="Iniciar Sesión",
            font=("Arial", 28, "bold")
        )
        titulo.pack(pady=(60, 10))

        subtitulo = tk.Label(
            self.root,
            text="Ingresa tus credenciales para acceder",
            font=("Arial", 12)
        )
        subtitulo.pack(pady=(0, 40))

        # Usuario
        tk.Label(
            self.root,
            text="USUARIO",
            font=("Arial", 11, "bold")
        ).pack()

        self.entrada_usuario = tk.Entry(
            self.root,
            width=40,
            font=("Arial", 12)
        )
        self.entrada_usuario.pack(pady=8)

        # Contraseña
        tk.Label(
            self.root,
            text="CONTRASEÑA",
            font=("Arial", 11, "bold")
        ).pack(pady=(15, 0))

        self.entrada_password = tk.Entry(
            self.root,
            width=40,
            font=("Arial", 12),
            show="*"
        )
        self.entrada_password.pack(pady=8)

        # Botón
        boton = tk.Button(
            self.root,
            text="Iniciar Sesión",
            width=22,
            height=2,
            font=("Arial", 11, "bold"),
            command=self.ejecutar_login
        )
        boton.pack(pady=35)

        # Recuperación
        tk.Label(
            self.root,
            text="¿Olvidaste tu contraseña?",
            font=("Arial", 10)
        ).pack()

    def ejecutar_login(self):

        usuario = self.entrada_usuario.get().strip()
        password = self.entrada_password.get()

        self.controller.iniciar_sesion(
            usuario,
            password
        )

    def mostrar_error(self, mensaje):

        messagebox.showerror(
            "Error",
            mensaje
        )

    def mostrar_login_exitoso(self, datos):

        self.root.destroy()

        ventana = tk.Tk()

        from views.dashboard_view import DashboardView

        DashboardView(
            ventana,
            datos
        )

        ventana.mainloop()