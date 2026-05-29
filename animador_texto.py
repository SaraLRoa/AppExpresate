import tkinter as tk


class AnimadorTexto:
    """Escribe texto carácter a carácter en un widget Text."""

    def __init__(self, widget: tk.Text, texto: str, delay_ms=18, callback=None):
        self.widget = widget
        self.texto = texto
        self.delay = delay_ms
        self.callback = callback
        self._idx = 0
        self._activo = True

    def iniciar(self):
        self._escribir()

    def detener(self):
        self._activo = False

    def _escribir(self):
        if not self._activo:
            return
        if self._idx < len(self.texto):
            self.widget.config(state="normal")
            self.widget.insert("end", self.texto[self._idx])
            self.widget.see("end")
            self.widget.config(state="disabled")
            self._idx += 1
            self.widget.after(self.delay, self._escribir)
        else:
            if self.callback:
                self.callback()