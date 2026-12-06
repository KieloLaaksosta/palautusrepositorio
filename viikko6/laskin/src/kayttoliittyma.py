from tkinter import ttk, constants, StringVar

class Komento:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
    
    def kumoa(self):
        return self._sovelluslogiikka.palauta()
    
    def suorita(self, _arvo):
        raise NotImplementedError

class Summa(Komento):
    def suorita(self, arvo):
        self._sovelluslogiikka.plus(arvo)

class Erotus(Komento):
    def suorita(self, arvo):
        self._sovelluslogiikka.miinus(arvo)

class Nollaus(Komento):
    def suorita(self, _arvo):
        self._sovelluslogiikka.nollaa()

class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._root = root
        self._edellinen_komento = None

    def kaynnista(self):
        self._arvo_var = StringVar()
        self._arvo_var.set(self._sovelluslogiikka.arvo())
        self._syote_kentta = ttk.Entry(master=self._root)

        tulos_teksti = ttk.Label(textvariable=self._arvo_var)

        summa_painike = ttk.Button(
            master=self._root,
            text="Summa",
            command=lambda: self._suorita_komento(Summa(self._sovelluslogiikka))
        )

        erotus_painike = ttk.Button(
            master=self._root,
            text="Erotus",
            command=lambda: self._suorita_komento(Erotus(self._sovelluslogiikka))
        )

        self._nollaus_painike = ttk.Button(
            master=self._root,
            text="Nollaus",
            state=constants.DISABLED,
            command=lambda: self._suorita_komento(Nollaus(self._sovelluslogiikka))
        )

        self._kumoa_painike = ttk.Button(
            master=self._root,
            text="Kumoa",
            state=constants.DISABLED,
            command=lambda: self._kumoa()
        )

        tulos_teksti.grid(columnspan=4)
        self._syote_kentta.grid(columnspan=4, sticky=(constants.E, constants.W))
        summa_painike.grid(row=2, column=0)
        erotus_painike.grid(row=2, column=1)
        self._nollaus_painike.grid(row=2, column=2)
        self._kumoa_painike.grid(row=2, column=3)

    def _kumoa(self):
        if not self._edellinen_komento:
            return
        
        historiaa_jäljelle = self._edellinen_komento.kumoa()
        
        kumoa_tila = constants.NORMAL if historiaa_jäljelle else constants.DISABLED
        self._kumoa_painike["state"] = kumoa_tila
        
        if self._sovelluslogiikka.arvo() == 0:
            self._nollaus_painike["state"] = constants.DISABLED
        else:
            self._nollaus_painike["state"] = constants.NORMAL
        
        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(self._sovelluslogiikka.arvo())

    def _suorita_komento(self, komento):
        arvo = 0

        try:
            arvo = int(self._syote_kentta.get())
        except Exception:
            pass
        
        komento.suorita(arvo)
        self._edellinen_komento = komento

        self._kumoa_painike["state"] = constants.NORMAL

        if self._sovelluslogiikka.arvo() == 0:
            self._nollaus_painike["state"] = constants.DISABLED
        else:
            self._nollaus_painike["state"] = constants.NORMAL

        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(self._sovelluslogiikka.arvo())
