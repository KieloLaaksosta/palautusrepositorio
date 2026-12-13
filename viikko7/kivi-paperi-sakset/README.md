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

## Robot Framework -testit

Asenna myös kehitysriippuvuudet ja selaintuki:

```bash
uv sync --all-groups
uv run rfbrowser init
```

Käynnistä web-sovellus toisessa terminaalissa porttiin 5001:

```bash
uv run python -c "import sys; sys.path.insert(0, 'src'); from web import app; app.run(port=5001)"
```

Aja testit:

```bash
uv run robot tests
```
