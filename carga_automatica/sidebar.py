import tkinter as tk
from tkinter import ttk

class Sidebar(tk.Frame):
    def __init__(self, master, change_page_callback):
        super().__init__(master, bg="#2c3e50", width=220)
        self.change_page_callback = change_page_callback
        self.create_buttons()

    def create_buttons(self):
        pages = [
            "Carga",
            "Validación",
            "Carga Venta Neta y Volumen",
            "Carga Interco",
            "Carga OBZ",
            "Reportes"
        ]
        lbl = tk.Label(self, text="Menú Principal", bg="#2c3e50", fg="white", font=("Segoe UI", 14, "bold"))
        lbl.pack(pady=20)
        for p in pages:
            btn = ttk.Button(self, text=p, command=lambda name=p: self.change_page_callback(name))
            btn.pack(pady=8, padx=12, fill="x")
