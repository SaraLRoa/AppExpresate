class Nodo:
    """Representa un estado / pregunta / habilidad en el grafo."""

    def __init__(self, id_, tipo, texto, consejo="", habilidad="", icono=""):
        self.id = id_
        self.tipo = tipo
        self.texto = texto
        self.consejo = consejo
        self.habilidad = habilidad
        self.icono = icono
        self.vecinos = {}

    def agregar_arista(self, etiqueta, nodo_destino):
        self.vecinos[etiqueta] = nodo_destino

    def __repr__(self):
        return f"Nodo({self.id}, {self.tipo})"