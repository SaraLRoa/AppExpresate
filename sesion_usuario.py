from Nodo import Nodo
from Grafo import Grafo


class SesionUsuario:
    """Mantiene el estado de navegación del usuario por el grafo."""

    def __init__(self, grafo: Grafo):
        self.grafo = grafo
        self.nodo_actual: Nodo = grafo.obtener_nodo("inicio")
        self.historial = []
        self.habilidades_identificadas = []

    def responder(self, etiqueta: str) -> Nodo:
        """Avanza al siguiente nodo según la respuesta elegida."""
        siguiente = self.nodo_actual.vecinos.get(etiqueta)
        if siguiente:
            self.historial.append((self.nodo_actual, etiqueta))
            if siguiente.habilidad:
                self.habilidades_identificadas.append(siguiente.habilidad)
            self.nodo_actual = siguiente
        return self.nodo_actual

    def reiniciar(self):
        self.nodo_actual = self.grafo.obtener_nodo("inicio")
        self.historial.clear()
        self.habilidades_identificadas.clear()

    def progreso(self) -> float:
        profundidad_max = 4
        return min(len(self.historial) / profundidad_max, 1.0)