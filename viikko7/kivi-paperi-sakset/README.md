# Kivi, paperi, sakset

Projektissa on komentorivipelin lisäksi Flask-pohjainen web-käyttöliittymä. Se
käyttää samoja pelimuotoja, tekoälyjä ja tuomaria kuin komentoriviversio.

## Käynnistä web-käyttöliittymä

Projektin hakemistossa:

```bash
uv sync
uv run python src/web.py
```

Avaa selaimessa `http://127.0.0.1:5000`. Käyttöliittymässä voi pelata toista
ihmistä, perinteistä tekoälyä tai parannettua tekoälyä vastaan.

Tuotantokäytössä aseta Flask-istunnon salaisuus ympäristömuuttujaan
`SECRET_KEY`. Oletusarvo on tarkoitettu vain paikalliseen kehityskäyttöön.
