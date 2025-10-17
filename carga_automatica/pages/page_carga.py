import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import pandas as pd
import os

class PageCarga(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.df = pd.DataFrame()
        self.create_widgets()

    def create_widgets(self):
        ttk.Label(self, text="Carga de Datos", font=("Segoe UI", 18, "bold")).pack(pady=10)

        frame_btn = ttk.Frame(self)
        frame_btn.pack(pady=10)

        ttk.Button(frame_btn, text="Cargar CSV", command=self.load_csv).grid(row=0, column=0, padx=5)
        ttk.Button(frame_btn, text="Ver Datos", command=self.show_data).grid(row=0, column=1, padx=5)
        ttk.Button(frame_btn, text="Buscar", command=self.search_data).grid(row=0, column=2, padx=5)
        ttk.Button(frame_btn, text="Validar", command=self.validate_data).grid(row=0, column=3, padx=5)

        # cuadro editable (simple)
        self.text = tk.Text(self, width=120, height=25)
        self.text.pack(pady=10)

        # boton export debajo del cuadro
        ttk.Button(self, text="Exportar a Excel", command=self.export_excel).pack(pady=10)

    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return
        try:
            self.df = pd.read_csv(file_path)
            self.text.delete("1.0", tk.END)
            self.text.insert(tk.END, str(self.df.head()))
            messagebox.showinfo("Carga", "Archivo cargado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_data(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "Primero carga un archivo CSV.")
            return
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, str(self.df))

    def search_data(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "No hay datos cargados.")
            return
        term = simpledialog.askstring("Buscar", "Ingrese término de búsqueda:")
        if not term:
            return
        result = self.df[self.df.apply(lambda row: row.astype(str).str.contains(term, case=False).any(), axis=1)]
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, str(result))

    def validate_data(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "Primero carga datos.")
            return
        errores = []
        total_nulls = self.df.isnull().sum().sum()
        if total_nulls > 0:
            errores.append(f"Hay {total_nulls} celdas vacías en el dataset.")

        zero_info = []
        for col in self.df.columns:
            zeros = (self.df[col] == 0).sum() if pd.api.types.is_numeric_dtype(self.df[col]) else 0
            if zeros > 0:
                zero_info.append(f"{col}: {zeros} ceros")
        if zero_info:
            errores.append("Ceros por columna: " + "; ".join(zero_info))

        dup = self.df.duplicated().sum()
        if dup > 0:
            errores.append(f"Filas duplicadas: {dup}")

        if errores:
            self.text.delete("1.0", tk.END)
            self.text.insert(tk.END, "\\n".join(errores))
        else:
            messagebox.showinfo("Validación", "No se encontraron errores.")

    def export_excel(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "No hay datos para exportar.")
            return
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
        default_path = os.path.join(folder, "exportado_carga.xlsx")
        try:
            self.df.to_excel(default_path, index=False)
        except Exception as e:
            messagebox.showerror("Error al exportar", str(e))
            return
        # además abre diálogo para elegir ruta manual si desea
        save_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")])
        if save_path:
            try:
                self.df.to_excel(save_path, index=False)
            except Exception as e:
                messagebox.showerror("Error al guardar", str(e))
                return
        messagebox.showinfo("Exportado", f"Archivo guardado en: {default_path}")
