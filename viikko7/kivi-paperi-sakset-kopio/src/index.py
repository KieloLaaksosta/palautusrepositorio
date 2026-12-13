from pelimuoto_tehdas import (
    luo_parannettu_tekoaly_peli,
    luo_tekoaly_peli,
    luo_kaksinpeli,
)

def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()
        print(
            "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin k, p tai s"
        )

        if vastaus == "a":
            peli = luo_kaksinpeli()
        elif vastaus == "b":
            peli = luo_tekoaly_peli()
        elif vastaus == "c":
            peli = luo_parannettu_tekoaly_peli()
        else:
            break
        peli.pelaa()


if __name__ == "__main__":
    main()
