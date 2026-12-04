#!/usr/bin/env python3
"""Dopisuje karty 13-25 do katalogu /karty-sportow/ (strona 5531): kafelki w ul.gsp-cards i pozycje ItemList w JSON-LD.
Użycie: python3 update_catalog.py wejście.html wyjście.html (treść raw strony 5531)."""
import sys
from cards_engine import esc
from build_new_cards import CARDS

src = open(sys.argv[1], encoding="utf-8").read()
items, ld = [], []
for c in CARDS:
    url = f'/karty-sportow/{c["slug"]}/'
    if f'href="{url}"' in src:
        continue
    svg_ = open(f'{c["slug"]}-tile.svg', encoding="utf-8").read()
    items.append(f'<li><a href="{url}">{svg_}<span class="n">Karta {c["n"]:02d}</span><b>{esc(c["name"])}</b><p>{esc(c["tile_desc"])}</p><span class="go">Otwórz kartę →</span></a></li>')
    ld.append(f', {{"@type": "ListItem", "position": {c["n"]}, "url": "https://www.gamefields.eu{url}", "name": "{c["name"]}"}}')
end = src.index("</ul>", src.index('class="gsp-cards"'))
src = src[:end] + "".join(items) + src[end:]
anchor = '"name": "Siatkówka"}'
i = src.index(anchor) + len(anchor)
src = src[:i] + "".join(ld) + src[i:]
assert "&&" not in src
open(sys.argv[2], "w", encoding="utf-8").write(src)
print(len(items), "kart dopisanych")
