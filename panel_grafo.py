import tkinter as tk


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


class PanelGrafo(tk.Canvas):
    """Mini-visualización del grafo de progreso."""

    NODOS_ORDEN = [
        ("inicio", "🌟", "Inicio"),
        ("gusto", "❤️", "Gustos"),
        ("miedo", "😰", "Miedo"),
        ("habilidad", "💡", "Habilidad"),
        ("final", "🏅", "¡Listo!"),
    ]

    def __init__(self, parent, **kw):
        super().__init__(parent, bg=COLORES["fondo"],
                         highlightthickness=0, **kw)
        self.paso_actual = 0
        self.bind("<Configure>", lambda e: self.dibujar())

    def set_paso(self, paso):
        self.paso_actual = paso
        self.dibujar()

    def dibujar(self):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 10:
            return

        n = len(self.NODOS_ORDEN)
        margen = 30
        espacio = (w - 2 * margen) / (n - 1)
        cy = h // 2
        r = 14

        for i, (_, icono, label) in enumerate(self.NODOS_ORDEN):
            cx = int(margen + i * espacio)

            if i > 0:
                cx_prev = int(margen + (i - 1) * espacio)
                color_linea = COLORES["verde"] if i <= self.paso_actual else COLORES["borde"]
                self.create_line(cx_prev + r, cy, cx - r, cy,
                                    fill=color_linea, width=2)

            if i < self.paso_actual:
                fill = COLORES["verde"]
                outline = COLORES["verde"]
            elif i == self.paso_actual:
                fill = COLORES["acento"]
                outline = COLORES["amarillo"]
            else:
                fill = COLORES["boton_bg"]
                outline = COLORES["borde"]

            self.create_oval(cx - r, cy - r, cx + r, cy + r,
                                fill=fill, outline=outline, width=2)

            self.create_text(cx, cy, text=icono,
                                font=("Segoe UI Emoji", 10), fill="white")

            color_label = COLORES["verde"] if i <= self.paso_actual else COLORES["texto_suave"]
            self.create_text(cx, cy + r + 12, text=label,
                                font=("Helvetica", 7, "bold"),
                                fill=color_label)