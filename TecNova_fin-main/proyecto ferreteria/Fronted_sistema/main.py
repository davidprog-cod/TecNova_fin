"""
Punto de entrada del frontend TechNova / CONSTRUMAX.
"""

import tkinter as tk

from views.login_view import LoginView


def main():

    ventana = tk.Tk()

    LoginView(ventana)

    ventana.mainloop()


if __name__ == "__main__":
    main()