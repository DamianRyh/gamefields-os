# 10 · Kontrola jakości przed publikacją

## Każda zmiana
- [ ] Istniejące konfiguracje Studia otwierają się bez zmian; import i eksport JSON; udostępnianie przez link.
- [ ] Kalkulacja cen: te same kwoty na stronach i w Studiu (przykład kontrolny: kosz 3×3 ze wzorem 147 900 zł, jeden kolor 134 000 zł netto).
- [ ] Wzór nigdy tańszy niż jeden kolor; brak cen bez danych właściciela („Do indywidualnej wyceny”).
- [ ] Formularz zapytań: `?produkt=` wypełnia wiadomość (CF7 reset).
- [ ] Widok mobilny 390 px: bez poziomego przewijania; czas ładowania i wydajność renderu bez pogorszenia.
- [ ] Poprawność wzornictwa i geometrii modeli; statusy produktów zgodne z `04_PRODUCT_DATABASE.json`.
- [ ] Adresy URL bez zmian; linki wewnętrzne bez 404 (curl).
- [ ] Treść strony na żywo = repozytorium przed podmianą (diff), kopia zapasowa przed publikacją.
- [ ] Bez `&&` w treściach WordPress; bez kosztów i marż w repozytorium.
- [ ] Dostępność: kontrast, etykiety, obsługa klawiaturą.

## Produkt fizyczny
- [ ] Osobna weryfikacja bezpieczeństwa, trwałości i norm przed dopuszczeniem do gry.
