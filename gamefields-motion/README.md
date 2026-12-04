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

Punktem odniesienia jest RC2 i jego trzy udokumentowane zestawy testów syntetycznych. Odzyskano wyniki i opis pięciu regresji walidatora. Pełne źródła skryptów z rozmowy pozostają do odzyskania. Ten etap dokłada dowód wykonania na wersjonowanej geometrii elementu ze Studio. Weryfikacja pełnej areny, jej dopasowania do sceny, postaci, retargetingu, kontaktów, renderu, eksportów wideo i praw pozostaje otwarta. `publishApproved = false`.

Następny etap GF-PILOT-001 to przypięcie konfiguracji areny i pomiar położenia kosza względem nawierzchni przed wyznaczeniem pozycji zawodników i punktów kontaktowych.
