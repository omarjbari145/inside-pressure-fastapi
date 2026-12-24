# Testresultat – Inside Pressure API

Testare: Omar Jbari
Datum: 2026-12-24
Testverktyg: Swagger
Testmetod: Manuell testning

| ID | Testfall | Förväntat resultat | Faktiskt resultat |
|---|---|---|---|
| TC01 | Ingen sparad mätning | 404 | 404 - PASS |
| TC02 | Giltig mätning | 201 | 201 - PASS |
| TC03 | Hämta mätning | 200 | 200, 1018.6 hPa - PASS |
| TC04 | Fel mätenhet | 422, oförändrad mätning | 422, oförändrad mätning - PASS |
| TC05 | Tomt deviceId | 422 | 422 - PASS |
| TC06 | DeviceId med blanksteg | 422 | 422 - PASS |
| TC07 | Ogiltigt mätvärde | 422 | 422 - PASS |
| TC08 | Tidpunkt utan tidszon | 422 | 422 - PASS |
| TC09 | Ogiltig tidpunkt | 422 | 422 - PASS |
| TC10 | Tomt anrop | 422 | 422 - PASS |
| TC11 | DeviceId saknas | 422 | 422 - PASS |
| TC12 | Type saknas | 422 | 422 - PASS |
| TC13 | Location saknas | 422 | 422 - PASS |
| TC14 | Value saknas | 422 | 422 - PASS |
| TC15 | Unit saknas | 422 | 422 - PASS |
| TC16 | Timestamp saknas | 422 | 422 - PASS |
| TC17 | Oändligt mätvärde | 422 | 422 - PASS |
| TC18 | Mätning med relay-format | 201 | 201 - PASS |

## Sammanfattning

Jag har testat API:et manuellt med Swagger.
API:et accepterar giltiga mätningar och nekar felaktig
information. Testerna visar även att felaktig information
inte ersätter den tidigare giltiga mätningen.