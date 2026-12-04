#!/usr/bin/env python3
"""Karty sportów 13-25 (4.12.2026): generuje <slug>.html (treść strony WordPress) i <slug>-tile.svg (kafelek katalogu)."""
import sys

from cards_engine import page, tile
from cards_common import HERE
import new_cards_a

CARDS = list(new_cards_a.CARDS_A)
for mod in ("new_cards_b", "new_cards_c"):
    try:
        CARDS += __import__(mod).__dict__["CARDS_" + mod[-1].upper()]
    except ModuleNotFoundError:
        pass

if __name__ == "__main__":
    only = sys.argv[1:]
    for c in CARDS:
        if only and c["slug"] not in only:
            continue
        out = page(c)
        (HERE / f'{c["slug"]}.html').write_text(out, encoding="utf-8")
        (HERE / f'{c["slug"]}-tile.svg').write_text(tile(c), encoding="utf-8")
        print(c["n"], c["slug"], len(out))
