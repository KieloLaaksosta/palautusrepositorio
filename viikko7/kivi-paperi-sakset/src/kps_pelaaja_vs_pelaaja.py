from pelimuoto import Pelimuoto


class KPSPelaajaVsPelaaja(Pelimuoto):
    def hae_tokan_siirto(self, _ekan_siirto):
        return input("Toisen pelaajan siirto: ")
