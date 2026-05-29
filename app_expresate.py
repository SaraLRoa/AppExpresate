import tkinter as tk
from tkinter import ttk

from ConstructorGrafo import ConstructorGrafo
from sesion_usuario import SesionUsuario
from animador_texto import AnimadorTexto
from panel_grafo import PanelGrafo


COLORES = {
    "fondo":        "#0F0F1A",
    "panel":        "#1A1A2E",
    "acento":       "#E94560",
    "acento2":      "#0F3460",
    "texto":        "#EAEAEA",
    "texto_suave":  "#8892B0",
    "boton_bg":     "#16213E",
    "boton_hover":  "#E94560",
    "verde":        "#43D9AD",
    "amarillo":     "#FFD700",
    "borde":        "#2A2A4A",
}

FUENTES = {
    "titulo":    ("Georgia", 20, "bold"),
    "subtitulo": ("Georgia", 13, "italic"),
    "pregunta":  ("Helvetica", 14, "bold"),
    "consejo":   ("Helvetica", 11),
    "boton":     ("Helvetica", 11, "bold"),
    "icono":     ("Segoe UI Emoji", 36),
    "pequena":   ("Helvetica", 9),
}


class AppExpresateMejor(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Exprésate Mejor 🎤")
        self.geometry("780x620")
        self.configure(bg=COLORES["fondo"])

        self.grafo = ConstructorGrafo.construir()
        self.sesion = SesionUsuario(self.grafo)

        self._animador = None

        self._build_ui()
        self._mostrar_bienvenida()

    def _build_ui(self):

        self.panel_grafo = PanelGrafo(self, height=60)
        self.panel_grafo.pack(fill="x", padx=20, pady=(8, 0))

        self.lbl_pregunta = tk.Label(
            self,
            font=FUENTES["pregunta"],
            bg=COLORES["panel"],
            fg=COLORES["texto"],
            wraplength=500,
            justify="left",
            padx=15,
            pady=15
        )
        self.lbl_pregunta.pack(fill="x", padx=20, pady=20)

        self.txt_consejo = tk.Text(
            self,
            height=5,
            font=FUENTES["consejo"],
            bg=COLORES["acento2"],
            fg=COLORES["texto"],
            relief="flat",
            state="disabled",
            wrap="word"
        )
        self.txt_consejo.pack(fill="x", padx=20)

        self.frame_botones = tk.Frame(
            self,
            bg=COLORES["fondo"]
        )
        self.frame_botones.pack(fill="both", expand=True, padx=20, pady=20)

        pie = tk.Frame(self, bg=COLORES["panel"], pady=6)
        pie.pack(fill="x", side="bottom")

        tk.Label(
            pie,
            text="Progreso:",
            font=FUENTES["pequena"],
            bg=COLORES["panel"],
            fg=COLORES["texto_suave"]
        ).pack(side="left", padx=10)

        self.barra_var = tk.DoubleVar(value=0)

        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Verde.Horizontal.TProgressbar",
            troughcolor=COLORES["borde"],
            background=COLORES["verde"],
            bordercolor=COLORES["fondo"],
            lightcolor=COLORES["verde"],
            darkcolor=COLORES["verde"]
        )

        self.barra = ttk.Progressbar(
            pie,
            variable=self.barra_var,
            maximum=100,
            length=300,
            style="Verde.Horizontal.TProgressbar"
        )

        self.barra.pack(side="left", padx=5)

        self.lbl_pct = tk.Label(
            pie,
            text="0%",
            font=FUENTES["pequena"],
            bg=COLORES["panel"],
            fg=COLORES["verde"]
        )

        self.lbl_pct.pack(side="left")

    def _mostrar_bienvenida(self):

        self.lbl_pregunta.config(
            text="¡Hola! Soy tu guía para mejorar tu expresión en público."
        )

        self._animar_consejo(
            "Hablar en público es una habilidad que se aprende."
        )

        self._limpiar_botones()

        btn = self._crear_boton(
            "Comenzar →",
            lambda: self._mostrar_nodo()
        )

        btn.pack(pady=20)

        self.panel_grafo.set_paso(0)
        self._actualizar_progreso(0)

    def _mostrar_nodo(self, nodo=None):

        if nodo is None:
            nodo = self.sesion.nodo_actual

        self.lbl_pregunta.config(text=nodo.texto)

        self._animar_consejo(nodo.consejo)

        self._limpiar_botones()

        if nodo.tipo == "pregunta":

            for etiq in nodo.vecinos.keys():

                e = etiq

                btn = self._crear_boton(
                    e,
                    lambda x=e: self._on_respuesta(x)
                )

                btn.pack(fill="x", pady=3)

        elif nodo.tipo == "habilidad":

            btn = self._crear_boton(
                list(nodo.vecinos.keys())[0],
                lambda: self._on_respuesta(
                    list(nodo.vecinos.keys())[0]
                )
            )

            btn.pack(pady=20)

        elif nodo.tipo == "final":

            btn = self._crear_boton(
                "↺ Volver a empezar",
                self._reiniciar
            )

            btn.pack(pady=10)

        progreso = self.sesion.progreso()

        self._actualizar_progreso(progreso)

        paso = int(progreso * 4)

        self.panel_grafo.set_paso(min(paso, 4))

    def _on_respuesta(self, etiqueta: str):

        siguiente = self.sesion.responder(etiqueta)

        self._mostrar_nodo(siguiente)

    def _reiniciar(self):

        self.sesion.reiniciar()

        self._mostrar_bienvenida()

    def _limpiar_botones(self):

        for w in self.frame_botones.winfo_children():
            w.destroy()

    def _crear_boton(self, texto, comando):

        return tk.Button(
            self.frame_botones,
            text=texto,
            font=FUENTES["boton"],
            bg=COLORES["boton_bg"],
            fg=COLORES["texto"],
            activebackground=COLORES["acento"],
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=6,
            command=comando
        )

    def _animar_consejo(self, texto: str):

        if self._animador:
            self._animador.detener()

        self.txt_consejo.config(state="normal")
        self.txt_consejo.delete("1.0", "end")
        self.txt_consejo.config(state="disabled")

        if texto:

            self._animador = AnimadorTexto(
                self.txt_consejo,
                texto,
                delay_ms=14
            )

            self._animador.iniciar()

    def _actualizar_progreso(self, valor_01: float):

        pct = int(valor_01 * 100)

        self.barra_var.set(pct)

        self.lbl_pct.config(text=f"{pct}%")