import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import pandas as pd
import os

class PageValidacion(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.df = pd.DataFrame()
        self.create_widgets()

    def create_widgets(self):
        ttk.Label(self, text="Validación de Datos", font=("Segoe UI", 18, "bold")).pack(pady=10)

        frame_btn = ttk.Frame(self)
        frame_btn.pack(pady=10)

        ttk.Button(frame_btn, text="Cargar CSV", command=self.load_csv).grid(row=0, column=0, padx=5)
        ttk.Button(frame_btn, text="Ver Datos", command=self.show_data).grid(row=0, column=1, padx=5)
        ttk.Button(frame_btn, text="Buscar", command=self.search_data).grid(row=0, column=2, padx=5)
        ttk.Button(frame_btn, text="Validar", command=self.validate_data).grid(row=0, column=3, padx=5)

        self.text = tk.Text(self, width=120, height=25)
        self.text.pack(pady=10)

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
        df2 = self.df.copy()
        estados = []
        for i, row in df2.iterrows():
            errs = []
            if row.isnull().any():
                errs.append("Vacíos")
            for col in df2.columns:
                if pd.api.types.is_numeric_dtype(df2[col]):
                    try:
                        if row[col] == 0:
                            errs.append(f"{col}=0")
                    except Exception:
                        pass
            if df2.duplicated().iloc[i]:
                errs.append("Duplicado")
            estados.append(", ".join(errs) if errs else "OK")
        df2['Estado_Validacion'] = estados
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, str(df2.head(200)))

    def export_excel(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "No hay datos para exportar.")
            return
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
        default_path = os.path.join(folder, "exportado_validacion.xlsx")
        try:
            self.df.to_excel(default_path, index=False)
        except Exception as e:
            messagebox.showerror("Error al exportar", str(e))
            return
        save_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")])
        if save_path:
            try:
                self.df.to_excel(save_path, index=False)
            except Exception as e:
                messagebox.showerror("Error al guardar", str(e))
                return
        messagebox.showinfo("Exportado", f"Archivo guardado en: {default_path}")
