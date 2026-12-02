# Karty sportów (/karty-sportow/)

Sekcję zbudował ChatGPT bezpośrednio na stronie 1.12.2026: jeden sport na jednej karcie do druku/PDF
(opis gry, w skrócie, gdzie, teren, parametry, wykonanie, otoczenie, pytania).

| Plik | Strona | ID |
|---|---|---|
| `karty-sportow.live.html` | /karty-sportow/ (strona zbiorcza, stan z 1.12 przed zmianą) | 5531 |
| `karty-sportow.html` | ta sama strona z aktywną kartą 03 (kafelek ze schematem 15 × 11 m, ItemList w JSON-LD) | 5531 |
| `pilka-uliczna-panna.live.html` | karta 01 | 5532 |
| `pilka-uliczna-3x3.live.html` | karta 02 | 5538 |
| `koszykowka-3x3.live.html` | karta 03 (szkic ChatGPT, publikowana bez zmian treści) | 5542 |
| `teqball.html` | karta 05 Teqball, generowana przez `build_teqball.py` (CSS z karty 03, treść i rysunki nowe); `teqball-tile.svg` to schemat na kafelek | 5574 |
| `street-workout.html` | karta 04 Street workout i kalistenika, `build_workout.py`; `street-workout-tile.svg` (kafelek), `gf-karta-street-workout.webp` (obrazek do Bazy wiedzy, media 5577) | 5578 |
| `boisko-wielofunkcyjne.html` | karta 06 Boisko wielofunkcyjne, `build_multisport.py`; `boisko-wielofunkcyjne-tile.svg` (kafelek) | 5581 |
| `pickleball.html` | karta 07 Pickleball, `build_pickleball.py`; `pickleball-tile.svg` (kafelek) | 5626 |
| `kort-tenisowy.html` | karta 08 Tenis, `build_tennis.py`; `kort-tenisowy-tile.svg` (kafelek) | 5630 |
| `koszykowka.html` | karta 09 Koszykówka (pełne boisko), `build_basketball.py`; `koszykowka-tile.svg` (kafelek) | 5634 |
| `padel.html` | karta 10 Padel, `build_padel.py`; `padel-tile.svg` (kafelek) | 5642 |
| `futsal.html` | karta 11 Futsal, `build_futsal.py`; `futsal-tile.svg` (kafelek) | 5646 |
| `siatkowka.html` | karta 12 Siatkówka, `build_volleyball.py`; `siatkowka-tile.svg` (kafelek) | nowa |

Wspólne części generatorów (CSS kart, paleta, rysowanie): `cards_common.py`.

`*.live.html` to kopie treści z WordPressa (pole `content.raw`). Przy zmianie karty: pobrać aktualną treść, porównać z kopią, zmienić, opublikować.
Karty są też w Bazie wiedzy (sekcja `#karty`, `pages/wiedza-2026-11/build.py`, lista `SPORT_CARDS`) i w galerii sportów na stronie głównej (karta „Panna 1×1”).
