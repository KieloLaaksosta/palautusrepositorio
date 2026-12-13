from abc import ABC, abstractmethod
from tuomari import Tuomari


class Pelimuoto(ABC):
    def __init__(self):
        self.tuomari = Tuomari()

    def pelaa(self):
        while True:
            ekan_siirto = self.hae_ekan_siirto()
            if not self._onko_ok_siirto(ekan_siirto):
                break

            tokan_siirto = self.hae_tokan_siirto(ekan_siirto)
            if not self._onko_ok_siirto(tokan_siirto):
                break

            self.tulosta_siirrot(ekan_siirto, tokan_siirto)
            self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(self.tuomari)

        print("Kiitos!")
        print(self.tuomari)

    def hae_ekan_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def hae_tokan_siirto(self, ekan_siirto):
        """Palauttaa toisen pelaajan siirron ensimmäisen siirron perusteella."""

    def tulosta_siirrot(self, _ekan_siirto, _tokan_siirto):
        """Pelimuoto voi näyttää siirroista lisätietoa."""

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
