# 02 · Implementacja (dla programisty i Codex)

Zasady: rozszerzamy istniejące moduły, nie tworzymy nowych aplikacji ani generatorów. Nowe pola w projekcie JSON są
opcjonalne. Ceny tylko z danych właściciela (`integrations/wordpress/offer/*.json`, `lib/surface-finish.ts`);
personalizacja bez danych produkcyjnych = „Do indywidualnej wyceny”. Bez `&&` w treściach WordPress
(token `__GFAND__`). Kosztów i marż nie zapisujemy w repozytorium.

## Mapa kodu
- Studio: `integrations/studio/canvas-editor` (wycena `lib/quote-engine.ts`, nawierzchnie `lib/surface-finish.ts`,
  sporty `lib/sport-surfaces.ts`, wzory `lib/pattern-library*.ts`, silnik wzorów `integrations/studio/surface-pro-2026-11/court-art-pro.mjs`,
  bandy `lib/panel-artwork.ts`, podgląd 3D `components/blender-arena-preview.tsx`). Publikacja: ChatGPT (Sites).
- Strony WordPress: `integrations/wordpress/pages/*/build.py` (wspólne `gfb_common.py`, łatki z żywej strony
  `*.live-patch.json`), strona główna `integrations/wordpress/homepage/*`, motyw `integrations/wordpress/theme/gamefields`.

# Audyt: Art Panels w Studio 3D (tydzień 1, 29.11.2026)

## Modele aren: powierzchnie band
Pliki `integrations/studio/canvas-editor/public/arenas/*.json` (siatki z modeli Blendera, z UV i normalnymi):

| Model | Bandy (meshe) | Oznaczone na grafikę (`artwork`) | UV |
|---|---|---|---|
| Panna Court (p1) | 32 (wewn./zewn. strony) | 32 | tak |
| Street Arena 15 (r2/r3) | 24 | 24 | tak |
| Cage 90 (circle-cage-1) | 8 | 8 | tak |
| Cage 180 (circle-cage-2) | 16 | 16 | tak |
| Panna Octa (octagon) | 8 | 0 | tak |
| Panna Grid (street-field) | 14 | 0 | tak |
| Panna Play (o1) | z GLB, strony inner/outer | tak (o1-arena-glb.ts) | tak |

Panna Ring (w1) ładowany z `boisko-w1.glb` — do sprawdzenia w tygodniu 4.

## Co już jest
- `lib/panel-artwork.ts` (`createPanelArtwork`): dla każdej bandy rysuje obraz (canvas 768 px wysokości, szerokość
  z rozwinięcia bandy) z kolorem paneli, logo (`src`) i napisem (`text`); cache po kluczu; tekstura na modelu w
  `components/blender-arena-preview.tsx`.
- `ArenaDesign` (`lib/project.ts`): panelColor, frameColor, goalColor, goalPanelColor, finish (matte/gloss/metal
  z dopłatą w wycenie), text, src, side (both/inner/outer).
- Silnik wzorów `surface-pro-2026-11/court-art-pro.mjs` (`renderPro`) — ten sam co na nawierzchni.

## Plan wdrożenia Art Panels (najmniejsza zmiana)
1. `ArenaDesign.panelPattern?` (opcjonalne): `{familyId, variant, palette|colors, scale, rotation, sync}`;
   `sync: true` = wzór i paleta z nawierzchni projektu. Stare projekty bez zmian.
2. `createPanelArtwork`: gdy jest `panelPattern`, tło bandy to wzór z `renderPro` (SVG → obraz w canvas) zamiast
   jednolitego koloru; logo i napis jak dotąd na wierzchu; klucz cache rozszerzony o wzór. Ciągłość wzoru między
   bandami: przesunięcie po kącie bandy wokół środka areny (to samo rozwinięcie, które liczy szerokość).
3. Zakładka Grafika: „Zastosowanie wzoru” → pole „Bandy i panele” (tylko modele z `artwork`), „Dopasuj do
   nawierzchni”.
4. Wycena: pozycja „Art Panels · grafika na bandach — do indywidualnej wyceny” (bez ceny, brak danych produkcyjnych).
5. Zapytanie i karta PDF: pozycja personalizacji w treści.
6. Podglądy 6 motywów (Flora, Wycinanka, Pasiak, Mozaika, Szewrony, Witraż) na Panna Court do strony głównej.

## Prototyp
Tablice koszykarskie z 6 wzorami (ten sam silnik) — wysłane właścicielowi 29.11. Wnioski: wzory z centrum albo
rytmem (Wycinanka, Rozeta, Mozaika, Pasiak) działają od razu; Flora potrzebuje osobnej kompozycji pod tablicę.
