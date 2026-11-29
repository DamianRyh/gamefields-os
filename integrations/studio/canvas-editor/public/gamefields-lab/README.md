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
