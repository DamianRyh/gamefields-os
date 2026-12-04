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
| `siatkowka.html` | karta 12 Siatkówka, `build_volleyball.py`; `siatkowka-tile.svg` (kafelek) | 5660 |
| `silownie-plenerowe.html` | karta 13 Siłownie plenerowe i strefy ruchu, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `silownie-plenerowe-tile.svg` | 5991 |
| `tory-ocr.html` | karta 14 Tory OCR i przeszkody treningowe, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `tory-ocr-tile.svg` | 5992 |
| `scianki-tenisowe.html` | karta 15 Ścianki tenisowe i strefy odbić, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `scianki-tenisowe-tile.svg` | 5993 |
| `pumptracki.html` | karta 16 Pumptracki i tory falowe, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `pumptracki-tile.svg` | 5994 |
| `wrotkowiska.html` | karta 17 Wrotkowiska plenerowe, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `wrotkowiska-tile.svg` | 5996 |
| `tory-dla-rolek.html` | karta 18 Tory do jazdy na rolkach, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `tory-dla-rolek-tile.svg` | 5997 |
| `skateparki.html` | karta 19 Skateparki miejskie, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `skateparki-tile.svg` | 5998 |
| `parki-parkour.html` | karta 20 Parkour: parki i strefy ruchu, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `parki-parkour-tile.svg` | 6000 |
| `boule-petanque.html` | karta 21 Boule i pétanque, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `boule-petanque-tile.svg` | 6001 |
| `tenis-stolowy-plenerowy.html` | karta 22 Tenis stołowy plenerowy, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `tenis-stolowy-plenerowy-tile.svg` | 6002 |
| `szachy-i-gry-stolikowe.html` | karta 23 Szachy i gry stolikowe, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `szachy-i-gry-stolikowe-tile.svg` | 6004 |
| `bouldering-plenerowy.html` | karta 24 Bouldering plenerowy, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `bouldering-plenerowy-tile.svg` | 6005 |
| `podesty-do-tanca-i-cwiczen.html` | karta 25 Podesty do tańca i ćwiczeń, `build_new_cards.py` (`cards_engine.py`, `new_cards_a/b/c.py`); `podesty-do-tanca-i-cwiczen-tile.svg` | 6006 |

Katalog 5531: `update_catalog.py` dopisuje kafelki i pozycje ItemList kart 13–25.

Wspólne części generatorów (CSS kart, paleta, rysowanie): `cards_common.py`.

`*.live.html` to kopie treści z WordPressa (pole `content.raw`). Przy zmianie karty: pobrać aktualną treść, porównać z kopią, zmienić, opublikować.
Karty są też w Bazie wiedzy (sekcja `#karty`, `pages/wiedza-2026-11/build.py`, lista `SPORT_CARDS`) i w galerii sportów na stronie głównej (karta „Panna 1×1”).

Tryb Ambasadora Młodych: każda karta (01–25) ma przed „Czytaj dalej” blok `data-gz-cta` z linkiem `/zdobadz-boisko/?sport=<slug>`
(`zdobadz_cta()` w `cards_engine.py`). W kartach 01–12 blok dopisano bezpośrednio w treści stron WordPress (4.12.2026),
lokalne pliki HTML tych kart go nie zawierają.
