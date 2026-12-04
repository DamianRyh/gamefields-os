"""Karty sportów 13-16 (4.12.2026): siłownie plenerowe, tory OCR, ścianki tenisowe, pumptracki.

Treść kart napisana od nowa w układzie kart 01-12 (szkice 5991-5994 miały tylko ogólne bloki marketingowe).
Normy: PN-EN 16630 (stacjonarne urządzenia do ćwiczeń na zewnątrz), PN-EN 1177 (nawierzchnie amortyzujące),
PN-EN 1176-7 (przeglądy, przez analogię), PN-EN 16899 (sprzęt do parkouru), PN-EN 14974 (urządzenia dla
użytkowników sprzętu rolkowego), PN-EN 14877 (nawierzchnie syntetyczne), PN-EN 12193 (oświetlenie sportu).
Wymiary oznaczone jako typowe / zalecenie Gamefields nie pochodzą z norm.
"""
import math

from cards_engine import (INK, MUTED, ORANGE, PINK, LIME, GRASS, VIOLET, CONCRETE, PAVE, ASPHALT, RUBBER, WOOD, SAND, GRAVEL, STEEL)

DATE, DATE_ISO = "4.12.2026", "2026-12-04"
COURT, ACRYL, ACRYL2 = "#2F6FB0", "#3F7F6A", "#2E6655"
YEL = "#F3D49A"


def common(c):
    c.setdefault("date", DATE)
    c.setdefault("date_iso", DATE_ISO)
    return c


# ============================================================ 13. Siłownie plenerowe
def dev_front(kind, x):
    """Outdoor fitness device seen from the front; x = left edge (m)."""
    if kind == "orbitrek":
        return [("post", x + .5, 1.6), ("line", x + .5, 1.6, x + .15, 1.1, ORANGE, 5), ("line", x + .5, 1.6, x + .85, 1.1, ORANGE, 5),
                ("rect", x + .1, .8, .12, ORANGE, .35), ("rect", x, 1.0, .08, STEEL)]
    if kind == "wioslarz":
        return [("rect", x, 1.6, .12, STEEL, .3), ("rect", x + .9, .35, .1, ORANGE, .45), ("post", x + .1, 1.0), ("line", x + .1, 1.0, x + .6, .75, ORANGE, 5)]
    if kind == "biegacz":
        return [("post", x + .5, 1.5), ("line", x + .2, 1.5, x + .8, 1.5, ORANGE, 6), ("line", x + .5, 1.2, x + .3, .3, ORANGE, 5), ("line", x + .5, 1.2, x + .7, .35, ORANGE, 5)]
    if kind == "wyciag":
        return [("post", x + .05, 2.2), ("post", x + .95, 2.2), ("line", x + .05, 2.2, x + .95, 2.2, STEEL, 6), ("line", x + .2, 1.55, x + .8, 1.55, ORANGE, 6), ("rect", x + .3, .4, .1, ORANGE, .45)]
    if kind == "prasa":
        return [("rect", x, .5, .1, ORANGE, .45), ("line", x + .45, .5, x + .45, 1.05, ORANGE, 6), ("rect", x + .7, .5, .45, STEEL, 0), ("line", x + .95, .45, x + 1.1, .9, ORANGE, 5)]
    if kind == "rowerek":
        return [("post", x + .3, 1.1), ("line", x + .1, 1.1, x + .5, 1.1, ORANGE, 6), ("rect", x + .5, .45, .1, ORANGE, .65), ("post", x + .75, .65), ("circ", x + .3, .35, .18, ORANGE)]
    if kind == "twister":
        return [("post", x + .5, 1.3), ("line", x + .2, 1.3, x + .8, 1.3, ORANGE, 6), ("rect", x + .2, .6, .1, ORANGE, .2)]
    if kind == "bench":
        return [("rect", x, 1.6, .08, "#A87A4E", .45), ("rect", x + .1, .08, .45, "#7E5A3A"), ("rect", x + 1.42, .08, .45, "#7E5A3A")]
    return []


GYM_SET = [("orbitrek", 0.0), ("wioslarz", 1.4), ("biegacz", 3.6), ("wyciag", 5.0), ("prasa", 6.5), ("rowerek", 8.2), ("twister", 9.6)]
GYM_FRONT = sum((dev_front(k, x) for k, x in GYM_SET), [])


