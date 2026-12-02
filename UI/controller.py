from model.model import Model

class Controller:
    def __init__(self, view, model: Model):
        self._view = view
        self._model = model

    def handle_statistiche(self, e):
        valore = self._view.dd_serate.value
        if valore is None:
            self._view.avviso("Seleziona prima il numero di serate!")
            return

        n = int(valore)
        lista = self._model.handle_statistiche(n)
        self._view.mostra(lista)


    def handle_programma(self, e):
        pass
