import tkinter as tk
from tkinter import messagebox


def centrar_ventana(root, ancho, alto):
    root.update_idletasks()
    pantalla_ancho = root.winfo_screenwidth()
    pantalla_alto = root.winfo_screenheight()

    x = int((pantalla_ancho / 2) - (ancho / 2))
    y = int((pantalla_alto / 2) - (alto / 2))

    root.geometry(f"{ancho}x{alto}+{x}+{y}")


class App:
    def __init__(self, root, service):
        self.root = root
        self.service = service

        self.root.title("Registro de Visitantes")
        centrar_ventana(self.root, 500, 550)
        self.root.resizable(False, False)

        # Título
        tk.Label(
            root,
            text="Sistema de Registro de Visitantes",
            font=("Arial", 14, "bold")
        ).pack(pady=15)

        # Cédula
        tk.Label(root, text="Cédula", font=("Arial", 11)).pack(pady=(5, 2))
        self.cedula = tk.Entry(root, width=40, font=("Arial", 11))
        self.cedula.pack(pady=5)

        # Nombre
        tk.Label(root, text="Nombre", font=("Arial", 11)).pack(pady=(10, 2))
        self.nombre = tk.Entry(root, width=40, font=("Arial", 11))
        self.nombre.pack(pady=5)

        # Motivo
        tk.Label(root, text="Motivo", font=("Arial", 11)).pack(pady=(10, 2))
        self.motivo = tk.Entry(root, width=40, font=("Arial", 11))
        self.motivo.pack(pady=5)

        # Frame botones
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=15)

        tk.Button(
            frame_botones,
            text="Registrar",
            width=12,
            command=self.registrar
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_botones,
            text="Eliminar",
            width=12,
            command=self.eliminar
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame_botones,
            text="Limpiar",
            width=12,
            command=self.limpiar
        ).grid(row=0, column=2, padx=5)

        # Lista
        tk.Label(root, text="Visitantes Registrados", font=("Arial", 11, "bold")).pack(pady=(10, 5))

        self.lista = tk.Listbox(root, width=60, height=15, font=("Arial", 10))
        self.lista.pack(pady=10)

    def registrar(self):
        cedula = self.cedula.get().strip()
        nombre = self.nombre.get().strip()
        motivo = self.motivo.get().strip()

        if not cedula or not nombre or not motivo:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        self.service.agregar(cedula, nombre, motivo)
        self.actualizar_lista()
        self.limpiar()
        messagebox.showinfo("Éxito", "Visitante registrado correctamente")

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for v in self.service.listar():
            self.lista.insert(tk.END, f"{v.cedula} - {v.nombre} - {v.motivo}")

    def eliminar(self):
        seleccionado = self.lista.curselection()
        if not seleccionado:
            messagebox.showwarning("Aviso", "Seleccione un registro para eliminar")
            return

        self.service.eliminar(seleccionado[0])
        self.actualizar_lista()
        messagebox.showinfo("Éxito", "Registro eliminado correctamente")

    def limpiar(self):
        self.cedula.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.motivo.delete(0, tk.END)
        self.cedula.focus()