# GAMEFIELDS Motion System

## Kontynuacja 3.0 RC2 · GF-PILOT-001

Pierwszy zweryfikowany krok pracy na danych ze Studio obejmuje konwersję modelu kosza na GLB w skali metrycznej. Skrypt zachowuje identyfikatory części, oznaczenia grup, geometrię trójkątów i współrzędne UV. Po ponownym imporcie GLB porównuje wynik ze źródłem. Zapisuje plik wynikowy po zaliczeniu kontroli.

### Uruchomienie

Z katalogu głównego repozytorium, z Blenderem 4.3.2 dostępnym jako `blender`:

```bash
blender -b -t 2 --python-exit-code 1 \
  --python gamefields-motion/engine/geometry/studio_mesh.py -- \
  integrations/studio/canvas-editor/public/sport-equipment/basketball-hoop.json \
  --sha256 1d9fca5942b25c7531f9cb07551998f966798ba605a1a1545be0ff7d0f0deb4f \
  --output /tmp/gamefields-basketball-hoop.glb

python3 gamefields-motion/tests/test_studio_mesh.py -v
```

Skrypt wypisuje raport JSON z sumą SHA-256 źródła, liczbą trójkątów i granicami części w metrach, w osiach Blendera. Zmienna `GAMEFIELDS_STUDIO_HOOP` pozwala uruchomić test na lokalnej kopii przypiętej wersji modelu.

### Pochodzenie geometrii

Źródło to model wyposażenia ze Studio w commicie `98e66330cc296829034e2cf84bb565b1fc2932be`, blob `acbdfa7f2e0e76e44a547efe8e193244f9d627f1`. Konwersja osi używa mapowania `(x, y, z) → (x, -z, y)`, bez zmiany skali. Import dotyczy lokalnej geometrii kosza. Pozycję kosza względem nawierzchni wyznaczy konfiguracja areny. Materiały należy odtworzyć z konfiguracji Studio przed oceną wizualną.

### Weryfikacja

| Sprawdzenie | Wynik |
| --- | --- |
| Blender 4.3.2 · Studio JSON → Blender → GLB → Blender | PASS · 21 części i 1008 trójkątów |
| Pozycje, orientacja trójkątów, UV i grupy | PASS · pozycje i UV porównane po zaokrągleniu do 5 miejsc dziesiętnych |
| Kontrola sumy SHA-256 | PASS · błędna suma zatrzymała import i zachowała dotychczasowy plik wyjściowy |
| Górna krawędź obręczy w lokalnych osiach modelu | 3,050 m · dolna krawędź 3,014 m |
| Wysokość i szerokość tablicy w modelu | 1,050 × 1,800 m |

### Stan pilotażu

Punktem odniesienia jest RC2 i jego trzy udokumentowane zestawy testów syntetycznych. Odzyskano wyniki i opis pięciu regresji walidatora. Pełne źródła skryptów z rozmowy pozostają do odzyskania. Ten etap dokłada dowód wykonania na wersjonowanej geometrii elementu ze Studio. Weryfikacja geometrii produkcyjnej, postaci, retargetingu, kontaktów, renderu, eksportów wideo i praw pozostaje otwarta. `publishApproved = false`.

### Kalibracja płyty i kosza 3×3 · GF-PILOT-001

Wariant pilotażowy wykorzystuje płytę `basketball-3x3` z jednym koszem. Skrypt wywołuje funkcję pozycjonującą wyposażenie bezpośrednio z kodu Studio. Manifest sceny przypina sześć plików źródłowych za pomocą SHA-256. Blender składa geometrię w metrach, eksportuje GLB, importuje go ponownie i sprawdza położenia, identyfikatory części, orientację trójkątów i UV. Wynik zastępuje plik docelowy po pomyślnej kalibracji.

Z katalogu głównego repozytorium (Node.js 24 i Blender 4.3.2):

```bash
blender -b -t 2 --python-exit-code 1 \
  --python gamefields-motion/engine/geometry/calibrate_court.py -- \
  --output /tmp/gamefields-pilot-court.glb
python3 -m unittest discover -s gamefields-motion/tests -v
```

