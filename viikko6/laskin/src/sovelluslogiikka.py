from collections import deque


class Sovelluslogiikka:
    def __init__(self, arvo=0, max_historia=None):
        self._arvo = arvo
        self._historia = deque(maxlen=max_historia)

    def _tallenna_tila(self):
        self._historia.append(self._arvo)

    def miinus(self, operandi):
        self._tallenna_tila()
        self._arvo -= operandi

    def plus(self, operandi):
        self._tallenna_tila()
        self._arvo += operandi

    def nollaa(self):
        self._tallenna_tila()
        self._arvo = 0

    def palauta(self):
        if not self._historia:
            self._arvo = 0
            return False
        else:
            self._arvo = self._historia.pop()
            return self._historia

    def aseta_arvo(self, arvo):
        self._tallenna_tila()
        self._arvo = arvo

    def arvo(self):
        return self._arvo

    def historia(self):
        return list(self._historia)