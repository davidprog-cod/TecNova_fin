import tkinter as tk
from tkinter import ttk, messagebox
import requests


class ProductosView:

    URL_API = "http://127.0.0.1:8000/productos"

    def __init__(self, parent, datos_usuario):

        self.parent = parent
        self.datos_usuario = datos_usuario

        self.crear_interfaz()

    # ========================================================
    # LIMPIAR
    # ========================================================

    def limpiar(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

    # ========================================================
    # INTERFAZ
    # ========================================================

    def crear_interfaz(self):

        self.limpiar()

        tk.Label(
            self.parent,
            text="Productos",
            font=("Arial", 26, "bold")
        ).pack(
            pady=20
        )

        # ----------------------------------------------------
        # BUSCAR
        # ----------------------------------------------------

        busqueda = tk.Frame(
            self.parent
        )

        busqueda.pack(
            fill="x",
            padx=30
        )

        tk.Label(
            busqueda,
            text="Buscar producto:"
        ).pack(
            side="left"
        )

        self.entrada_busqueda = tk.Entry(
            busqueda,
            width=30
        )

        self.entrada_busqueda.pack(
            side="left",
            padx=10
        )

        tk.Button(
            busqueda,
            text="Buscar",
            command=self.buscar
        ).pack(
            side="left"
        )

        tk.Button(
            busqueda,
            text="Agregar producto",
            command=self.agregar_producto
        ).pack(
            side="right"
        )

        # ----------------------------------------------------
        # TABLA
        # ----------------------------------------------------

        columnas = (
            "codigo",
            "nombre",
            "categoria",
            "precio",
            "stock",
            "estado"
        )

        self.tabla = ttk.Treeview(
            self.parent,
            columns=columnas,
            show="headings"
        )

        self.tabla.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )

        nombres = {
            "codigo": "Código",
            "nombre": "Producto",
            "categoria": "Categoría",
            "precio": "Precio",
            "stock": "Stock",
            "estado": "Estado"
        }

        for columna in columnas:

            self.tabla.heading(
                columna,
                text=nombres[columna]
            )

        # ----------------------------------------------------
        # CARGAR PRODUCTOS DESDE FASTAPI
        # ----------------------------------------------------

        self.cargar_productos()

    # ========================================================
    # OBTENER PRODUCTOS DESDE FASTAPI
    # ========================================================

    def cargar_productos(self):

        try:

            respuesta = requests.get(
                self.URL_API,
                timeout=5
            )

            if respuesta.status_code != 200:

                messagebox.showerror(
                    "Error",
                    "No se pudieron obtener los productos."
                )

                return

            productos = respuesta.json()

            # Limpiar tabla

            for item in self.tabla.get_children():
                self.tabla.delete(item)

            # Insertar productos

            for producto in productos:

                estado = (
                    "Activo"
                    if producto["estado"]
                    else "Inactivo"
                )

                self.tabla.insert(
                    "",
                    "end",
                    values=(
                        producto["codigo"],
                        producto["nombre"],
                        producto["categoria"],
                        f"${producto['precio']:.2f}",
                        producto["stock"],
                        estado
                    )
                )

        except requests.exceptions.ConnectionError:

            messagebox.showerror(
                "Error de conexión",
                "No se pudo conectar con FastAPI.\n\n"
                "Verifica que el backend esté ejecutándose."
            )

        except requests.exceptions.Timeout:

            messagebox.showerror(
                "Error",
                "El servidor tardó demasiado en responder."
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Ocurrió un error:\n{error}"
            )

    # ========================================================
    # BUSCAR
    # ========================================================

    def buscar(self):

        texto = self.entrada_busqueda.get().lower().strip()

        try:

            respuesta = requests.get(
                self.URL_API,
                timeout=5
            )

            if respuesta.status_code != 200:
                return

            productos = respuesta.json()

            # Limpiar tabla

            for item in self.tabla.get_children():
                self.tabla.delete(item)

            # Filtrar

            for producto in productos:

                nombre = producto["nombre"].lower()
                codigo = producto["codigo"].lower()
                categoria = producto["categoria"].lower()

                if (
                    texto in nombre
                    or texto in codigo
                    or texto in categoria
                ):

                    estado = (
                        "Activo"
                        if producto["estado"]
                        else "Inactivo"
                    )

                    self.tabla.insert(
                        "",
                        "end",
                        values=(
                            producto["codigo"],
                            producto["nombre"],
                            producto["categoria"],
                            f"${producto['precio']:.2f}",
                            producto["stock"],
                            estado
                        )
                    )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"No se pudo realizar la búsqueda:\n{error}"
            )

    # ========================================================
    # AGREGAR PRODUCTO
    # ========================================================

    def agregar_producto(self):

        from views.producto_form_view import ProductoFormView

        ProductoFormView(
            self.parent,
            self.datos_usuario
        )