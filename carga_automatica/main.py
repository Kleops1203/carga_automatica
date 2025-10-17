import tkinter as tk
from tkinter import ttk, messagebox
from sidebar import Sidebar
from pages.page_carga import PageCarga
from pages.page_validacion import PageValidacion
from pages.page_carga_venta import PageCargaVenta
from pages.page_interco import PageInterco
from pages.page_obz import PageOBZ
from pages.page_reportes import PageReportes
import os

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Carga Automática VMA")
        self.geometry("1100x700")
        # intenta cargar icono, si falla lo ignora (así puedes reemplazar logo.ico luego)
        try:
            self.iconbitmap(os.path.join("assets","logo.ico"))
        except Exception:
            pass
        self.resizable(False, False)

        self.sidebar = Sidebar(self, self.change_page)
        self.sidebar.pack(side="left", fill="y")

        self.container = ttk.Frame(self)
        self.container.pack(side="right", fill="both", expand=True)

        self.pages = {}
        self.create_pages()
        self.show_page("Carga")

    def create_pages(self):
        self.pages["Carga"] = PageCarga(self.container)
        self.pages["Validación"] = PageValidacion(self.container)
        self.pages["Carga Venta Neta y Volumen"] = PageCargaVenta(self.container)
        self.pages["Carga Interco"] = PageInterco(self.container)
        self.pages["Carga OBZ"] = PageOBZ(self.container)
        self.pages["Reportes"] = PageReportes(self.container)

        for page in self.pages.values():
            page.grid(row=0, column=0, sticky="nsew")

    def show_page(self, page_name):
        frame = self.pages[page_name]
        frame.tkraise()

    def change_page(self, page_name):
        self.show_page(page_name)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
