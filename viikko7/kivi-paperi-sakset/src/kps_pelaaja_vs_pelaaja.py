from pelimuoto import Pelimuoto


class KPSPelaajaVsPelaaja(Pelimuoto):
    def hae_tokan_siirto(self, _ekan_siirto, tokan_siirto=None):
        if tokan_siirto is not None:
            return tokan_siirto
        return input("Toisen pelaajan siirto: ")
