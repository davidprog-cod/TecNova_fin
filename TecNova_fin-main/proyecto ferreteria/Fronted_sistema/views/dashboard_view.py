import tkinter as tk


class DashboardView:

    def __init__(self, root, datos_usuario):

        self.root = root
        self.datos_usuario = datos_usuario

        self.root.title(
            "TechNova - Dashboard"
        )

        self.root.geometry(
            "1200x700"
        )

        self.crear_interfaz()

    def crear_interfaz(self):

        # ==========================
        # BARRA SUPERIOR
        # ==========================

        encabezado = tk.Frame(
            self.root,
            height=70
        )

        encabezado.pack(
            fill="x"
        )

        tk.Label(
            encabezado,
            text="TechNova",
            font=("Arial", 22, "bold")
        ).pack(
            side="left",
            padx=25,
            pady=15
        )

        # ==========================
        # MENU LATERAL
        # ==========================

        menu = tk.Frame(
            self.root,
            width=220
        )

        menu.pack(
            side="left",
            fill="y"
        )

        botones = [
            ("Inicio", self.inicio),
            ("Productos", self.abrir_productos),
            ("Usuarios", self.abrir_usuarios),
            ("Roles y Permisos", self.abrir_roles),
            ("Categorías", self.abrir_categorias),
            ("Reportes", self.abrir_reportes),
            ("Configuración", self.abrir_configuracion),
            ("Cerrar Sesión", self.cerrar_sesion)
        ]

        for texto, comando in botones:

            tk.Button(
                menu,
                text=texto,
                width=22,
                height=2,
                command=comando
            ).pack(
                pady=5,
                padx=10
            )

        # ==========================
        # CONTENIDO
        # ==========================

        self.contenido = tk.Frame(
            self.root
        )

        self.contenido.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.inicio()

    def limpiar_contenido(self):

        for widget in self.contenido.winfo_children():
            widget.destroy()

    def inicio(self):

        self.limpiar_contenido()

        tk.Label(
            self.contenido,
            text="Dashboard",
            font=("Arial", 28, "bold")
        ).pack(
            pady=30
        )

        # Indicadores

        indicadores = tk.Frame(
            self.contenido
        )

        indicadores.pack(
            pady=20
        )

        datos = [
            ("Ventas hoy", "$150.00"),
            ("Total productos", "156"),
            ("Total categorías", "12"),
            ("Usuarios registrados", "8"),
            ("Total ventas", "$150.00")
        ]

        for titulo, valor in datos:

            tarjeta = tk.Frame(
                indicadores,
                relief="ridge",
                borderwidth=2,
                width=150,
                height=100
            )

            tarjeta.pack(
                side="left",
                padx=8
            )

            tarjeta.pack_propagate(False)

            tk.Label(
                tarjeta,
                text=titulo,
                font=("Arial", 10)
            ).pack(
                pady=10
            )

            tk.Label(
                tarjeta,
                text=valor,
                font=("Arial", 18, "bold")
            ).pack()

        # Actividad reciente

        tk.Label(
            self.contenido,
            text="Actividad reciente",
            font=("Arial", 18, "bold")
        ).pack(
            pady=40
        )

    def abrir_productos(self):

        from views.productos_view import ProductosView

        ProductosView(
            self.contenido,
            self.datos_usuario
        )

    def abrir_usuarios(self):

        from views.usuario_view import UsuarioView

        UsuarioView(
            self.contenido,
            self.datos_usuario
        )

    def abrir_roles(self):

        from views.roles_view import RolesView

        RolesView(
            self.contenido,
            self.datos_usuario
        )

    def abrir_categorias(self):

        self.limpiar_contenido()

        tk.Label(
            self.contenido,
            text="Categorías",
            font=("Arial", 25, "bold")
        ).pack(
            pady=50
        )

    def abrir_reportes(self):

        self.limpiar_contenido()

        tk.Label(
            self.contenido,
            text="Reportes",
            font=("Arial", 25, "bold")
        ).pack(
            pady=50
        )

    def abrir_configuracion(self):

        self.limpiar_contenido()

        tk.Label(
            self.contenido,
            text="Configuración",
            font=("Arial", 25, "bold")
        ).pack(
            pady=50
        )

    def cerrar_sesion(self):

        self.root.destroy()

        ventana = tk.Tk()

        from views.login_view import LoginView

        LoginView(ventana)

        ventana.mainloop()