Skrypt wypisuje raport JSON z pomiarami i rewizją źródeł. Test integracyjny potwierdza 23 części, 1020 trójkątów, płytę 18 × 14 m na Z = 0 i górną krawędź obręczy 3,050 m nad płytą. Środek obręczy leży 3,575 m od najbliższej krawędzi płyty. Pole gry 15 × 11 m pochodzi z katalogu Studio. Linie, grafika i materiały pozostają do przeniesienia z renderera Studio.

Manifest wyposażenia oznacza kosz jako model koncepcyjny. Do zaliczenia G01 potrzeba zweryfikowanej geometrii wybranego produktu, a do pomiaru kontaktów zawodników także danych o liniach, postaciach i ruchu. Historyczne zestawy RC2 nie wchodzą w skład trzech uruchamialnych testów geometrii.

Dalszy etap to przypięcie wymiarów i wersji wyposażenia docelowego oraz odczyt linii gry przed ustawieniem zawodników i planowaniem kontaktów piłki.

### Podgląd ruchu na modelu 3D · GF-PILOT-001

Po wykonaniu kalibracji użyj wygenerowanego GLB jako wejścia dla Blendera.
Odtworzenie podglądu wymaga Blendera 4.3.2, FFmpeg i pustego katalogu klatek.

```bash
blender -b -t 4 --python-exit-code 1 \
  --python gamefields-motion/factory/preview_court_motion.py -- \
  --court /tmp/gamefields-pilot-court.glb --frames /tmp/gamefields-pilot-frames
ffmpeg -framerate 30 -start_number 1 -i /tmp/gamefields-pilot-frames/frame-%04d.png \
  -frames:v 90 -c:v libx264 -pix_fmt yuv420p -movflags +faststart /tmp/gamefields-pilot.mp4
```

Skrypt odczytuje wysokość nawierzchni i położenie obręczy z zaimportowanej
geometrii. Przed renderem kontroluje kontakt piłki z posadzką, wysokość
maksymalną i zgodność pozycji na końcu pętli. Film zawiera 90 klatek
w rozdzielczości 960 × 540 przy 30 FPS i trzy jednosekundowe cykle ruchu.
Uproszczony model odbicia jest idealnie sprężysty. Render używa roboczych
kolorów i pokazuje scenę przed przeniesieniem grafiki oraz linii ze Studio.
Do animacji zawodnika potrzebne są licencjonowany model ze szkieletem
i klip ruchu oraz pomiary kontaktów dłoni, stóp i piłki.

### GF-PILOT-002 · Panna Court

Skrypt importuje dokładny GLB konstrukcji wskazany przez podgląd Panna Court
w Studio oraz osobną nawierzchnię Studio. Weryfikuje sumy SHA-256 obu
źródeł. Blender analizuje 142 części konstrukcji i dwa otwory bramkowe.

```bash
blender -b -t 4 --python-exit-code 1 \
  --python gamefields-motion/factory/preview_panna_motion.py -- \
  --frames /tmp/gamefields-panna-frames
ffmpeg -framerate 30 -start_number 1 -i /tmp/gamefields-panna-frames/frame-%04d.png \
  -frames:v 96 -c:v libx264 -pix_fmt yuv420p -movflags +faststart /tmp/gamefields-panna.mp4
```

W obu otworach zmierzono ok. 1,401 m szerokości między elementami ramy
na wysokości środka piłki i 0,548 m wysokości od nawierzchni do spodu
nadproża w jego osi. Są to dwa różne przekroje modelu, do celów animacji.
Dwie proste trajektorie piłki o średnicy 0,20 m mają co najmniej 0,057 m
obliczonego odstępu od siatki konstrukcji. Odstęp uwzględnia promień
piłki i połowę odstępu między próbkami ciągłego odcinka. Ruch kończy się
we wnęce bramki. Podgląd używa stałej prędkości i wysokości, roboczych
kolorów oraz osobnego kadru na każdy kierunek. Nie odwzorowuje fizyki
po opuszczeniu płyty, kontaktu ze stopą ani animacji zawodników.
