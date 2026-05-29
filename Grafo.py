from Nodo import Nodo


class Grafo:
    """Grafo dirigido que modela el flujo de la aplicación."""

    def __init__(self):
        self.nodos = {}

    def agregar_nodo(self, nodo: Nodo):
        self.nodos[nodo.id] = nodo

    def obtener_nodo(self, id_):
        return self.nodos.get(id_)

    def conectar(self, id_origen, etiqueta, id_destino):
        origen = self.nodos[id_origen]
        destino = self.nodos[id_destino]
        origen.agregar_arista(etiqueta, destino)