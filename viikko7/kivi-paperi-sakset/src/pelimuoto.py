from abc import ABC, abstractmethod
from tuomari import Tuomari


class Pelimuoto(ABC):
    def __init__(self):
        self.tuomari = Tuomari()

    def pelaa(self):
        while not self.tuomari.peli_paattynyt:
            ekan_siirto = self.hae_ekan_siirto()
            if not self._onko_ok_siirto(ekan_siirto):
                break

            siirrot = self.pelaa_kierros(ekan_siirto)
            if siirrot is None:
                break

            self.tulosta_siirrot(*siirrot)
            print(self.tuomari)

        if self.tuomari.voittaja == 1:
            print("Ensimmäinen pelaaja voitti pelin!")
        elif self.tuomari.voittaja == 2:
            print("Toinen pelaaja voitti pelin!")
        print("Kiitos!")
        print(self.tuomari)

    def hae_ekan_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def hae_tokan_siirto(self, ekan_siirto, tokan_siirto=None):
        """Palauttaa toisen pelaajan siirron ensimmäisen siirron perusteella."""

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        """Pelaa yhden kierroksen ja palauttaa siirrot tai None virheellisillä siirroilla."""
        if self.tuomari.peli_paattynyt:
            return None
        if not self._onko_ok_siirto(ekan_siirto):
            return None

        tokan_siirto = self.hae_tokan_siirto(ekan_siirto, tokan_siirto)
        if not self._onko_ok_siirto(tokan_siirto):
            return None

        self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return ekan_siirto, tokan_siirto

    def tulosta_siirrot(self, _ekan_siirto, _tokan_siirto):
        """Pelimuoto voi näyttää siirroista lisätietoa."""

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