def gym_top(ox=0, oy=0, n=7, cols=4, step=(2.8, 3.2)):
    o = []
    for i in range(n):
        cx, cy = ox + 1.4 + (i % cols) * step[0], oy + 1.6 + (i // cols) * step[1]
        o += [("rect", cx - 1.1, cy - 1.1, 2.2, 2.2, "#D4604A"), ("rect", cx - .3, cy - .55, .6, 1.1, STEEL), ("circ", cx, cy, .22, ORANGE)]
    return o


def gym_iso():
    o = [("ground", [(0, 0), (12, 0), (12, 8), (0, 8)], RUBBER, "#fff", 2)]
    for i in range(4):
        o.append(("ground", [(.4 + i * 2.9, .6), (2.6 + i * 2.9, .6), (2.6 + i * 2.9, 2.8), (.4 + i * 2.9, 2.8)], "#D4604A"))
    for i in range(3):
        o.append(("ground", [(1.8 + i * 3.2, 4.4), (4.0 + i * 3.2, 4.4), (4.0 + i * 3.2, 6.6), (1.8 + i * 3.2, 6.6)], "#D4604A"))
    for i in range(4):
        x, y = 1.5 + i * 2.9, 1.7
        o += [("box", x - .35, y - .2, .7, .4, .12, STEEL), ("post", x, y, 1.6 if i % 2 == 0 else 2.1), ("bar", (x - .45, y, 1.4), (x + .45, y, 1.4), ORANGE, 3.5),
              ("box", x - .2, y + .25, .4, .5, .45, ORANGE)]
    for i in range(3):
        x, y = 2.9 + i * 3.2, 5.5
        o += [("box", x - .35, y - .2, .7, .4, .12, STEEL), ("post", x, y, 1.3), ("bar", (x - .4, y, 1.3), (x + .4, y, 1.3), ORANGE, 3.5), ("box", x - .25, y + .2, .5, .5, .5, ORANGE)]
    o += [("box", .6, 7.0, 2.0, .5, .45, WOOD), ("box", 9.0, 7.0, 2.0, .5, .45, WOOD), ("person", 4.4, 2.2), ("person", 6.0, 5.9, "#6336F5")]
    return o


SILOWNIA = common({
    "n": 13, "slug": "silownie-plenerowe", "id": 5991, "name": "Siłownie plenerowe i strefy ruchu", "h1": "Siłownie plenerowe i strefy ruchu.",
    "about": "Siłownia plenerowa", "tile_desc": "Urządzenia do ćwiczeń z ruchomymi elementami, strefa seniora i strefa dostępna. Wolna przestrzeń, nawierzchnia, PN-EN 16630.",
    "ld_topics": "urządzenia, strefy, dostępność, nawierzchnia, lokalizacja",
    "ld_desc": "Karta sportu: siłownia plenerowa i strefa ruchu. Urządzenia z ruchomymi elementami, wolna przestrzeń według PN-EN 16630, strefa seniora i strefa dostępna, nawierzchnia, odległości od okien, oświetlenie i utrzymanie.",
    "lead": "Urządzenia do ćwiczeń pod gołym niebem: orbitrek, wioślarz, biegacz, wyciąg, prasa nożna, rowerek. W odróżnieniu od parku street workoutu mają ruchome elementy i prowadzą ruch, więc są łatwe także dla początkujących i seniorów. Dobrze zaprojektowana strefa ruchu łączy ćwiczenia, odpoczynek i dostęp dla osób z ograniczoną mobilnością.",
    "nums": [("Ćwiczy", "1–15 osób<small>każdy we własnym tempie</small>".split("<small>")[0], "każdy we własnym tempie"),
             ("Urządzenie", "ok. 2 × 2 m", "z wolną przestrzenią wokół"),
             ("Bezpieczeństwo", "PN-EN 16630", "wolna przestrzeń i strefa upadku"),
             ("Teren", "od 100 m²", "6–8 urządzeń z otoczeniem")],
    "iso": gym_iso(), "iso_area": (12, 8),
    "iso_label": "Ilustracja: siłownia plenerowa z siedmioma urządzeniami na nawierzchni amortyzującej, z polami wolnej przestrzeni wokół urządzeń, ławkami i oświetleniem",
    "opis_h": "Na czym polegają ćwiczenia.",
    "opis": "Każde urządzenie prowadzi jeden ruch: krok na orbitreku, wiosłowanie, wymach nóg na biegaczu, przyciąganie drążka na wyciągu, wypychanie nóg na prasie. Opór daje ciężar własnego ciała, więc nie trzeba nic ustawiać. Na tablicy przy wejściu jest opis ćwiczeń, a urządzenia ustawia się tak, żeby można było przejść od rozgrzewki przez ćwiczenia siłowe do rozciągania.",
    "game": {"view": "front", "W": 11, "H": 2.4, "prims": GYM_FRONT + [("person", .5), ("person", 5.5)],
             "badges": [(.5, 1), (2.2, 2), (4.1, 3), (5.5, 4), (7.0, 5), (8.6, 6), (10.1, 7)],
             "label": "Jak wygląda trening: orbitrek, wioślarz, biegacz, wyciąg górny, prasa nożna, rowerek i twister ustawione w jednym rzędzie", "ground": RUBBER},
    "game_cap": "<b>Typowy zestaw urządzeń.</b> Orbitrek (1), wioślarz (2), biegacz (3), wyciąg górny (4), prasa nożna (5), rowerek (6) i twister (7). Każde ma tabliczkę z opisem ćwiczenia i zakresem wieku lub wzrostu użytkownika.",
    "tip": "Spotyka się trzy formaty. <b>Siłownia osiedlowa</b> to 6–8 urządzeń ogólnorozwojowych. <b>Strefa seniora</b> ma urządzenia o łagodnym ruchu, ławki co kilka metrów i cień. <b>Strefa dostępna</b> ma urządzenia, z których można korzystać z wózka, i przestrzeń manewrową przy każdym z nich. Strefę leczniczą (rehabilitacyjną) projektuje się tylko razem z fizjoterapeutą: sama norma PN-EN 16630 nie potwierdza funkcji leczniczej.",
    "prof_intro": "Dla kogo jest strefa, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.",
    "prof": [("Kto trenuje", None, "Dorośli, seniorzy, młodzież", "Ruch prowadzony przez urządzenie jest prosty, więc ćwiczą też osoby, które nie chodzą na siłownię."),
             ("Próg wejścia", 1, "Bardzo niski", "Nie trzeba sprzętu, karnetu ani instruktora. Opis ćwiczenia jest na urządzeniu."),
             ("Infrastruktura", 2, "Urządzenia, nawierzchnia", "Urządzenia na fundamentach i nawierzchnia dobrana do wysokości upadku."),
             ("Sezon", None, "Cały rok", "Ćwiczy się przy suchej pogodzie, także zimą. Oblodzone stopnie i uchwyty są śliskie."),
             ("Hałas", 1, "Niski", "Słychać rozmowy. Skrzypienie łożysk oznacza, że urządzenie potrzebuje serwisu."),
             ("Utrzymanie", 3, "Średnie", "Ruchome elementy wymagają przeglądów, smarowania i wymiany łożysk oraz osłon."),
             ("Krajobraz", 2, "Obiekty niskie", "Urządzenia mają zwykle 1,1–2,2 m wysokości i łatwo wpisują się w park."),
             ("Przyroda", None, "Mało nawierzchni", "Między urządzeniami może zostać trawnik. Nawierzchnię kładzie się tylko tam, gdzie wymaga tego upadek lub dostępność."),
             ("Wartość społeczna", 5, "Wysoka", "Ruch dla seniorów, spotkania sąsiedzkie, zajęcia klubów seniora i szkół, aktywność całych rodzin.")],
    "gdzie_h": "Gdzie ją zbudować.",
    "gdzie": "Siłownia jest cicha i mała, ale musi być blisko domów i łatwo dostępna, także dla osób starszych i na wózkach.",
    "site_zone": (12, 8), "rec_dist": 15, "site_top": [("rect", 0, 0, 12, 8, RUBBER)] + gym_top(0, 0, 7, 4, (2.9, 3.6)),
    "site_label": "Plan sytuacyjny siłowni plenerowej: min. 10 m od okien i ulicy, zalecane 15 m od okien, ławki, dostępne dojście i dojazd służb",
    "site_cap": "<b>Plan sytuacyjny, przykład.</b> Strefa stoi poza pasami 10 m od okien i ulicy, a najlepiej 15 m od okien mieszkań. Prowadzi do niej równe, utwardzone dojście bez krawężników, z ławkami po drodze.",
    "site_leg": ["Siłownia ok. 12 × 8 m: 7 urządzeń z wolną przestrzenią", "Strefa bez obiektu: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 15 m od okien mieszkań", "Ławki z oparciem i podłokietnikami", "Dojście min. 1,5 m szerokości, bez krawężników", "Dojazd pogotowia i służb"],
    "dobre": ["osiedla, blisko domów: do strefy łatwo dojść kilka razy w tygodniu", "parki przy głównych alejkach i trasach spacerowych", "okolice domów seniora, przychodni i klubów seniora", "tereny przy szkołach, otwarte po lekcjach", "bulwary i trasy biegowe: rozgrzewka i ćwiczenia po biegu", "strefy sportu obok boiska albo placu zabaw, dla rodziców i dziadków"],
    "unikac": ["miejsca z dala od alejek, ukryte i nieoświetlone", "teren ze spadkiem i nierównym dojściem: utrudnia korzystanie seniorom i osobom na wózkach", "miejsca bez cienia w pełnym słońcu, szczególnie przy strefie seniora", "pas tuż przy ruchliwej ulicy: spaliny i hałas"],
    "teren": "Powierzchnie obejmują urządzenia, ich wolną przestrzeń i najbliższe otoczenie.",
    "area": [("Mała siłownia, 4 urządzenia", 60, "ok. 8 × 7 m z otoczeniem"), ("Siłownia osiedlowa, 6–8 urządzeń", 120, "ok. 12 × 10 m z otoczeniem"), ("Strefa ruchu z częścią seniora i dostępną", 300, "ok. 20 × 15 m z ławkami i zielenią")],
    "zone": {"W": 20, "H": 12, "dims": ("ok. 20 m", "ok. 12 m"),
             "prims": [("rect", .5, .5, 11, 7, RUBBER)] + gym_top(.6, .4, 6, 4, (2.7, 3.4)) + [("rect", 12.5, .5, 7, 7, "#D9D1CB"), ("txt", 16, 3.6, "strefa seniora", 12), ("txt", 16, 4.8, "ławki, cień", 12)]
             + [("rect", 13.2 + k * 2.1, 1.0, 1.4, 1.4, "#E4875E") for k in range(3)] + [("rect", 13.5 + k * 2.6, 5.8, 1.6, .45, WOOD) for k in range(2)] + [("rect", .5, 8.3, 19, 1.5, PAVE), ("txt", 10, 9.4, "dostępne dojście i pętla spacerowa", 12)]
             + [("rect", 1.5 + k * 4.5, 10.4, 1.8, .5, WOOD) for k in range(4)] + [("tree", 18.5, 10.8, 1.2)],
             "label": "Strefa ruchu ok. 20 × 12 m: siłownia z sześcioma urządzeniami, strefa seniora z ławkami i cieniem, dostępne dojście"},
    "zone_cap": "<b>Przykładowa strefa ruchu, ok. 20 × 12 m.</b> Siłownia ogólnodostępna, obok strefa seniora z urządzeniami o łagodnym ruchu, ławkami i cieniem, a wzdłuż równe dojście, które działa też jako krótka pętla spacerowa.",
    "cechy": ["teren płaski: spadek tylko do odwodnienia, ok. 1–2%", "wolna przestrzeń wokół każdego urządzenia według instrukcji producenta, bez drzew, ławek i krawężników", "drzewa na tyle daleko, żeby korzenie nie niszczyły fundamentów", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"],
    "zalecamy": ["min. 15 m od okien mieszkań", "przy każdym urządzeniu dostępnym miejsce manewrowe ok. 1,5 × 1,5 m", "ławki co kilkanaście metrów na dojściu", "tablica z opisem ćwiczeń, zasadami i numerem alarmowym"],
    "powiazanie": ["Siłownia blisko placu zabaw pozwala ćwiczyć rodzicom i dziadkom, gdy dzieci się bawią.", "Dojście min. 1,5 m szerokości, równe, bez krawężników i z kontrastową krawędzią dla osób słabowidzących.", "Do strefy musi dojechać pogotowie i inne służby.", "Strefa przy trasie spacerowej jest widoczna, więc bezpieczniejsza i częściej używana."],
    "grunt": "Urządzenia stoją na fundamentach betonowych, więc grunt musi być nośny. Tam, gdzie wysokość upadku na to pozwala, między urządzeniami może zostać trawnik, który przyjmuje wodę. Nawierzchnia amortyzująca z granulatu gumowego może przepuszczać wodę, jeśli leży na przepuszczalnej podbudowie. Przy urządzeniach nie może stać woda ani lód.",
    "param_h": "Parametry urządzeń.", "param": "Wymiary poniżej są typowe. Wolną przestrzeń, strefę upadku i wysokość swobodnego upadku podaje producent każdego urządzenia zgodnie z PN-EN 16630.",
    "types": [{"k": "Typ I", "h3": "Siłownia osiedlowa", "sub": "osiedle, park, skwer", "W": 12, "H": 8, "dims": ("12 m", "8 m"),
               "prims": [("rect", 0, 0, 12, 8, RUBBER)] + gym_top(0, 0, 7, 4, (2.9, 3.6)), "label": "Schemat siłowni osiedlowej 12 × 8 m: siedem urządzeń z polami wolnej przestrzeni",
               "rows": [("Urządzenia", "6–8, ogólnorozwojowe"), ("Strefa", "ok. 12 × 8 m"), ("Teren z otoczeniem", "ok. 120 m²"), ("Wysokość urządzeń", "ok. 1,1–2,2 m"), ("Źródło", "typowe zestawy, zalecenie Gamefields")]},
              {"k": "Typ II", "h3": "Strefa seniora i strefa dostępna", "sub": "park, dom seniora, przychodnia", "W": 14, "H": 9, "dims": ("14 m", "9 m"),
               "prims": [("rect", 0, 0, 14, 9, "#D9D1CB")] + [("rect", .6 + k * 3.4, .6, 2.4, 2.4, "#E4875E") for k in range(4)] + [("rect", .9 + k * 3.4, 1.2, .6, 1.2, STEEL) for k in range(4)]
               + [("rect", .6 + k * 3.4, 3.2, 1.5, 1.5, "#B9AEE6") for k in range(4)] + [("rect", .5, 6.0, 13, 1.6, PAVE)] + [("rect", 1 + k * 4.2, 7.9, 1.8, .5, WOOD) for k in range(3)],
               "label": "Schemat strefy seniora i strefy dostępnej 14 × 9 m: urządzenia, miejsca manewrowe dla wózka, dojście i ławki",
               "rows": [("Urządzenia", "łagodny ruch, część dostępna z wózka"), ("Strefa", "ok. 14 × 9 m"), ("Miejsce manewrowe", "ok. 1,5 × 1,5 m przy urządzeniu"), ("Dojście", "min. 1,5 m, bez krawężników"), ("Źródło", "zalecenie Gamefields, standardy dostępności")]}],
    "heights": {"W": 11, "H": 2.4, "prims": GYM_FRONT + [("dim", .5, 1.6, "1,6 m"), ("dim", 2.2, 1.0, "1,0 m"), ("dim", 4.1, 1.5, "1,5 m"), ("dim", 5.5, 2.2, "2,2 m"), ("dim", 7.0, 1.05, "1,0 m"), ("dim", 8.6, 1.1, "1,1 m"), ("dim", 10.1, 1.3, "1,3 m")],
                "names": [(.5, "orbitrek"), (2.2, "wioślarz"), (4.1, "biegacz"), (5.5, "wyciąg"), (7.0, "prasa"), (8.6, "rowerek"), (10.1, "twister")], "ground": RUBBER,
                "label": "Typowe wysokości urządzeń siłowni plenerowej: orbitrek ok. 1,6 m, wioślarz ok. 1 m, biegacz ok. 1,5 m, wyciąg górny ok. 2,2 m, prasa nożna ok. 1 m, rowerek ok. 1,1 m, twister ok. 1,3 m"},
    "heights_cap": "<b>Typowe wysokości.</b> Większość urządzeń ma 1–1,6 m, najwyższy jest wyciąg górny, ok. 2,2 m. Siedziska są zwykle na wysokości ok. 0,45 m, tak jak ławka. Urządzenia dostępne mają uchwyty na wysokości ok. 0,8–1,2 m i miejsce na podjechanie wózkiem.",
    "normy": "Stacjonarne urządzenia do ćwiczeń na zewnątrz opisuje PN-EN 16630: wymagania bezpieczeństwa, metody badań, wolną przestrzeń, strefę upadku i oznakowanie. Nawierzchnię w strefie upadku dobiera się według PN-EN 1177 do wysokości swobodnego upadku podanej przez producenta. Przeglądy prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7. Norma dotyczy bezpieczeństwa: nie potwierdza dostępności dla osób z niepełnosprawnościami ani funkcji leczniczej.",
    "wyk_h": "Jak ją wykonać.", "wyk": "Urządzenia w fundamentach, nawierzchnia dobrana do upadku i równe dojście.",
    "section": {"layers": [("Nawierzchnia", 8, RUBBER), ("Warstwa SBR", 14, "#3A3A3A"), ("Podbudowa", 28, "url(#agwN)")],
                "obj": f'<rect x="420" y="258" width="90" height="100" fill="#B8B0AA" stroke="{INK}" stroke-width="1.5"/><rect x="459" y="110" width="12" height="200" fill="{STEEL}"/>'
                       f'<line x1="465" y1="120" x2="410" y2="190" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/><line x1="465" y1="120" x2="520" y2="190" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/>'
                       f'<rect x="395" y="222" width="140" height="8" rx="3" fill="{ORANGE}"/><path d="M 290 250 C 290 205, 640 205, 640 250" fill="none" stroke="{YEL}" stroke-width="2" stroke-dasharray="7 6"/>'
                       '<text x="640" y="214" font-size="12" font-weight="800" fill="#6F5A66" text-anchor="middle">wolna przestrzeń</text>',
                "obj_badges": [(520, 150), (478, 100), (560, 330)]},
    "section_label": "Przekrój przez urządzenie siłowni plenerowej: słup w fundamencie, ruchome ramiona, nawierzchnia w wolnej przestrzeni, podbudowa",
    "section_cap": "<b>Przekrój przez urządzenie.</b> Słup stoi w fundamencie betonowym, a w wolnej przestrzeni wokół urządzenia leży nawierzchnia dobrana do wysokości upadku.",
    "section_leg": ["Ruchome ramiona i stopnie z łożyskami w osłonach", "Słup stalowy ocynkowany, malowany proszkowo", "Fundament betonowy według instrukcji producenta, wierzch pod nawierzchnią", "Nawierzchnia: EPDM, płyty gumowe albo trawa, zależnie od wysokości upadku", "Warstwa SBR pod EPDM", "Podbudowa z kruszywa albo asfaltobetonu", "Grunt rodzimy zagęszczony"],
    "wyk_blocks": [("Urządzenia", ["Stal ocynkowana ogniowo i malowana proszkowo albo stal nierdzewna.", "Łożyska zamknięte, bez smarowania przy każdym przeglądzie albo z łatwym dostępem do smarowania.", "Brak miejsc, w których można przytrzasnąć palce: osłony na ruchomych połączeniach.", "Tabliczka na każdym urządzeniu: opis ćwiczenia, minimalny wzrost, numer alarmowy."]),
                   ("Fundamenty", ["Fundamenty betonowe według instrukcji producenta.", "Wierzch fundamentu pod nawierzchnią, bez wystających kotew.", "Kotwy i śruby zabezpieczone przed odkręceniem."]),
                   ("Nawierzchnia", ["Rodzaj zależy od wysokości swobodnego upadku podanej przez producenta: przy niskich urządzeniach często wystarcza trawa lub utwardzenie, przy wyższych potrzebna jest nawierzchnia amortyzująca według PN-EN 1177.", "EPDM na SBR: ciągła, równa, dobra dla wózków i balkoników.", "Płyty gumowe: szybki montaż i łatwa wymiana fragmentu.", "Kontrastowy kolor wolnej przestrzeni pomaga osobom słabowidzącym."]),
                   ("Odwodnienie", ["Spadek ok. 1–2% albo nawierzchnia przepuszczalna na przepuszczalnej podbudowie.", "Bez kałuż przy stopniach i siedziskach: zimą zamieniają się w lód.", "Odpływ wody poza dojście, żeby ścieżka była sucha."]),
                   ("Kolorystyka", ["Kolor nawierzchni może oznaczać poziom intensywności ćwiczeń albo wolną przestrzeń wokół urządzeń.", "Ścieżka z grafiką prowadzi od rozgrzewki do rozciągania.", "Kolory muszą być kontrastowe: pomagają osobom słabowidzącym."], "wide")],
    "ot": "Strefa ruchu to także cień, ławki i bezpieczna droga do domu po zmroku.",
    "front": GYM_FRONT, "front_size": (11, 2.4), "lux": "ok. 30–50 lx", "light_h": "4–5 m",
    "light_label": "Oświetlenie siłowni plenerowej: dwa słupy 4–5 m po przeciwnych stronach, ok. 30–50 lx",
    "light_cap": "<b>Oświetlenie strefy.</b> Dwie latarnie 4–5 m po przeciwnych stronach albo oprawy na latarniach alejki. Do ćwiczeń rekreacyjnych wystarcza ok. 30–50 lx, równo na całej strefie i na dojściu.",
    "oswietlenie": ["Natężenie ok. 30–50 lx, równe na urządzeniach i dojściu (zalecenie Gamefields dla rekreacji).", "Światło bez oślepiania osób na wyciągu i orbitreku, które patrzą w górę.", "Sterowanie czasowe ogranicza uciążliwość dla sąsiadów."],
    "odpoczynek": ["Ławki z oparciem i podłokietnikami: łatwiej z nich wstać osobom starszym.", "Poidełko, kosz na śmieci, stojak rowerowy i miejsce na balkonik.", "Tablica z ćwiczeniami, zasadami i numerem alarmowym."],
    "zielen": ["Drzewa po stronie południowej i zachodniej dają cień w lecie.", "Bez gałęzi nad urządzeniami: liście i gałęzie na nawierzchni są śliskie.", "Trawnik między urządzeniami przyjmuje wodę deszczową."],
    "faq": [("Ile miejsca potrzeba?", "Cztery urządzenia z wolną przestrzenią zajmują ok. 8 × 7 m, razem z otoczeniem ok. 60 m². Siłownia osiedlowa z 6–8 urządzeniami to ok. 12 × 8 m, czyli ok. 120 m²."),
            ("Czym siłownia plenerowa różni się od street workoutu?", "Siłownia ma urządzenia z ruchomymi elementami, które prowadzą ruch: orbitrek, wioślarz, biegacz. Park do street workoutu ma stałe drążki i poręcze, na których ćwiczy się z ciężarem własnego ciała. Oba typy można połączyć w jednej strefie ruchu."),
            ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Ćwiczenia są ciche, ale zalecamy min. 15 m od okien mieszkań, bo strefa bywa miejscem spotkań."),
            ("Czy z urządzeń mogą korzystać osoby na wózkach?", "Z części tak, np. z wyciągu, rotora ręcznego albo urządzeń do ćwiczeń ramion, jeśli producent przewidział korzystanie z wózka. Potrzebne są też równe dojście i miejsce manewrowe przy urządzeniu. Dobór warto sprawdzić z przyszłymi użytkownikami."),
            ("Czy to jest strefa rehabilitacji?", "Nie. PN-EN 16630 dotyczy bezpieczeństwa urządzeń, nie ich funkcji leczniczej. Strefę do ćwiczeń leczniczych projektuje się z fizjoterapeutą albo placówką, która będzie prowadzić zajęcia."),
            ("Jak często robić przeglądy?", "Codzienną kontrolę wzrokową i przeglądy okresowe prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7 i instrukcji producenta. Ruchome elementy i łożyska wymagają regularnego serwisu.")],
    "next": [("/karty-sportow/street-workout/", "Karta sportu 04", "Street workout i kalistenika", "Drążki i poręcze do ćwiczeń z ciężarem ciała."),
             ("/karty-sportow/podesty-do-tanca-i-cwiczen/", "Karta sportu 25", "Podesty do tańca i ćwiczeń", "Miejsce na zajęcia grupowe obok siłowni."),
             ("/nawierzchnie-sportowe/", "Oferta", "Nawierzchnie sportowe", "EPDM, płyty gumowe i inne systemy.")],
    "tile": {"view": "front", "W": 11, "H": 2.4, "prims": GYM_FRONT, "ground": RUBBER, "label": "Schemat siłowni plenerowej: siedem urządzeń z ruchomymi elementami"},
    "tile_tags": ["urządzenia 1,1–2,2 m", "PN-EN 16630", "teren od 60 m²"],
})
SILOWNIA["nums"][0] = ("Ćwiczy", "1–15 osób", "każdy we własnym tempie")

CARDS_A = [SILOWNIA]
