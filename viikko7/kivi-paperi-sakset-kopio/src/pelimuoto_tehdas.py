from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu


def luo_kaksinpeli():
    return KPSPelaajaVsPelaaja()


def luo_tekoaly_peli():
    return KPSTekoaly(Tekoaly())


def luo_parannettu_tekoaly_peli():
    return KPSTekoaly(TekoalyParannettu(10))
