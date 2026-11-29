# GAMEFIELDS — Website Development Masterplan 1.0 (właściciel, 29.11.2026)

Skrót planu przekazanego przez właściciela. Kierunek: Sport × Art × Design × Technology. **REIMAGINE THE GAME.**
Zasada nadrzędna: nie mnożymy aplikacji, mnożymy możliwości istniejącej. **ONE SYSTEM. ENDLESS DESIGN POSSIBILITIES.**

## Fundamenty
Jedna marka, jedna strona, jedno Studio 3D, jedna biblioteka wzorów, jeden system wycen, jeden katalog produktów,
jeden system zapytań. Ponowne użycie istniejących zasobów, wydajność, wdrażanie etapami.
„GAMEFIELDS LAB” to wewnętrzne określenie działalności kreatywnej, nie osobna platforma.

## Nowe kategorie produktowe (rozwijane etapami)
GF-AP Art Panels (bandy i panele aren) · GF-GS Goal Skins (bramki) · GF-CN Color Nets (siatki) · GF-AB Art Boards
(tablice koszykarskie) · GF-PN Pixel Nets · GF-FA Fence Art · GF-CA Court Art · GF-AE Artist Editions ·
GF-SO Sport Objects · GF-EX Experimental. Rozróżniać produkty funkcjonalne od instalacji artystycznych.

## Strona
- Strona główna: kompaktowa sekcja „Nie tylko nawierzchnia.” z 4 kartami (tablice, siatki, bramki, bandy i panele),
  CTA „Zobacz możliwości personalizacji”. Bez zmian w nawigacji, istniejące komponenty i typografia.
- Biblioteka wzorów: te same adresy; na kartach wzorów sekcja „Ten wzór również na wyposażeniu”. Najpierw: Flora,
  Wycinanka, Pasiak, Mozaika, Szewrony, Witraż. Nie każdy wzór na każdym wyposażeniu.
- Sklep: kategoria „Personalizacja” (Art Panels, Goal Skins, Color Nets, Art Boards). Statusy: Koncepcja,
  W prototypowaniu, Dostępny na zamówienie, Dostępny, Wycena indywidualna. Bez fikcyjnych cen, terminów i stanów.

## Studio 3D (bez piątego kroku)
- Konstrukcja: kompatybilne wyposażenie i opcje personalizacji, geometria bez zmian.
- Nawierzchnia: bez zmian.
- Grafika: wybór powierzchni docelowej (nawierzchnia, bandy i panele, rama, bramki, siatki, tablice) zależnie od
  modelu i dyscypliny; synchronizacja kolorystyki wyposażenia z nawierzchnią.
- Podsumowanie: elementy personalizacji; bez potwierdzonej ceny → „Do indywidualnej wyceny”; konfiguracja trafia do
  istniejącego formularza zapytań.
- Architektura: biblioteka wzorów → wspólny mechanizm adaptacji (maska, skala, obrót, kadr, UV, dziedziczenie palet)
  → istniejący renderer → zapis projektu → zapytanie. Nowe pola w JSON opcjonalne (zgodność starych projektów).

## Optymalizacja
Istniejąca geometria, tekstury na żądanie z cache, wspólne palety i materiały, ładowanie po wyborze, WebP/AVIF dla
miniatur, ograniczona rozdzielczość tekstur na telefonach, podgląd 2D gdzie wystarczy, bez nowych zależności.

## Kierunki artystyczne
- **Wild Bloom**: organiczne formy, monumentalne kwiaty, ornamenty; linie Super Bloom, Urban Lace, Overgrown;
  paleta robocza #203B94 #F45B91 #A7DDE9 #F96942 #F4F0E5.
- **Optical Motion**: ruch, iluzje, geometria, kontrast.
- **New Heritage**: współczesna interpretacja tradycyjnego wzornictwa.
Integrować z obecną biblioteką, bez osobnych systemów kolekcji.

## Pierwszy projekt: Panna Court — Art Panels
Wzory Gamefields na bandach Panna Court: model, powierzchnie band, UV, istniejący generator wzorów, 6 motywów,
podglądy, synchronizacja palety nawierzchni i band, zapis, zapytanie, fizyczna próbka, technologia produkcji.
Potem Panna Ring i kolejne modele.

## Harmonogram orientacyjny (6 tygodni)
1 audyt i wizualizacje, sekcja personalizacji · 2 karty wzorów, sklep, formularz, statusy · 3 mechanizm adaptacji,
bandy Panna Court · 4 Panna Ring, palety, JSON, podsumowanie · 5 próbki, dostawcy, trwałość, bezpieczeństwo ·
6 testy mobilne, regresji, wydajności, zakres publikacji, pierwsze zapytania.

## Kontrola jakości i czego nie budujemy
Przed publikacją: istniejące konfiguracje, JSON, udostępnianie, ceny, formularze, mobile, wydajność, URL-e.
Fizyczny produkt do gry dopiero po weryfikacji bezpieczeństwa, trwałości i norm.
Nie budujemy: osobnego Design Lab, drugiego konfiguratora, nowego sklepu, kont, drugiego generatora wzorów,
tysięcy modeli 3D, zbędnych podstron, automatycznych wycen bez danych produkcyjnych.
