"""Shared parts of the sport cards (karty sportów): CSS of the live cards, palette and drawing helpers."""
import html
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TPL = (HERE / "koszykowka-3x3.live.html").read_text(encoding="utf-8")
STYLE = re.search(r"<style>.*?</style>", TPL, re.S).group(0)
FONT = 'font-family="GHInter,Inter,Arial,sans-serif"'
INK, MUTED, LIME, GREEN, COURT, GRASS = "#47132D", "#6F5A66", "#D8FF77", "#28554F", "#2F6FB0", "#B9D98F"
TABLE, NET, ORANGE, PINK = "#F4F1EC", "#47132D", "#F08A3C", "#F2457E"
f = lambda v: f"{v:.1f}"


def svg(vb, label, body, extra=""):
    return f'<svg viewBox="{vb}" role="img" aria-label="{html.escape(label)}" {FONT}{extra}>{body}</svg>'


def text(x, y, s, size=13, w=700, fill=INK, anchor="middle", extra=""):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{extra}>{html.escape(s)}</text>'


def dim_h(x1, x2, y, label, below=True):
    t = y + 18 if below else y - 8
    return (f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="{f(x1)}" y1="{f(y)}" x2="{f(x2)}" y2="{f(y)}"/>'
            f'<line x1="{f(x1)}" y1="{f(y-6)}" x2="{f(x1)}" y2="{f(y+6)}"/><line x1="{f(x2)}" y1="{f(y-6)}" x2="{f(x2)}" y2="{f(y+6)}"/></g>'
            + text((x1 + x2) / 2, t, label, 14, 800))


def dim_v(x, y1, y2, label, right=True):
    return (f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="{f(x)}" y1="{f(y1)}" x2="{f(x)}" y2="{f(y2)}"/>'
            f'<line x1="{f(x-6)}" y1="{f(y1)}" x2="{f(x+6)}" y2="{f(y1)}"/><line x1="{f(x-6)}" y1="{f(y2)}" x2="{f(x+6)}" y2="{f(y2)}"/></g>'
            + text(x + (10 if right else -10), (y1 + y2) / 2 + 5, label, 14, 800, anchor="start" if right else "end"))


def badge(x, y, n, fill=INK):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="12" fill="{fill}" stroke="#fff" stroke-width="2"/>' + text(x, y + 4.5, str(n), 13, 800, "#fff")


def table_top(cx, cy, s, rot=False):
    """Table seen from above: 3 × 1,5 m top, net 1,7 m across the middle. s = px per metre."""
    L, W = 3 * s, 1.5 * s
    if rot:
        L, W = W, L
    out = f'<rect x="{f(cx-L/2)}" y="{f(cy-W/2)}" width="{f(L)}" height="{f(W)}" rx="{f(0.12*s)}" fill="{TABLE}" stroke="{INK}" stroke-width="2.5"/>'
    if rot:
        out += f'<rect x="{f(cx-0.85*s)}" y="{f(cy-0.05*s-1.5)}" width="{f(1.7*s)}" height="{f(0.1*s+3)}" fill="{NET}"/>'
    else:
        out += f'<rect x="{f(cx-0.05*s-1.5)}" y="{f(cy-0.85*s)}" width="{f(0.1*s+3)}" height="{f(1.7*s)}" fill="{NET}"/>'
    return out



lvl = lambda n: '<p class="gsp-lvl" aria-hidden="true">' + "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(5)) + "</p>"
PROF = [("Kto gra", None, "Dzieci, młodzież, dorośli", "Gra jeden na jednego albo dwóch na dwóch. Piłkarze ćwiczą przy stole technikę."),
        ("Próg wejścia", 2, "Niski", "Wystarczy piłka nożna. Zasady są proste, a gra nie wymaga dużo biegania."),
        ("Infrastruktura", 2, "Stół, nawierzchnia", "Stół zewnętrzny przykręcony do podłoża i równa, utwardzona strefa wokół."),
        ("Sezon", None, "Większość roku", "Gra przy suchej pogodzie. Na mokrym blacie piłka odbija się gorzej."),
        ("Hałas", 2, "Niski", "Piłka odbija się tylko od stołu. Słychać uderzenia w blat i głosy graczy."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy stołu, mocowań i siatki, czyszczenie blatu, odnawianie nawierzchni co kilka lat."),
        ("Krajobraz", 1, "Obiekt niski", "Stół ma ok. 90 cm wysokości. Strefa jest płaska i łatwo wpisuje się w otoczenie."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 80–100 m² utwardzonej nawierzchni. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 4, "Wysoka", "Gra międzypokoleniowa, turnieje osiedlowe, trening techniki dla klubów piłkarskich i lekcje WF.")]


def prof(PROF):
    out = []
    for dt, n, b, t in PROF:
        out.append(f"<div><dt>{dt}</dt>{lvl(n) if n else ''}<dd><b>{b}</b>{t}</dd></div>")
    return '<dl class="gsp-prof">' + "".join(out) + "</dl>"


ul = lambda items, cls="gsp-list": f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
leg = lambda items, colored=False: '<ol class="gsp-leg">' + "".join(
    f'<li><b{f" class=\"c{k+1}\"" if colored else ""}>{k+1}</b><span>{t}</span></li>' for k, t in enumerate(items)) + "</ol>"

