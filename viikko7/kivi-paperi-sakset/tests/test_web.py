import sys
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import web


class PelienSiivousTest(unittest.TestCase):
    def setUp(self):
        web.pelit.clear()

    def tearDown(self):
        web.pelit.clear()

    def test_vanhentuneet_pelit_poistetaan(self):
        vanha_aika = time.monotonic() - web.PELI_TTL_SEKUNTIA
        web.pelit["vanha"] = web.PeliIstunto(object(), vanha_aika)
        web.pelit["aktiivinen"] = web.PeliIstunto(object(), time.monotonic())

        web._siivoa_pelit()

        self.assertNotIn("vanha", web.pelit)
        self.assertIn("aktiivinen", web.pelit)

    def test_pelien_maara_pysyy_asetetussa_rajassa(self):
        for peli_id in ("eka", "toka", "kolmas"):
            web.pelit[peli_id] = web.PeliIstunto(object(), time.monotonic())

        with patch.object(web, "PELIT_MAX_MAARA", 2):
            web._siivoa_pelit()

        self.assertEqual(list(web.pelit), ["toka", "kolmas"])

    def test_uuden_pelin_aloitus_poistaa_saman_istunnon_vanhan_pelin(self):
        client = web.app.test_client()

        with client:
            client.post("/uusi-peli", data={"pelimuoto": "ihminen"})
            with client.session_transaction() as flask_session:
                vanha_peli_id = flask_session["peli_id"]
                self.assertIn(vanha_peli_id, web.pelit)

            client.post("/uusi-peli", data={"pelimuoto": "tekoaly"})

            with client.session_transaction() as flask_session:
                self.assertNotEqual(flask_session["peli_id"], vanha_peli_id)
                self.assertNotIn(vanha_peli_id, web.pelit)

    def test_pelin_voittajaksi_ilmoitetaan_oikea_toisen_pelaajan_voittaessa(self):
        client = web.app.test_client()

        with client:
            client.post("/uusi-peli", data={"pelimuoto": "ihminen"})
            for _ in range(3):
                client.post(
                    "/pelaa", data={"eka_siirto": "k", "toka_siirto": "p"}
                )

            vastaus = client.get("/")

        self.assertIn(b"Pelaaja 2 voitti pelin!", vastaus.data)
        self.assertNotIn(b"Pelaaja 1 voitti pelin!", vastaus.data)


if __name__ == "__main__":
    unittest.main()
