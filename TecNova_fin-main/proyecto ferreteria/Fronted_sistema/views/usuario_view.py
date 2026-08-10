import tkinter as tk
from tkinter import ttk


class UsuarioView:

    def __init__(self, parent, datos_usuario):

        self.parent = parent
        self.datos_usuario = datos_usuario

        self.crear_interfaz()

    def crear_interfaz(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        tk.Label(
            self.parent,
            text="Usuarios",
            font=("Arial", 26, "bold")
        ).pack(
            pady=25
        )

        tk.Button(
            self.parent,
            text="Nuevo usuario",
            command=self.nuevo_usuario
        ).pack(
            anchor="e",
            padx=30
        )

        columnas = (
            "id",
            "nombre",
            "correo",
            "rol",
            "estado"
        )

        tabla = ttk.Treeview(
            self.parent,
            columns=columnas,
            show="headings"
        )

        tabla.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        encabezados = {
            "id": "ID",
            "nombre": "Nombre",
            "correo": "Correo",
            "rol": "Rol",
            "estado": "Estado"
        }

        for columna in columnas:

            tabla.heading(
                columna,
                text=encabezados[columna]
            )

        tabla.insert(
            "",
            "end",
            values=(
                "1",
                "Maria Lopez",
                "maria@correo.com",
                "Administrador",
                "Activo"
            )
        )

        tabla.insert(
            "",
            "end",
            values=(
                "2",
                "David Mancheno",
                "david@correo.com",
                "Vendedor",
                "Activo"
            )
        )

    def nuevo_usuario(self):

        print("Abrir formulario nuevo usuario")