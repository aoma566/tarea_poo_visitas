from modelos.visitante import Visitante


class VisitanteService:
    def __init__(self):
        self.lista = []

    def agregar(self, cedula, nombre, motivo):
        visitante = Visitante(cedula, nombre, motivo)
        self.lista.append(visitante)

    def listar(self):
        return self.lista

    def eliminar(self, index):
        if 0 <= index < len(self.lista):
            self.lista.pop(index)