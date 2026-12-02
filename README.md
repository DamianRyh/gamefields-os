## 2026-12-02 — Lab: udostępnianie jak w Studiu i film „Przegląd elementów” (motyw 1.0.43, do wgrania)

Okno „Udostępnij swoją przestrzeń” w Labie = okno Studia ze strony głównej (gfhs): Clean / Street, Stories / Post, tło, podpis, Udostępnij / Pobierz / Kopiuj link; szablony w `lab/lab-compose.js` (kopia `lib/share-media/compose.ts`, podpis „DESIGNED IN GAMEFIELDS LAB”, gamefields.eu/lab). Model wycięty z tła jak w Studiu (render na czarnym i białym tle, dokładna przezroczystość siatek). Film „Przegląd elementów”: szeroki kadr → zbliżenia do 5 kluczowych elementów (`GFLab.elements()` w `lab/app.js`: nawierzchnia, kosz / bramki / siatka / stół, konstrukcja Panna, mural, balustrada, zadaszenie, siedziska, ogrodzenie) z kartą w kolorach marki → powrót; albo „Obrót” jak w Studiu. Galeria Lab w tym samym oknie. Lab w czcionce i kolorach strony (GHInter, #47132D), osadzony bez własnego paska. Testy Chromium (programowy WebGL): grafiki Clean/Street, filmy tour Clean Stories (koszykówka, 16,5 s) i Street Post (Wild Bloom), publikacja dwóch grafik do Galerii (atrapa API), tryb osadzony. Wdrożenie: wp-admin → Motywy → Wyślij motyw.

## 2026-12-02 — Gamefields Lab: zdjęcia, film i Galeria Lab (motyw 1.0.42, do wgrania)

Motyw WordPress 1.0.42 (`integrations/wordpress/theme/gamefields`, paczka `gamefields.zip`). Lab przeniesiony z hosta Studia do motywu (`lab/`, kopia Laba ?v=2236, ta sama domena co strona), z przyciskiem „📸 Zdjęcia i film”: grafiki Stories/Post/Kwadrat/16:9 z pięciu ujęć i film 6/10 s (H.264 MP4 przez WebCodecs + `Mp4Writer` z gf-share-core.js; fallback MediaRecorder) z prawdziwej sceny 3D, Udostępnij/Pobierz. Galeria Lab (`inc/lab-gallery.php`, REST `gflab/v1`, typ `gf_lab_work`): publikacja od razu (do 4 zdjęć + 1 film, pseudonim, zgoda na social media), polubienia, remiks „Stwórz podobną w Lab” (#projekt=), zgłoszenia (3 = ukrycie + e-mail), wycofanie kluczem autora, moderacja w wp-admin → Galeria Lab; limity 3/10 min i 12/dzień na sieć. Filtr `the_content` przepisuje osadzenia Laba z hosta Studia (strony 5310, 5408, strona główna). Modele Panna (20+ MB) przez `gflab/v1/asset` (kopia w uploads/gf-lab-mirror). Testy: Chromium lokalnie — zdjęcie, film MP4 4,2 MB, publikacja→galeria→polubienie→link→zgłoszenie→remiks→wycofanie na atrapie API, telefon 390 px bez overflow; testy jednostkowe PHP. Nie testowano na prawdziwym WordPressie. Wdrożenie: wp-admin → Motywy → Wyślij motyw (DISALLOW_FILE_EDIT). Cofnięcie: paczka 1.0.41 z poprzedniego commitu.

## 2026-10-28 — Warsztat: rzeczywisty model 3D zapisanej konfiguracji, wdrożone

Studio 109 (source f578cce16d91d896233d7e4ecff381e81a52bba7, deployment appgdep_6ae1d0b0a99c819192cbf29cfc16e64b succeeded), WP rewizja 4175. Karty renderują zapisane konstrukcje, materiały, kolory i układ modułowy tym samym silnikiem co Studio. „Obróć 3D” uruchamia interaktywny podgląd; maksymalnie jedna ramka naraz. Widoczne karty generują miniatury z ukończonego renderu, po czym zwalniają WebGL; białe tło, bez paneli edycji i bez zapisu lokalnego szkicu. Wiadomości miniatur sprawdzają origin/source/ID/PNG/limit. Test lokalny 390/1440 P1/O1/modułowy Grid i publiczny zapis→karta3D→obrót PASS; własny próbny rekord wycofany (200). TSC/build/scope/mobile PASS. Źródło: `integrations/studio/canvas-editor/app/workshop-preview`; frontend: `integrations/wordpress/homepage/premium-2026-10-26/workshop.js`.

## 2026-10-28 — Warsztat jednym kliknięciem, wdrożone

Studio 108 (source c47985ec0a1d29a4bef7c8fe8ba91f4b948af1e0; deployment appgdep_6ae1c87698d48191a4d82eb8dcd640b9 succeeded) i homepage WP rewizja 4173. „Zapisz dla innych” od razu publikuje zweryfikowany układ/wzór/kolory w D1, bez konta, formularza, plików, e-maila i moderacji. Serwer usuwa prywatne nazwy, napisy, logo, obiekty i wyceny; nadaje katalogowy tytuł. Publiczny odczyt ostatnich 10 prac z datą; dokładna kopia w Studio i wycofanie przez losowy klucz autora. Addytywna migracja 0011; deduplikacja, ograniczony odczyt body, limit 3 nowych zapisów/10 min, kontrola źródła i parametryzowany SQL. Równoległy Panna Court v6 zachowany w scalonym źródle Sites, jego istniejąca podmiana mediów WP zachowana w odtwarzalnym runtime. TSC/build/scope/mobile/v6 oraz D1/API/UI i publiczny publish→copy→withdraw PASS. Próbny publiczny rekord wycofano (200). Rzeczywisty CORS feed z WP PASS; brak fikcyjnych prac. Kategoria 643/CF7 4159 nie są już używane. Dokumentacja: `integrations/wordpress/homepage/premium-2026-10-26/MODERACJA_WARSZTATU.md`.

## 2026-10-26 — Warsztat Gamefields, struktura i homepage wdrożone

Rewizja WordPress 4163: #warsztat przed współpracą Warsaw FC; kategoria 643 na zaakceptowane prace, CF7 4159 na zgłoszenie projektu JSON/TXT + podgląd, pseudonim, prywatny e-mail i osobna zgoda na publikację. Odczyt 10 najnowszych publikacji z datą i plikiem; starsze wpisy pozostają. Galeria rzeczywiście pusta, bez fikcyjnych klientów. Workflow: zgłoszenie e-mailem → ręczna weryfikacja → publikacja wpisu przez właściciela. To nie automatyczny zapis w chmurze ani bazodanowe przechowywanie zgłoszeń. Dokładne kolory przez pobranie/import pliku; link „Stwórz podobny” przenosi obsługiwane parametry modelu/wzoru/palety. Instrukcja: `integrations/wordpress/homepage/premium-2026-10-26/MODERACJA_WARSZTATU.md`. Testy draft/live 390/1440 (empty/10 fixtures/date/error/retry/form) PASS; żadnego zgłoszenia nie wysłano, doręczenia poczty nie potwierdzano. Cofnięcie sekcji: rewizja 4158; opublikowane prace moderowane osobno.

## 2026-10-26 — współpraca Warsaw FC × RTOA SYSTEMS na homepage, wdrożone

WordPress 3462, rewizja 4158. Sekcja #projekty zastępuje ogólną ilustrację prezentacją pierwszej współpracy Gamefields z klubem Warsaw FC i designerem RTOA SYSTEMS (Maciej Szewczyk). Cztery plansze właściciela: WP 4151–4154. Czytelne autorstwo i opis koncepcji pod mostem Łazienkowskim; bez twierdzenia o zrealizowanym obiekcie. Galeria w tej samej sekcji, powiększanie oryginałów i kontakt dla instytucji/artystów. Źródło `integrations/wordpress/homepage/premium-2026-10-26/collaboration.html`; test draft/live 390/768/1440 PASS, bez błędów JS i overflow. Zachowano modele i 12 ofert nawierzchni. Poprzednia stabilna rewizja: 4147.

## 2026-10-26 — zdjęcia i filmy modeli na stronie głównej, wdrożone

WordPress 3462 rewizja 4147: nowe materiały właściciela przypisano wizualnie do Panna Play i Panna Court, bez przypisywania zdjęć do innych konstrukcji. Monochromatyczny render przechodzi w kolor po hover/fokusie/dotyku, film H.264 MOV ładuje się dopiero przy interakcji i pauzuje po opuszczeniu. Zdjęcia oraz filmy w istniejących szczegółach modelu; 8 modeli i kolejność Panna/Street Arena 15 na końcu zachowane. Uwzględniono reduced motion, natywne sterowanie filmem i fallback oryginalnego pliku. Testy draft oraz live 390/1440: PASS, bez błędów JS. Źródło i mapping ID: `integrations/wordpress/homepage/premium-2026-10-26/model-media.json`; `verify-model-media.mjs`. Pozostałe nagrania galerii wymagają szerszej kontroli urządzeń; domyślne filmy hover zostały sprawdzone. Przywracanie: rewizja 4111.

## 2026-10-26 — oferta projektów nawierzchni, wdrożone

Studio v105: 12 projektów Signature jako pierwsza karuzela Nawierzchnia → Wzór; następnie 25 kierunków i 12 wariantów w tym samym panelu, bez nowego okna. Wybór zachowuje konstrukcję, sport i obiekty; obsługuje cofanie. Oferta główna: 12 samodzielnych nawierzchni, odpowiadające im wizualizacje w parku na hover/fokus/przycisk dotykowy i dokładne linki do projektu. Źródła witryny: `integrations/wordpress/homepage/premium-2026-10-26`; mirror Studia: `integrations/studio/canvas-editor`. Wersja 105, źródło Sites `1fb829c56aaea1cd3eb15618f5543e5012549e65`, wdrożenie `appgdep_6adf92fb2f9881919793560dfd9c619a` succeeded. WordPress rewizja 4111. TSC, test:studio, build, test:mobile, preset/undo/link 390/1440 oraz publiczne Studio i homepage: PASS. Nie wysłano formularza. Wizualizacje są koncepcyjne. Priorytet modeli Panna i Street Arena 15 na końcu zachowany.

## 2026-10-26 — nowa strona główna z Figmy

Wdrożono nową homepage na https://www.gamefields.eu/ (WordPress 3462): wybór konstrukcji, katalog 8 modeli, osobne nawierzchnie, kolekcje, powiększenie materiałów i 3D ładowane po kliknięciu. Formularz CF7 i przekazywanie projektu ze Studio zachowane. Testy 375/390/430/768/1440 px oraz publicznej strony 390/1440 px przeszły. Źródła i rollback: `integrations/wordpress/homepage/premium-2026-10-26/README.md`; poprzednia rewizja WP 4098, nowa 4104. GitHub nie publikuje automatycznie WordPressa.

# Gamefields OS

Street Football 15 × 10: `/products/street-football-15x10` or `?view=street-football-15x10` in the public static catalogue. Two-object GLB and Blender source: `public/products/street-football-15x10/`. Blank, independently recolorable panels and a separate 20 cm surface without markings. Test: `node tests/street-football-15x10.mjs` after `pnpm build:modular:review`.

Gamefields OS is the operating system and design environment behind Gamefields Studio.

## Gamefields Engineering v0.2

The repository contains an experimental **Gamefields Engineering** module at `/engineering`.

Current capabilities include parametric steel-court geometry, generated structural nodes and members, preliminary BOM, configurable pre-design wind/impact screening, serviceability screening, automatic SHS post-section optimization, and an analysis API at `POST /api/engineering/analyze`.

The calculation layer is intentionally marked **PRE-DESIGN**. It is not a certified Eurocode implementation and does not replace final structural calculations, connection/foundation design, or approval by an appropriately qualified structural engineer.

Technical scope and roadmap: [`docs/gamefields-engineering.md`](docs/gamefields-engineering.md).
