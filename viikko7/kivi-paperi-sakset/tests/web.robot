*** Settings ***
Library    Browser
Suite Setup    New Browser    chromium    headless=${TRUE}
Suite Teardown    Close Browser
Test Setup    Avaa peli

*** Variables ***
${URL}    http://127.0.0.1:5000

*** Test Cases ***
Etusivulla Voi Valita Pelimuodon
    Get Text    h1    ==    Kivi, paperi, sakset
    Get Text    .mode-grid    *=    Ihminen vastaan ihminen
    Get Text    .mode-grid    *=    Tekoäly
    Get Text    .mode-grid    *=    Parannettu tekoäly

Ihmispelin Pisteet Päivittyvät
    Click    text=Ihminen vastaan ihminen
    Click    css=label:has(input[name="eka_siirto"][value="p"])
    Click    css=label:has(input[name="toka_siirto"][value="k"])
    Click    css=button.primary-button
    Get Text    .score-card:nth-child(1) strong    ==    1
    Get Text    .score-card:nth-child(3) strong    ==    0
    Get Text    .result-text    ==    Pelaaja 1 voitti kierroksen!

Tekoälypeli Näyttää Vastustajan Siirron
    Click    css=form:has(input[name="pelimuoto"][value="tekoaly"]) button
    Click    css=label:has(input[name="eka_siirto"][value="k"])
    Click    css=button.primary-button
    Get Text    .versus    *=    Paperi
    Get Text    .score-card:nth-child(3) strong    ==    1
    Get Text    .result-text    ==    Tietokone voitti kierroksen!

Parannetun Tekoälyn Muisti Näytetään
    Click    css=form:has(input[name="pelimuoto"][value="parannettu"]) button
    Click    css=.memory-card summary
    Get Text    .memory-card    *=    Muisti on vielä tyhjä
    Click    css=label:has(input[name="eka_siirto"][value="s"])
    Click    css=button.primary-button
    Click    css=.memory-card summary
    Get Text    .memory-list    *=    Sakset
    Get Text    .memory-card    *=    etsii, mitä siirtoja olet tehnyt aiemmin

Pelimuodon Voi Vaihtaa Pelin Aikana
    Click    css=form:has(input[name="pelimuoto"][value="tekoaly"]) button
    Click    text=Vaihda pelimuotoa
    Get Text    h2    ==    Valitse pelimuoto

Peli Päättyy Kun Pelaajalla On Vähintään Kolme Voittoa Kahden Voiton Erolla
    Click    text=Ihminen vastaan ihminen

    # Tasatilanteen kautta 3–2: vähintään kolmen voiton raja täyttyy,
    # mutta kahden voiton eroa ei vielä ole.
    Click    css=label:has(input[name="eka_siirto"][value="p"])
    Click    css=label:has(input[name="toka_siirto"][value="k"])
    Click    css=button.primary-button
    Click    css=label:has(input[name="eka_siirto"][value="k"])
    Click    css=label:has(input[name="toka_siirto"][value="p"])
    Click    css=button.primary-button
    Click    css=label:has(input[name="eka_siirto"][value="p"])
    Click    css=label:has(input[name="toka_siirto"][value="k"])
    Click    css=button.primary-button
    Click    css=label:has(input[name="eka_siirto"][value="k"])
    Click    css=label:has(input[name="toka_siirto"][value="p"])
    Click    css=button.primary-button
    Click    css=label:has(input[name="eka_siirto"][value="p"])
    Click    css=label:has(input[name="toka_siirto"][value="k"])
    Click    css=button.primary-button

    Get Text    .score-card:nth-child(1) strong    ==    3
    Get Text    .score-card:nth-child(3) strong    ==    2
    Get Element Count    css=.game-over h2    ==    0
    Get Element Count    css=form[action="/pelaa"]    ==    1

    Click    css=label:has(input[name="eka_siirto"][value="p"])
    Click    css=label:has(input[name="toka_siirto"][value="k"])
    Click    css=button.primary-button
    Get Text    .score-card:nth-child(1) strong    ==    4
    Get Text    .game-over h2    ==    Pelaaja 1 voitti pelin!
    Get Element Count    css=form[action="/pelaa"]    ==    0

*** Keywords ***
Avaa peli
    New Context
    New Page    ${URL}
