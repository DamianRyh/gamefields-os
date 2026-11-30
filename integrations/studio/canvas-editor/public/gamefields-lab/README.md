# Gamefields Lab (prototyp koncepcyjny)

Źródło pobrane 29.11.2026 z opublikowanego Studia (`gamefields-studio.ryhfs90.chatgpt.site/gamefields-lab/`),
gdzie wdrożył je ChatGPT bez zapisu w repozytorium. Trzymane tutaj, żeby kolejne publikacje Studia z `main`
go nie usunęły. Osadzone na stronie https://www.gamefields.eu/gamefields-lab/ (strona 5310) i zapowiedziane
blokiem `gf-blok: gamefields-lab` na stronie głównej.

Pliki bez zmian względem wersji na żywo: `index.html`, `style.css`, `app.js`, `vendor/three.module.js`,
`vendor/OrbitControls.js` (three.js, licencja MIT).

Decyzja właściciela 29.11: Lab zostaje; rozbudowa po zakończeniu wdrożenia przez ChatGPT, z wykorzystaniem
istniejących zasobów (biblioteka wzorów i palety Studia, Art Panels, zapytanie ofertowe).

## Rozbudowa 29.11.2026 (po zakończeniu wdrożenia przez ChatGPT)

- **Wzory Gamefields ze Studia**: Wycinanka, Flora, Pasiak, Mozaika, Szewrony, Witraż (Wygląd → „Wzory Gamefields”),
  rysowane silnikiem Studia (`vendor/gf-patterns.js` = `lib/court-art-pro.mjs`, test `pnpm test:lab`).
- **Jeden wzór na boisku i tablicy**: tablica „Art Board · wzór z boiska” ma ten sam wzór i paletę co boisko.
- **Palety Studia**: Simultané, Burle Marx, Albers obok Wild Bloom, Sunset, Forest.
- **Przenieś do Studia 3D**: /studio/?surface=basketball-3x3 z tym samym wzorem i paletą (Studio: cena, Art Panels).
- **Wyślij zapytanie z tym projektem**: /kontakt/?produkt= z opisem konfiguracji (wzór, paleta, tablica, siatka,
  bramka, ogrodzenie, siedziska), „do indywidualnej wyceny”.
- Dodany brakujący w repozytorium `vendor/three.core.js` (three.js r186, wymagany przez `three.module.js`).

## Lab dla każdego sportu (30.11.2026)

Właściciel: Studio Lab osobno dla każdej dyscypliny, z aranżacjami zmienianymi dla każdego sportu.

- Adres: `/gamefields-lab/?sport=<id>` — `basketball-3x3`, `basketball-full`, `tennis`, `padel`, `volleyball`,
  `pickleball`, `futsal`, `teqball`, `street-football-3x3`. Bez parametru: koszykówka 3×3 (jak dotąd).
- Boisko z danych Studia: wymiary i kolory `sports.json`, linie dyscypliny `vendor/sport-lines.js` (te same co Studio
  i zdjęcia stron sportów; generuje `scripts/build-lab-data.mjs`, kontrola `pnpm test:lab`). Wzór leży na polu gry,
  wybiegi w kolorze bazowym.
- Wyposażenie dyscypliny: kosz 3×3 (jeden), koszykówka (dwa kosze), siatka na środku (siatkówka 2,43 m, tenis, padel,
  pickleball), stół do teqballa (Art Table), bramki (futsal 3 × 2 m, piłka 3×3 2 × 1 m, Goal Skins).
- **Aranżacje: `aranzacje.json`** — edycja ręczna, lista dla każdego sportu. Pola: `name`, `familyId` + `variant`
  (wzór ze Studia), `palette` (id palety Studia albo `wild` / `sunset` / `forest`), opcjonalnie `base`, `board`,
  `net`, `goal`, `seatType`; padel: `base` + `turf: true`. Start: 3 wyglądy ze stron sportów. Na stronie sportu
  pierwsza aranżacja ładuje się od razu.
- Warianty zapisywane osobno dla każdego sportu (koszykówka 3×3 zachowuje klucze pierwszego Laba).
- „Przenieś do Studia 3D” otwiera Studio z tym sportem, wzorem i paletą; zapytanie zawiera sport i wymiary.
