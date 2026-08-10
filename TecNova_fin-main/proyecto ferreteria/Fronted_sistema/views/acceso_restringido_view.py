import tkinter as tk


class AccesoRestringidoView:

    def __init__(self, parent):

        self.parent = parent

        self.mostrar()

    def mostrar(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        tk.Label(
            self.parent,
            text="Acceso restringido",
            font=("Arial", 28, "bold")
        ).pack(
            pady=(100, 20)
        )

        tk.Label(
            self.parent,
            text="No tienes permisos para acceder a esta función.",
            font=("Arial", 13)
        ).pack(
            pady=10
        )

        tk.Button(
            self.parent,
            text="Volver al menú principal",
            command=self.volver
        ).pack(
            pady=30
        )

    def volver(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        tk.Label(
            self.parent,
            text="Dashboard",
            font=("Arial", 25, "bold")
        ).pack(
            pady=50
        )