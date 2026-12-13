"""Flask-käyttöliittymä kivi-paperi-sakset-pelille."""

import os
from uuid import uuid4

from flask import Flask, abort, redirect, render_template, request, session, url_for

from pelimuoto_tehdas import (
    luo_kaksinpeli,
    luo_parannettu_tekoaly_peli,
    luo_tekoaly_peli,
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "kehityskayton-salainen-avain")

# Peliluokat ja niiden tekoälymuisti pysyvät palvelimen puolella istuntojen välillä.
pelit = {}

PELIMUODOT = {
    "ihminen": ("Ihminen vastaan ihminen", luo_kaksinpeli),
    "tekoaly": ("Tekoäly", luo_tekoaly_peli),
    "parannettu": ("Parannettu tekoäly", luo_parannettu_tekoaly_peli),
}
SIIRROT = {
    "k": ("Kivi", "✊"),
    "p": ("Paperi", "✋"),
    "s": ("Sakset", "✌️"),
}


def nykyinen_peli():
    return pelit.get(session.get("peli_id"))


@app.get("/")
def etusivu():
    peli = nykyinen_peli()
    return render_template(
        "index.html",
        pelimuodot=PELIMUODOT,
        siirrot=SIIRROT,
        peli=peli,
        tekoalyn_muisti=(
            peli.tekoaly.muistin_sisalto()
            if peli is not None and session.get("pelin_nimi") == PELIMUODOT["parannettu"][0]
            else None
        ),
        pelin_nimi=session.get("pelin_nimi"),
        voittaja=(
            "Pelaaja 1"
            if peli is not None and peli.tuomari.voittaja == 1
            else (
                "Pelaaja 2"
                if session.get("pelin_nimi") == PELIMUODOT["ihminen"][0]
                else "Tietokone"
            )
            if peli is not None and peli.tuomari.voittaja == 2
            else None
        ),
        viimeiset_siirrot=session.get("viimeiset_siirrot"),
        kierroksen_tulos=session.get("kierroksen_tulos"),
        virhe=session.pop("virhe", None),
    )


@app.post("/uusi-peli")
def uusi_peli():
    pelimuoto = request.form.get("pelimuoto")
    if pelimuoto not in PELIMUODOT:
        abort(400, description="Tuntematon pelimuoto")

    pelin_nimi, luo_peli = PELIMUODOT[pelimuoto]
    peli_id = str(uuid4())
    pelit[peli_id] = luo_peli()
    session["peli_id"] = peli_id
    session["pelin_nimi"] = pelin_nimi
    session.pop("viimeiset_siirrot", None)
    session.pop("kierroksen_tulos", None)
    return redirect(url_for("etusivu"))


@app.get("/valitse-pelimuoto")
def valitse_pelimuoto():
    peli_id = session.pop("peli_id", None)
    if peli_id is not None:
        pelit.pop(peli_id, None)
    session.pop("pelin_nimi", None)
    session.pop("viimeiset_siirrot", None)
    session.pop("kierroksen_tulos", None)
    return redirect(url_for("etusivu"))


@app.post("/pelaa")
def pelaa():
    peli = nykyinen_peli()
    if peli is None:
        return redirect(url_for("etusivu"))
    if peli.tuomari.peli_paattynyt:
        return redirect(url_for("etusivu"))

    ekan_siirto = request.form.get("eka_siirto")
    tokan_siirto = request.form.get("toka_siirto")
    if ekan_siirto not in SIIRROT or (
        session.get("pelin_nimi") == PELIMUODOT["ihminen"][0]
        and tokan_siirto not in SIIRROT
    ):
        session["virhe"] = "Valitse siirto molemmille pelaajille."
        return redirect(url_for("etusivu"))

    siirrot = peli.pelaa_kierros(ekan_siirto, tokan_siirto)
    if siirrot is None:
        session["virhe"] = "Siirto ei kelpaa. Valitse kivi, paperi tai sakset."
    else:
        session["viimeiset_siirrot"] = list(siirrot)
        if siirrot[0] == siirrot[1]:
            session["kierroksen_tulos"] = "Tasapeli!"
        elif peli.tuomari._eka_voittaa(*siirrot):
            session["kierroksen_tulos"] = "Pelaaja 1 voitti kierroksen!"
        else:
            vastustaja = (
                "Pelaaja 2"
                if session.get("pelin_nimi") == PELIMUODOT["ihminen"][0]
                else "Tietokone"
            )
            session["kierroksen_tulos"] = f"{vastustaja} voitti kierroksen!"
    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(debug=True)
