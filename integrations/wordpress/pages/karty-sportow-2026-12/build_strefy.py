#!/usr/bin/env python3
"""Strona „Strefy ruchu i rekreacji” (/strefy-ruchu-i-rekreacji/): przegląd kart sportów 13-25 w trzech grupach
z tabelą porównawczą. Dane pochodzą wyłącznie z kart (new_cards_a/b/c.py). Wynik: strefy-ruchu-i-rekreacji.html."""
import json
import re

from cards_common import STYLE, HERE
from cards_engine import esc, zdobadz_cta
from build_new_cards import CARDS

SITE = "https://www.gamefields.eu"
BY = {c["slug"]: c for c in CARDS}
GROUPS = [
    ("trening", "Trening i ruch.", "Siła, sprawność i zajęcia grupowe: od urządzeń dla seniorów po przeszkody, bloki i ściankę wspinaczkową.",
     ["silownie-plenerowe", "tory-ocr", "parki-parkour", "bouldering-plenerowy", "podesty-do-tanca-i-cwiczen"]),
    ("kolka", "Na kółkach.", "Rower, hulajnoga, deskorolka i rolki. Gładka nawierzchnia, dużo miejsca i najwięcej hałasu w tej grupie.",
     ["pumptracki", "wrotkowiska", "tory-dla-rolek", "skateparki"]),
    ("gry", "Gry i odbijanie.", "Małe obiekty dla każdego wieku: odbijanie piłki, gra w kule, ping-pong i szachy. Stoły i tor do kul są ciche, ścianka do odbijania jest głośna.",
     ["scianki-tenisowe", "boule-petanque", "tenis-stolowy-plenerowy", "szachy-i-gry-stolikowe"]),
]
assert sorted(s for g in GROUPS for s in g[3]) == sorted(BY)
LVL = ["", "bardzo niski", "niski", "średni", "wysoki", "bardzo wysoki"]


def noise(c):
    return next(lv for lab, lv, *_ in c["prof"] if lab == "Hałas")


NORM = {"silownie-plenerowe": "PN-EN 16630", "tory-ocr": "brak osobnej; PN-EN 16630, PN-EN 16899", "parki-parkour": "PN-EN 16899",
        "bouldering-plenerowy": "PN-EN 12572-2", "podesty-do-tanca-i-cwiczen": "brak osobnej; nośność PN-EN 1991-1-1",
        "pumptracki": "brak osobnej; w praktyce PN-EN 14974", "wrotkowiska": "brak osobnej; nawierzchnia PN-EN 14877",
        "tory-dla-rolek": "brak osobnej; nawierzchnia PN-EN 14877", "skateparki": "PN-EN 14974", "scianki-tenisowe": "brak osobnej",
        "boule-petanque": "brak osobnej; przepisy FIPJP", "tenis-stolowy-plenerowy": "PN-EN 14468-1", "szachy-i-gry-stolikowe": "brak osobnej"}


def norm(c):
    return NORM[c["slug"]]


def tile(c):
    svg_ = open(HERE / f'{c["slug"]}-tile.svg', encoding="utf-8").read()
    return (f'<li><a href="/karty-sportow/{c["slug"]}/">{svg_}<span class="n">Karta {c["n"]:02d}</span><b>{esc(c["name"])}</b>'
            f'<p>{esc(c["tile_desc"])}</p><span class="go">Otwórz kartę →</span></a></li>')


rows = "".join(
    f'<tr><td><a href="/karty-sportow/{c["slug"]}/"><b>{esc(c["name"])}</b></a></td><td>{fmt}</td><td>{LVL[noise(c)]}</td>'
    f'<td class="r">{"ok. " if c["slug"] == "szachy-i-gry-stolikowe" else "min. "}{c["rec_dist"]} m</td><td>{norm(c)}</td></tr>'
    for g in GROUPS for c in (BY[s] for s in g[3]) for fmt in [f'od {c["area"][0][1]:,} m²'.replace(",", " ")])

areas = [c["area"][0][1] for c in CARDS]
BIG = max(CARDS, key=lambda c: c["area"][-1][1])
loud = [BY[s]["name"] for s in BY if BY[s]["rec_dist"] >= 30]
quiet = [BY[s]["name"] for s in BY if BY[s]["rec_dist"] <= 15]

sections = "".join(
    f'<section class="gfa-sec" id="{k}"><div class="w"><div class="gfa-head"><h2 class="d">{h}</h2><p>{p}</p></div>'
    f'<ul class="gsp-cards" role="list">{"".join(tile(BY[s]) for s in slugs)}</ul></div></section>\n'
    for k, h, p, slugs in GROUPS)

body = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/baza-wiedzy/">Baza wiedzy</a> / <a href="/karty-sportow/">Karty sportów</a> / Strefy ruchu i rekreacji</p>
<h1 class="d">Strefy ruchu i rekreacji.</h1>
<div class="gsp-herogrid"><div><p class="lead">Nie tylko boiska. Trzynaście kart o miejscach do ruchu w parku, przy szkole i na osiedlu: od siłowni plenerowej i skateparku po tor do pétanque i stoły do szachów. Każda karta mówi, dla kogo jest obiekt, ile potrzebuje miejsca, gdzie pasuje, jak go wykonać i jak daleko od okien go postawić.</p></div></div>
<dl class="gfb-nums">
<div><dt>Karty</dt><dd>{len(CARDS)}<small>w trzech grupach</small></dd></div>
<div><dt>Najmniejszy</dt><dd>od {min(areas)} m²<small>stół do gier z siedziskami</small></dd></div>
<div><dt>Największy</dt><dd>ok. {BIG["area"][-1][1]:,} m²<small>pętla do jazdy na rolkach w parku</small></dd></div>
<div><dt>Od okien</dt><dd>min. 10 m<small>przepisy techniczno-budowlane, dla głośnych obiektów więcej</small></dd></div>
</dl>
<nav class="gfa-links" aria-label="Grupy" style="margin-top:22px"><a href="#trening">Trening i ruch</a> · <a href="#kolka">Na kółkach</a> · <a href="#gry">Gry i odbijanie</a> · <a href="#porownanie">Porównanie</a></nav>
</div></section>
{sections}<section class="gfa-sec" id="porownanie"><div class="w"><div class="gfa-head"><h2 class="d">Porównanie.</h2><p>Najmniejszy teren z otoczeniem, poziom hałasu i zalecana odległość od okien mieszkań według kart. Przepisy wymagają co najmniej 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Wyższe wartości to zalecenia Gamefields.</p></div>
<div style="overflow-x:auto"><table class="gfb-table"><thead><tr><th>Obiekt</th><th>Teren</th><th>Hałas</th><th class="r">Od okien</th><th>Norma</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="gsp-txt" style="margin-top:12px">
<div><h3>Hałas decyduje o miejscu</h3><p>Najdalej od okien, min. 30–50 m, warto postawić: {", ".join(n.lower() for n in loud)}. Ciche obiekty, jak {", ".join(quiet[:4]).lower()}, pasują bliżej alejek i miejsc spotkań.</p></div>
<div><h3>Miejsce zależy od formatu</h3><p>Prawie każdy obiekt ma wersję małą i dużą: stół do gier zajmuje ok. 12 m², a tor treningowy do jazdy na rolkach ok. 2000 m². Na każdej karcie są dwa typowe formaty i plan sytuacyjny z odległościami.</p></div>
<div><h3>Strefy łączą się w całość</h3><p>Siłownia obok podestu, pumptrack obok skateparku, stoły do gier obok toru do pétanque. Wspólne dojście, ławki, oświetlenie i dojazd służb obniżają koszt i ożywiają miejsce.</p></div>
</div></div></section>
{zdobadz_cta("", "13 stref ruchu").replace('/zdobadz-boisko/?sport=', '/zdobadz-boisko/').replace('Tryb Ambasadora Młodych · 13 stref ruchu', 'Tryb Ambasadora Młodych').replace('Chcesz to miejsce przy swojej szkole lub osiedlu?', 'Chcesz taką strefę przy szkole lub osiedlu?').replace('z tą kartą sportu', 'z kartą wybranego sportu')}
<section class="gfa-sec gsp-noprint"><div class="w"><ul class="gfa-links"><li><a href="/karty-sportow/">Wszystkie karty sportów</a></li><li><a href="/baza-wiedzy/">Baza wiedzy</a></li><li><a href="/zdobadz-boisko/">Zdobądź miejsce do sportu dla szkoły lub osiedla</a></li></ul></div></section>
</div>""".replace(f'{BIG["area"][-1][1]:,}', f'{BIG["area"][-1][1]:,}'.replace(",", " "))

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Baza wiedzy", "item": SITE + "/baza-wiedzy/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": SITE + "/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Strefy ruchu i rekreacji", "item": SITE + "/strefy-ruchu-i-rekreacji/"}]},
    {"@type": "CollectionPage", "name": "Strefy ruchu i rekreacji", "url": SITE + "/strefy-ruchu-i-rekreacji/", "inLanguage": "pl-PL",
     "description": "Przegląd 13 kart sportów: siłownie plenerowe, tory OCR, parkour, bouldering, podesty, pumptracki, wrotkowiska, tory dla rolek, skateparki, ścianki tenisowe, pétanque, tenis stołowy i gry stolikowe.",
     "hasPart": {"@type": "ItemList", "itemListElement": [
         {"@type": "ListItem", "position": k + 1, "url": f'{SITE}/karty-sportow/{s}/', "name": BY[s]["name"]}
         for k, s in enumerate(s for g in GROUPS for s in g[3])]}}]}
out = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n" + body + "\n<!-- /wp:html -->")
assert "&&" not in out
(HERE / "strefy-ruchu-i-rekreacji.html").write_text(out, encoding="utf-8")
print("strefy-ruchu-i-rekreacji.html", len(out))
