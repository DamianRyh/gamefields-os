#!/usr/bin/env python3
"""Sekcja „Strefy ruchu i rekreacji” (karty sportów 13-25) w Bazie wiedzy, wstawiana po sekcji #karty.
Użycie jako moduł: add_strefy(html) -> html, albo: python3 add_strefy.py wejście.html wyjście.html (treść raw strony 3717)."""
import html as H
import json
import pathlib
import sys

CARDS_DIR = pathlib.Path(__file__).resolve().parent.parent / "karty-sportow-2026-12"
sys.path.insert(0, str(CARDS_DIR))
from build_new_cards import CARDS  # noqa: E402
from build_strefy import GROUPS, BY  # noqa: E402

SITE = "https://www.gamefields.eu/"
MARK = 'id="strefy"'
CSS = '<style>.gfw-card .ph svg{position:absolute;inset:0;width:100%;height:100%;transition:transform .8s cubic-bezier(.2,.7,.2,1)}.gfw-card:hover .ph svg{transform:scale(1.04)}</style>'


def tile(c):
    svg_ = (CARDS_DIR / f'{c["slug"]}-tile.svg').read_text(encoding="utf-8").replace("<svg ", '<svg preserveAspectRatio="xMidYMid meet" ', 1)
    return (f'<li><a class="gfw-card" href="/karty-sportow/{c["slug"]}/"><span class="ph" style="--bg:#EFEAE5">{svg_}<span class="num">Karta {c["n"]:02d}</span></span>'
            f'<span class="tx"><b>{H.escape(c["name"])}</b><p>{H.escape(c["tile_desc"])}</p><span class="key">'
            + "".join(f"<span>{H.escape(k)}</span>" for k in c["tile_tags"]) + '</span></span></a></li>')


def section():
    order = [BY[s] for g in GROUPS for s in g[3]]
    hub = ('<li><a class="gfw-card" href="/strefy-ruchu-i-rekreacji/"><span class="ph" style="--bg:#5B3FD6">'
           f'{(CARDS_DIR / "skateparki-tile.svg").read_text(encoding="utf-8").replace("<svg ", "<svg preserveAspectRatio=\"xMidYMid meet\" ", 1)}'
           '<span class="num">Przegląd</span></span><span class="tx"><b>Strefy ruchu i rekreacji</b>'
           '<p>Wszystkie 13 kart w trzech grupach i tabela porównawcza: teren, hałas, odległość od okien i normy.</p>'
           '<span class="key"><span>13 kart</span><span>porównanie</span></span></span></a></li>')
    return (f'\n\n{CSS}\n<section class="gfa-sec" {MARK}><div class="w">\n'
            '  <div class="gfa-head"><h2 class="d">Strefy ruchu i rekreacji.</h2><p>Nie tylko boiska: siłownie plenerowe, tory OCR, parkour, bouldering, podesty, pumptracki, wrotkowiska, tory dla rolek, skateparki, ścianki tenisowe, pétanque, tenis stołowy i gry stolikowe. Te same karty: dla kogo, ile miejsca, gdzie postawić, jak wykonać.</p></div>\n'
            f'  <ul class="gfw-cards gfw-cards4" role="list">{"".join(tile(c) for c in order)}{hub}</ul>\n</div></section>')


def add_strefy(src):
    if MARK in src:
        return src
    i = src.index('id="karty"')
    j = src.index("</section>", i) + len("</section>")
    src = src[:j] + section() + src[j:]
    # JSON-LD: karty 13-25 i strona przeglądu w hasPart
    a = '{"@type":"Article","headline":"Karta sportu: Siatkówka","url":"https://www.gamefields.eu/karty-sportow/siatkowka/"}'
    if a not in src:
        a = a.replace('":"', '": "').replace('","', '", "')
    extra = [{"@type": "Article", "headline": "Karta sportu: " + c["name"], "url": f'{SITE}karty-sportow/{c["slug"]}/'} for c in CARDS] + \
            [{"@type": "CollectionPage", "headline": "Strefy ruchu i rekreacji", "url": SITE + "strefy-ruchu-i-rekreacji/"}]
    sep = (",", ":") if '":"' in a else (", ", ": ")
    src = src.replace(a, a + "".join("," + json.dumps(e, ensure_ascii=False, separators=sep) for e in extra), 1)
    return src


if __name__ == "__main__":
    out = add_strefy(open(sys.argv[1], encoding="utf-8").read())
    assert "&&" not in out
    open(sys.argv[2], "w", encoding="utf-8").write(out)
    print("ok", len(out))
