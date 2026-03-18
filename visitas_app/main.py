import tkinter as tk
from servicios.visitante_servicio import VisitanteService
from ui.app_tkinter import App

if __name__ == "__main__":
    root = tk.Tk()
    service = VisitanteService()
    app = App(root, service)
    root.mainloop()