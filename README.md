# Inside Pressure API

## Om projektet

Jag heter Omar Jbari och mitt ansvarsområde är lufttryck inomhus.
Jag har skapat ett API med Python och FastAPI som tar emot och
hämtar lufttrycksmätningar.

API:et kontrollerar att informationen är korrekt innan den sparas.
Den senaste giltiga mätningen sparas i minnet.

## Installation

```bash
python3 -m pip install -r requirements.txt
```

## Starta projektet

```bash
python3 -m uvicorn main:app --reload
```

Öppna http://127.0.0.1:8000/docs för att testa API:et.

## Endpoints

POST /api/measurements/inside/pressure
- Tar emot en ny mätning.

GET /api/measurements/inside/pressure/latest
- Hämtar den senaste mätningen.

## Statuskoder

- 200 - Mätningen hämtades.
- 201 - Mätningen sparades.
- 404 - Ingen mätning finns.
- 422 - Felaktig information.

## Testning

Jag har testat API:et manuellt med Swagger genom att
skicka både korrekta och felaktiga mätvärden.

## AI-användning

Jag har använt AI som hjälp med kod, felsökning och
dokumentation. Jag har själv kört och testat API:et
för att kontrollera att det fungerar.