import tkinter as tk


class RolesView:

    def __init__(self, parent, datos_usuario):

        self.parent = parent
        self.datos_usuario = datos_usuario

        self.crear_interfaz()

    def crear_interfaz(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        tk.Label(
            self.parent,
            text="Roles y Permisos",
            font=("Arial", 26, "bold")
        ).pack(
            pady=30
        )

        administrador = tk.LabelFrame(
            self.parent,
            text="Administrador",
            padx=20,
            pady=20
        )

        administrador.pack(
            padx=30,
            pady=10,
            fill="x"
        )

        permisos_admin = [
            "Acceso completo al sistema",
            "Gestionar productos",
            "Gestionar usuarios",
            "Asignar permisos",
            "Ver reportes",
            "Configuración del sistema"
        ]

        for permiso in permisos_admin:

            tk.Checkbutton(
                administrador,
                text=permiso
            ).pack(
                anchor="w"
            )

        vendedor = tk.LabelFrame(
            self.parent,
            text="Vendedor",
            padx=20,
            pady=20
        )

        vendedor.pack(
            padx=30,
            pady=10,
            fill="x"
        )

        permisos_vendedor = [
            "Consultar productos",
            "Realizar ventas",
            "Ver reportes",
            "Mi perfil"
        ]

        for permiso in permisos_vendedor:

            tk.Checkbutton(
                vendedor,
                text=permiso
            ).pack(
                anchor="w"
            )