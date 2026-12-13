---
description: Katselmoi koko projektin koodi
agent: plan
---

# Tavoite

Katselmoi hakemiston viikko7/kivi-paperi-sakset koodi ja tarkista seuraavat näkökulmat:

- Koodin rakenne: ei perustelematonta toistiesuuta (dry)

- Single reposnsibility, moduulien, luokkien ja funktiodien tasolla

- Hyvin nimetyt muuttujat, luokat ja funktiot

- Tarvitaessa käytetty tunnettuja arkitehtuureja ja niitä on käytetty oikein. OOP kapselointi esim

- Testit ovat laadultaan hyviä, eli ne tunnistavat yleiset virheet ja rajataupset koodissa. Lisäksi testit ovat kattavia.

- Tarkista yleiset tietoturva asiat kuten ei kovakoodattuja salaisuuksia ja käyttäjän syöte validoidaan. Tässä kohdassa omalla harkinnalla mieti muita mahdollisia sudenkuoppia ja tarkista ne.

# Toiminta tapa

- Älä tarkista vain muutamaa viimeistä committia tai staging aluetta diff komenolla vaan käy läpi koko hakemisto. Sen sijaan luo ensin luettelo kaiksista projektin lähdekoodi ja testitiedostoista ja käy jokainen niistä läpi.

- Tee katselmointi itse äläkä delegoi sitä aliagentille.

- Älä tee muutoksia tiedostoihin katselmoinnin aikana

- Käy jokainen näkökulma käydään läpi omassa osiossaan. Jos osiosta on huomautettavaa mainitse se. Maintise myös jos huomautettavaa ei ole. Perustele aina vastauksesi. Huomiosta tulee mainita mitä tiedostoa ja rivejä se koskee. Lisäksi tulee aina antaa konkreettinen muutos ehdotus.

- Raprotin lopuksi luettele kaikki läpikäydyt tiedostot