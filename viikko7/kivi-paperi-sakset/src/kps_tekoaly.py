from tietokone_vastus import TietokoneVastus
from pelimuoto import Pelimuoto


class KPSTekoaly(Pelimuoto):
    def __init__(self, tekoaly: TietokoneVastus):
        self.tekoaly = tekoaly
        super().__init__()

    def hae_tokan_siirto(self, ekan_siirto, _tokan_siirto=None):
        siirto = self.tekoaly.anna_siirto()
        self.tekoaly.aseta_siirto(ekan_siirto)
        return siirto

    def tulosta_siirrot(self, _ekan_siirto, tokan_siirto):
        print(f"Tietokone valitsi: {tokan_siirto}")
