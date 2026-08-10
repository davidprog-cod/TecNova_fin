import tkinter as tk


class ProductoFormView:

    def __init__(self, parent, datos_usuario):

        self.parent = parent
        self.datos_usuario = datos_usuario

        self.crear_formulario()

    def limpiar(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

    def crear_formulario(self):

        self.limpiar()

        tk.Label(
            self.parent,
            text="Agregar producto",
            font=("Arial", 26, "bold")
        ).pack(
            pady=30
        )

        formulario = tk.Frame(
            self.parent
        )

        formulario.pack()

        campos = [
            "Código",
            "Nombre",
            "Categoría",
            "Descripción",
            "Precio",
            "Stock"
        ]

        self.entradas = {}

        for campo in campos:

            tk.Label(
                formulario,
                text=f"{campo} *"
            ).pack(
                anchor="w"
            )

            entrada = tk.Entry(
                formulario,
                width=45
            )

            entrada.pack(
                pady=(0, 12)
            )

            self.entradas[campo] = entrada

        tk.Button(
            formulario,
            text="Guardar",
            width=20,
            command=self.guardar
        ).pack(
            pady=20
        )

    def guardar(self):

        producto = {}

        for campo, entrada in self.entradas.items():

            producto[campo] = entrada.get()

        print("Producto:", producto)