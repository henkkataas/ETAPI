Edistynyt tiedonhallintakurssille api toteutettuna RestFULL FastAPI:lla.

## Arkkitehtuuri ja Tietoturva

### 1. Edistynyt validointi ja tietoturva
- Pydantic-mallit: Kaikki rajapinnan vastaukset ja syötteet on tyypitetty Pydanticin schemas.py -malleilla. Tämä estää viallisen datan ja takaa, että rajapinta palauttaa vain määritellyn mukaista tietoa.
- Parametrisoidut haut: Kaikki SQL-kyselyt käyttävät parametrisointia, mikä eliminoi SQL-injektioiden riskin, kuten luennolla mainittiin.
- Virheenmääritys: Rajapinta palauttaa selkeät HTTP-virhekoodit (esim. 404 Not Found), jos dataa ei löydy.

### 2. Suorituskyky ja rajapinta-arkkitehtuuri
- FastAPI: Käytetty modernia asynkronista FastAPI-kehystä, joka on suorituskykyinen Python-työkalu.
- SQL-aggregaatiot: Keskiarvo- ja lukumääräkyselyt AVG ja COUNT suoritetaan suoraan tietokantatasolla käyttäen SQL-funktioita, mikä minimoi verkkoliikenteen ja nopeuttaa vasteaikoja.

## Rajapinnan käyttö
- GET /measurements/{location_id}?date=YYYY-MM-DD - Päivän mittaukset
- GET /measurements/{location_id}/count - Mittausten kokonaismäärä
- GET /average/{location_id}/{parameter}?date=YYYY-MM-DD - Päivittäinen keskiarvo

## Asennus
1. `pip install -r requirements.txt`
2. `uvicorn main:app --reload`
