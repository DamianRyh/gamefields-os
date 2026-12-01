#!/usr/bin/env python3
"""Karta sportu 05: Teqball (1.12.2026).

Same layout and CSS as the cards ChatGPT built on the live site (copied from koszykowka-3x3.live.html);
content and drawings are new. Facts: FITEQ rules (table 3 × 1,7 m incl. net, playing surface 76 cm at the top and
56,5 cm at the ends, net 14 cm, competition court min. 16 × 12 m, sets to 12 points, best of 3, max. 3 touches,
not the same body part twice in a row, in doubles a pass between teammates) and the Studio catalogue
(public/sport-surfaces/catalog.json: teqball zone 16 × 12 m, akryl sportowy). Recreational zone 10 × 8 m and the
distances are Gamefields recommendations and are labelled as such.

Output: teqball.html (the whole content of the page /karty-sportow/teqball/, parent 5531).
"""
import html
import json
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
SLUG = "karty-sportow/teqball"
URL = "https://www.gamefields.eu/" + SLUG + "/"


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


# ---------- 1. hero: isometric zone with the table ----------
def hero():
    s = 25.0
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    o = []
    o.append(poly([(-4, -3), (18, -3), (18, 15), (-4, 15)], GRASS))
    o.append(poly([(-1, -0.5), (12, -0.5), (12, 9.5), (-1, 9.5)], "#C9C1BB"))
    o.append(poly([(12, 3.6), (18, 3.6), (18, 5.4), (12, 5.4)], "#D9D1CB"))  # path
    o.append(poly([(0, 0), (11, 0), (11, 9), (0, 9)], GREEN, ' stroke="#fff" stroke-width="2" stroke-linejoin="round"'))
    o.append(poly([(0.5, 0.5), (10.5, 0.5), (10.5, 8.5), (0.5, 8.5)], "none", f' stroke="{LIME}" stroke-width="2.5" stroke-linejoin="round"'))
    # pattern stripes on the zone (painted surface)
    for k in range(4):
        x0 = 1.2 + k * 0.9
        o.append(poly([(x0, 0.5), (x0 + 0.45, 0.5), (x0 + 0.45, 8.5), (x0, 8.5)], LIME, ' fill-opacity=".22"'))
        o.append(poly([(9.8 - k * 0.9 - 0.45, 0.5), (9.8 - k * 0.9, 0.5), (9.8 - k * 0.9, 8.5), (9.8 - k * 0.9 - 0.45, 8.5)], LIME, ' fill-opacity=".22"'))
    # table: length along x (4..7), width along y (3.75..5.25), surface 0.565 -> 0.76 -> 0.565
    x0, y0, L, W = 4.0, 3.75, 3.0, 1.5
    h = lambda t: 0.565 + 0.195 * (1 - (2 * t - 1) ** 2)
    o.append(poly([(x0 + .9, y0 + .45), (x0 + 2.1, y0 + .45), (x0 + 2.1, y0 + 1.05), (x0 + .9, y0 + 1.05)], "#000", ' fill-opacity=".18"'))
    # pedestal
    o.append(poly([(x0 + 1.1, y0 + 1.05, 0), (x0 + 1.9, y0 + 1.05, 0), (x0 + 1.9, y0 + 1.05, 0.5), (x0 + 1.1, y0 + 1.05, 0.5)], "#2C2140"))
    o.append(poly([(x0 + 1.9, y0 + .45, 0), (x0 + 1.9, y0 + 1.05, 0), (x0 + 1.9, y0 + 1.05, 0.5), (x0 + 1.9, y0 + .45, 0.5)], "#47132D"))
    n = 16
    for i in range(n):
        t1, t2 = i / n, (i + 1) / n
        xa, xb = x0 + L * t1, x0 + L * t2
        o.append(poly([(xa, y0, h(t1)), (xb, y0, h(t2)), (xb, y0 + W, h(t2)), (xa, y0 + W, h(t1))], TABLE if i % 2 == 0 else "#ECE7E1"))
        o.append(poly([(xa, y0 + W, h(t1)), (xb, y0 + W, h(t2)), (xb, y0 + W, h(t2) - .08), (xa, y0 + W, h(t1) - .08)], ORANGE))
    o.append(poly([(x0 + L, y0, .565), (x0 + L, y0 + W, .565), (x0 + L, y0 + W, .485), (x0 + L, y0, .485)], "#C9662B"))
    xm = x0 + 1.5
    o.append(poly([(xm, y0 - .1, .76), (xm, y0 + W + .1, .76), (xm, y0 + W + .1, .90), (xm, y0 - .1, .90)], NET))
    # ball
    bx, by = P(5.7, 4.3, 2.1)
    o.append(f'<circle cx="{bx}" cy="{by}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    # benches
    for (bx0, by0) in ((1.5, 9.8), (6.5, 9.8)):
        o.append(poly([(bx0, by0, .45), (bx0 + 2, by0, .45), (bx0 + 2, by0 + .5, .45), (bx0, by0 + .5, .45)], "#C99A6B"))
        o.append(poly([(bx0, by0 + .5, .45), (bx0 + 2, by0 + .5, .45), (bx0 + 2, by0 + .5, 0), (bx0, by0 + .5, 0)], "#A87A4E"))
    # lamp poles (two, opposite corners)
    for (lx, ly) in ((-0.7, 9.7), (11.7, -0.7)):
        a, b = P(lx, ly, 0), P(lx, ly, 5)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="3"/><rect x="{f(float(b[0])-9)}" y="{f(float(b[1])-3)}" width="18" height="6" rx="2" fill="{INK}"/>')
    # trees
    for (tx, ty, r) in ((-3, 1, 1.3), (-2.5, 11, 1.5), (15, -1.5, 1.4), (16, 11, 1.2), (3, 13.5, 1.3)):
        a, b = P(tx, ty, 0), P(tx, ty, 2.4)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-330 -150 790 560", "Ilustracja: strefa do teqballa ze stołem pośrodku, nawierzchnią malowaną we wzór, ławkami, oświetleniem i dojściem", "".join(o))


# ---------- 2. how the game works (top view) ----------
def game():
    s = 70
    cx, cy = 330, 190
    o = [f'<rect width="660" height="380" fill="{GREEN}"/>',
         f'<rect x="20" y="20" width="620" height="340" fill="none" stroke="{LIME}" stroke-width="2.5" stroke-dasharray="10 8"/>',
         table_top(cx, cy, s)]
    # players
    for (px, py, col, n) in ((80, 150, PINK, "A"), (580, 230, "#6336F5", "B")):
        o.append(f'<circle cx="{px}" cy="{py}" r="17" fill="{col}" stroke="#fff" stroke-width="3"/>' + text(px, py + 5, n, 15, 800, "#fff"))
    # ball path: B serves, ball bounces once on A's half, A plays (touches), returns to B's half
    o.append(f'<path d="M560 222 Q 430 120 {cx-60} {cy-25}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/>')
    o.append(f'<path d="M{cx-60} {cy-25} Q 170 80 96 140" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/>')
    o.append(f'<path d="M96 160 Q 230 300 {cx+65} {cy+28}" fill="none" stroke="{LIME}" stroke-width="3"/>')
    o.append(f'<circle cx="{cx-60}" cy="{cy-25}" r="9" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<circle cx="{cx+65}" cy="{cy+28}" r="9" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(badge(cx - 60, cy - 52, 1, PINK))
    o.append(badge(150, 115, 2, PINK))
    o.append(badge(cx + 65, cy + 56, 3, "#6336F5"))
    o.append(f'<rect x="196" y="320" width="268" height="28" rx="14" fill="#fff"/>' + text(330, 339, "do 3 dotknięć · bez rąk · set do 12 pkt", 13, 800))
    return svg("0 0 660 380", "Jak wygląda gra w teqball: piłka odbija się raz na stole po stronie gracza, gracz ma do trzech dotknięć bez użycia rąk i odgrywa piłkę na stronę rywala", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="art5" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzt5" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="560" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="352" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(208, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(10):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 12.8  # px per metre
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzt5)"/>')       # 10 m from windows
    o.append(f'<line x1="0" y1="{f(80+15*s)}" x2="640" y2="{f(80+15*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="476" width="640" height="84" fill="#9D948E"/><rect x="0" y="514" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 506, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(476-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzt5)"/>')
    # zone 10 x 8 m, centred
    zx, zy = 200, 80 + 17 * s
    o.append(f'<rect x="{f(zx-12)}" y="{f(zy-12)}" width="{f(10*s+24)}" height="{f(8*s+24)}" fill="#C9C1BB"/>')
    o.append(f'<rect x="{zx}" y="{f(zy)}" width="{f(10*s)}" height="{f(8*s)}" fill="{GREEN}" stroke="{LIME}" stroke-width="2"/>')
    o.append(table_top(zx + 5 * s, zy + 4 * s, s))
    # second option: table under trees? benches
    o.append(f'<rect x="{f(zx+10*s+18)}" y="{f(zy+2*s)}" width="10" height="{f(4*s)}" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    # path and service access
    o.append(f'<rect x="{f(zx+10*s+12)}" y="{f(zy+3.4*s)}" width="{f(640-zx-10*s-12)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M560 {f(zy+3.4*s)} V 470" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#art5)"/>')
    for (tx, ty, r) in ((70, 250, 22), (120, 330, 26), (520, 230, 24), (600, 330, 20), (80, 420, 18)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    # dimensions
    o.append(f'<line x1="470" y1="84" x2="470" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#art5)" marker-end="url(#art5)"/>' + text(480, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="430" y1="84" x2="430" y2="{f(80+15*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#art5)" marker-end="url(#art5)"/>' + text(420, 80 + 12 * s, "15 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 5 * s, zy - 26, 1))
    o.append(badge(600, 100, 2, PINK))
    o.append(badge(600, 80 + 15 * s, 3, "#6336F5"))
    o.append(badge(zx + 10 * s + 23, zy + 1.3 * s, 4, "#C98E6B"))
    o.append(badge(600, zy + 4.3 * s, 5, MUTED))
    o.append(badge(560, 440, 6, ORANGE))
    return svg("0 0 640 560", "Plan sytuacyjny strefy do teqballa: min. 10 m od okien i ulicy, zalecane 15 m od okien, ławki, dojście i dojazd służb", "".join(o))


# ---------- 4. two tables zone ----------
def zone():
    s = 26
    o = [f'<rect width="760" height="400" fill="{GRASS}"/>',
         f'<rect x="40" y="40" width="{f(20*s)}" height="{f(10*s)}" fill="#C9C1BB"/>']
    for k in range(2):
        x = 40 + k * 10 * s
        o.append(f'<rect x="{f(x+4)}" y="44" width="{f(10*s-8)}" height="{f(8*s)}" fill="{GREEN}" stroke="{LIME}" stroke-width="2"/>')
        o.append(table_top(x + 5 * s, 44 + 4 * s, s))
        o.append(text(x + 5 * s, 44 + 8 * s - 12, "10 × 8 m", 14, 800, "#fff"))
    for k in range(5):
        o.append(f'<rect x="{f(70+k*95)}" y="{f(44+8*s+16)}" width="70" height="12" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(text(40 + 10 * s, 44 + 8 * s + 50, "ławki dla czekających i kibiców", 13, 700, MUTED))
    o.append(dim_h(40, 40 + 20 * s, 22, "ok. 20 m", below=False))
    o.append(dim_v(40 + 20 * s + 24, 40, 40 + 10 * s, "ok. 10 m"))
    for (tx, ty, r) in ((640, 90, 30), (700, 220, 26), (650, 330, 22)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-7}" cy="{ty-7}" r="{r*.5}" fill="#6AA672"/>')
    return svg("0 0 760 400", "Strefa z dwoma stołami do teqballa obok siebie, ok. 20 × 10 m, z ławkami", "".join(o))


# ---------- 5, 6. types (top views) ----------
def type_view(Lm, Wm, label_l, label_w, s):
    x0, y0 = 50, 40
    L, W = Lm * s, Wm * s
    o = [f'<rect x="{x0}" y="{y0}" width="{f(L)}" height="{f(W)}" fill="{GREEN}" stroke="{LIME}" stroke-width="3"/>',
         table_top(x0 + L / 2, y0 + W / 2, s),
         dim_h(x0, x0 + L, y0 + W + 22, label_l),
         dim_v(x0 + L + 22, y0, y0 + W, label_w)]
    return svg(f"0 0 {f(x0+L+110)} {f(y0+W+60)}", f"Schemat strefy do teqballa {label_l} × {label_w} ze stołem pośrodku", "".join(o))


# ---------- 7. the table from the side ----------
def table_side():
    s = 200  # px per metre
    x0, g = 130, 260  # left end of table, ground line
    L = 3 * s
    pts = []
    for i in range(41):
        t = i / 40
        z = 0.565 + 0.195 * (1 - (2 * t - 1) ** 2)
        pts.append((x0 + L * t, g - z * s))
    top = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
    under = " ".join(f"{f(x)},{f(y+16)}" for x, y in reversed(pts))
    o = [f'<rect x="0" y="{g}" width="880" height="40" fill="#C9C1BB"/><rect x="0" y="{g}" width="880" height="4" fill="{GREEN}"/>',
         f'<polygon points="{top} {under}" fill="{TABLE}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>',
         f'<rect x="{f(x0+L/2-90)}" y="{f(g-0.76*s+14)}" width="180" height="{f(0.76*s-14)}" fill="#2C2140"/>',
         f'<rect x="{f(x0+L/2-5)}" y="{f(g-0.90*s)}" width="10" height="{f(0.14*s)}" fill="{NET}"/>',
         dim_h(x0, x0 + L, 34, "3,00 m", below=False),
         dim_v(x0 + L / 2 + 110, g - 0.76 * s, g, "76 cm"),
         dim_v(x0 - 20, g - 0.565 * s, g, "56,5 cm", right=False),
         dim_v(x0 + L / 2 - 40, g - 0.90 * s, g - 0.76 * s, "14 cm", right=False),
         text(x0 + L + 70, g - 0.4 * s, "szer. 1,50 m", 14, 800),
         text(x0 + L + 70, g - 0.4 * s + 20, "z siatką 1,70 m", 13, 700, MUTED)]
    return svg("0 0 880 310", "Stół do teqballa z boku: długość 3 m, najwyższy punkt blatu 76 cm, końce 56,5 cm, siatka 14 cm nad blatem", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grt8" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agt8" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grt8)"/>',
         '<rect x="20" y="276" width="860" height="24" fill="url(#agt8)"/>',
         '<rect x="20" y="262" width="860" height="14" fill="#9D948E"/>',
         f'<rect x="20" y="258" width="860" height="4" fill="{GREEN}"/>',
         '<rect x="330" y="262" width="240" height="70" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>']
    s = 150
    x0, g = 225, 258
    pts = [(x0 + 3 * s * i / 40, g - (0.565 + 0.195 * (1 - (2 * i / 40 - 1) ** 2)) * s) for i in range(41)]
    o.append(f'<polygon points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)} {" ".join(f"{f(x)},{f(y+12)}" for x, y in reversed(pts))}" fill="{TABLE}" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<rect x="{f(x0+1.5*s-70)}" y="{f(g-0.76*s+10)}" width="140" height="{f(0.76*s-10)}" fill="#2C2140"/>')
    o.append(f'<rect x="{f(x0+1.5*s-4)}" y="{f(g-0.9*s)}" width="8" height="{f(0.14*s)}" fill="{NET}"/>')
    for bx in (x0 + 1.5 * s - 50, x0 + 1.5 * s + 50):
        o.append(f'<line x1="{f(bx)}" y1="{f(g-4)}" x2="{f(bx)}" y2="300" stroke="#55504D" stroke-width="4"/>')
    o.append(f'<line x1="40" y1="246" x2="140" y2="246" stroke="{MUTED}" stroke-width="1.5"/>' + text(90, 238, "spadek 0,5–1%", 12, 800, MUTED))
    for (x, y, n) in ((x0 + 1.5 * s, g - 0.9 * s - 22, 1), (x0 + 3 * s - 30, g - 0.565 * s - 22, 2), (x0 + 1.5 * s - 100, g - 30, 3),
                      (330 + 240 + 24, 300, 4), (700, 260, 5), (760, 288, 6), (820, 340, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój przez stół do teqballa: stół przykręcony do fundamentu lub płyty, nawierzchnia sportowa, warstwa nośna i podbudowa", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="cone5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%130+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="170" y="258" width="560" height="6" fill="{GREEN}"/>')
    for (px, dirn) in ((150, 1), (750, -1)):
        o.append(f'<polygon points="{px+dirn*14},64 {450-dirn*40},258 {450+dirn*230},258" fill="url(#cone5)"/>')
        o.append(f'<rect x="{px-3}" y="60" width="6" height="200" fill="#8C7A88"/><rect x="{px-14 if dirn>0 else px-6}" y="56" width="20" height="9" rx="2" fill="#FFE57A"/>')
    s = 70
    pts = [(345 + 3 * s * i / 30, 258 - (0.565 + 0.195 * (1 - (2 * i / 30 - 1) ** 2)) * s) for i in range(31)]
    o.append(f'<polygon points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)} {" ".join(f"{f(x)},{f(y+7)}" for x, y in reversed(pts))}" fill="{TABLE}"/>')
    o.append(f'<rect x="425" y="{f(258-0.76*s+6)}" width="50" height="{f(0.76*s-6)}" fill="#47132D"/>')
    o.append(f'<rect x="{f(450-35)}" y="222" width="70" height="22" rx="11" fill="{LIME}"/>' + text(450, 237, "ok. 75 lx", 12, 800))
    o.append(text(150, 50, "4–6 m", 13, 800, "#fff"))
    o.append(text(750, 50, "4–6 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie strefy do teqballa: dwa słupy 4–6 m po przeciwnych stronach, ok. 75 lx", "".join(o))


# ---------- content ----------
FAQ = [
    ("Ile miejsca potrzeba?", "Do gry rekreacyjnej wystarczy strefa ok. 10 × 8 m ze stołem pośrodku, razem z otoczeniem ok. 100 m². Przepisy FITEQ dla zawodów wymagają min. 16 × 12 m."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Teqball jest cichszy od koszykówki, bo piłka nie odbija się od ziemi. Zalecamy min. 15 m od okien mieszkań."),
    ("Jaka nawierzchnia jest najlepsza?", "Piłka odbija się tylko od stołu, więc nawierzchnia ma przede wszystkim dawać pewny chwyt i być bezpieczna przy upadku. Najczęściej akryl albo poliuretan na betonie lub asfaltobetonie, EPDM albo sztuczna trawa."),
    ("Czy stół trzeba przykręcić?", "Tak. Stół w przestrzeni publicznej trzeba przykręcić do fundamentu albo płyty, zgodnie z instrukcją producenta, żeby nie dało się go przesunąć ani przewrócić."),
    ("Czy w teqballa można grać we dwoje i we czworo?", "Tak. Gra się jeden na jednego albo dwóch na dwóch. W deblu drużyna ma do trzech dotknięć i partnerzy muszą sobie choć raz podać piłkę."),
    ("Czy jest norma dla takiego boiska?", "Wymiary stołu i pola gry opisują przepisy FITEQ. Dla stołów do teqballa nie ma osobnej normy PN-EN. Pomocne są PN-EN 15312 (ogólnodostępne urządzenia sportowe), dla nawierzchni PN-EN 14877, a dla przeglądów PN-EN 1176-7."),
]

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


def prof():
    out = []
    for dt, n, b, t in PROF:
        out.append(f"<div><dt>{dt}</dt>{lvl(n) if n else ''}<dd><b>{b}</b>{t}</dd></div>")
    return '<dl class="gsp-prof">' + "".join(out) + "</dl>"


ul = lambda items, cls="gsp-list": f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
leg = lambda items, colored=False: '<ol class="gsp-leg">' + "".join(
    f'<li><b{f" class=\"c{k+1}\"" if colored else ""}>{k+1}</b><span>{t}</span></li>' for k, t in enumerate(items)) + "</ol>"

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Teqball", "item": URL}]},
    {"@type": "Article", "headline": "Teqball — karta sportu: stół, strefa gry, wymiary, lokalizacja",
     "description": "Karta sportu: teqball. Stół 3 × 1,7 m, strefa rekreacyjna 10 × 8 m i strefa zawodów 16 × 12 m, potrzebny teren, odległości od okien, nawierzchnia, montaż stołu, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Teqball"}, "dateModified": "2026-12-01"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Teqball</p>
<p class="gsp-badge"><b>05</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Teqball.</h1>
<div class="gsp-herogrid"><div><p class="lead">Piłka nożna przy zakrzywionym stole. Gracze odbijają piłkę nogą, głową i klatką piersiową, ale nie rękami. Liczą się technika i precyzja, a nie siła, więc przy jednym stole grają razem dzieci, dorośli i zawodnicy. W 2023 roku teqball był dyscypliną Igrzysk Europejskich w Małopolsce.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>1 na 1<small>albo 2 na 2</small></dd></div><div><dt>Stół</dt><dd>3 × 1,7 m<small>blat do 76 cm, siatka 14 cm</small></dd></div><div><dt>Strefa</dt><dd>10 × 8 m<small>rekreacyjnie; zawody 16 × 12 m</small></dd></div><div><dt>Teren</dt><dd>od 100 m²<small>z otoczeniem strefy</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Piłkę odbija się nad siatką na stronę rywala tak, żeby odbiła się raz od jego połowy stołu. Na odegranie gracz albo drużyna ma najwyżej trzy dotknięcia, każdą częścią ciała poza rękami. Nie wolno dotknąć piłki tą samą częścią ciała dwa razy z rzędu ani odegrać jej tą samą częścią ciała dwa razy pod rząd. Set trwa do 12 punktów, mecz do dwóch wygranych setów. Serwis ma dwie próby i zmienia się co cztery punkty.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Jak wygląda gra.</b> Piłka odbija się raz od stołu po stronie gracza (1). Gracz ma do trzech dotknięć bez użycia rąk (2) i odgrywa piłkę na połowę rywala (3). Piłka nie może dotknąć ziemi.</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Strefa rekreacyjna</b> ok. 10 × 8 m ze stołem pośrodku mieści się na osiedlu, w parku i przy szkole. <b>Pole zawodów</b> według przepisów FITEQ ma min. 16 × 12 m. Na tym samym stole gra się też w teqpong i teqis, rakietkami i mniejszą piłką.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest strefa, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof()}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie ją zbudować.</h2><p>Stół zajmuje mało miejsca i jest cichy, więc pasuje tam, gdzie duże boisko się nie zmieści.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Strefa stoi poza pasami 10 m od okien i ulicy, a najlepiej 15 m od okien mieszkań. Przy strefie są ławki, a prowadzi do niej utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Strefa 10 × 8 m ze stołem pośrodku, nawierzchnia utwardzona", "Strefa bez boiska: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 15 m od okien mieszkań", "Ławka dla czekających na grę", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["osiedla, także między blokami, gdzie nie zmieści się boisko", "tereny przy szkołach i boiskach piłkarskich: trening techniki", "parki, z wyjątkiem parków historycznych, i skwery", "ośrodki sportu i rekreacji, kluby piłkarskie", "strefy sportu razem z boiskiem do piłki ulicznej, koszykówki albo kalisteniki", "bulwary, plaże miejskie i place: także w wersji mobilnej na wydarzenia", "przestrzenie pod estakadami i mostami, gdzie dach chroni stół przed deszczem"])}</div><div><h3>Lepiej unikać</h3>{ul(["parki historyczne, polany parkowe i osie widokowe", "bezpośrednie sąsiedztwo ruchliwych ulic, parkingów i dróg rowerowych: piłka wypada poza strefę", "miejsca pod koronami drzew: liście, owoce i ptaki brudzą blat", "miejsca w zagłębieniach terenu, gdzie stoi woda"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują strefę gry z najbliższym otoczeniem.</p></div>
<dl class="gsp-area"><div><dt>Jeden stół</dt><dd>100 m²<small>strefa 10 × 8 m z otoczeniem</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:40%"></i></div></div><div><dt>Dwa stoły</dt><dd>200 m²<small>ok. 20 × 10 m z ławkami</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:80%"></i></div></div><div><dt>Pole zawodów</dt><dd>250 m²<small>min. 16 × 12 m według FITEQ</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Przykładowa strefa z dwoma stołami, ok. 20 × 10 m.</b> Gdy stoły są dwa, gracze czekają na swoją kolej przy ławkach, a turniej osiedlowy idzie dwa razy szybciej.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "stół ustawiony dłuższym bokiem z północy na południe, żeby niskie słońce nie świeciło graczom w oczy", "drzewa na tyle daleko, żeby korzenie nie podnosiły nawierzchni, a liście nie spadały na blat", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 15 m od okien mieszkań", "wolne min. 3,5 m za końcami stołu i ok. 3 m po bokach", "ławki poza strefą gry", "przy ulicy lub parkingu niski płotek albo żywopłot, żeby piłka nie wypadała"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Strefa jest płaska, a stół niski, więc łatwo ją wpisać nawet w kameralne miejsce.", "Jeśli strefa leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do strefy musi dojechać pogotowie i inne służby.", "Stół obok boiska do piłki ulicznej albo koszykówki tworzy strefę sportu dla różnych grup wieku."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Nawierzchnia utwardzona nie przepuszcza wody albo przepuszcza ją powoli, więc woda musi spłynąć. Wystarcza spadek ok. 0,5–1% w stronę trawnika. Pod stołem nie może stać woda. Stół potrzebuje stabilnego podłoża: płyty albo fundamentu, do którego się go przykręca. Przed projektem warto ocenić grunt.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry strefy.</h2><p>Stół według przepisów FITEQ. Wielkość strefy zależy od tego, czy to gra rekreacyjna, czy zawody.</p></div>
<div class="gsp-types"><article><figure>{type_view(10, 8, "10 m", "8 m", 30)}</figure><div class="tx"><p class="k">Typ I</p><h3>Strefa rekreacyjna</h3><p class="sub">osiedle, park, szkoła</p><dl><div><dt>Strefa gry</dt><dd>ok. 10 × 8 m</dd></div><div><dt>Teren z otoczeniem</dt><dd>ok. 100 m²</dd></div><div><dt>Stół (dł. × szer.)</dt><dd>3,00 × 1,50 m, z siatką 1,70 m</dd></div><div><dt>Wolne miejsce</dt><dd>3,5 m za końcami, ok. 3 m po bokach</dd></div><div><dt>Źródło</dt><dd>zalecenie Gamefields</dd></div></dl></div></article><article><figure>{type_view(16, 12, "16 m", "12 m", 18.75)}</figure><div class="tx"><p class="k">Typ II</p><h3>Pole zawodów</h3><p class="sub">ośrodki sportu, turnieje</p><dl><div><dt>Pole gry</dt><dd>min. 16 × 12 m</dd></div><div><dt>Teren z otoczeniem</dt><dd>ok. 250 m²</dd></div><div><dt>Wolna wysokość</dt><dd>min. 7 m (w hali)</dd></div><div><dt>Stół</dt><dd>3,00 × 1,70 m z siatką</dd></div><div><dt>Źródło</dt><dd>przepisy FITEQ</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{table_side()}<figcaption><b>Stół z boku.</b> Blat jest wygięty w łuk: najwyżej, 76 cm, przy siatce, a na końcach 56,5 cm. Sztywna siatka wystaje 14 cm nad blat, więc stół ma razem ok. 90 cm wysokości. Blat ma 1,50 m szerokości, z siatką 1,70 m.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary stołu, siatki i pola gry opisują przepisy FITEQ (Międzynarodowej Federacji Teqballa). Dla stołów do teqballa nie ma osobnej normy PN-EN. Urządzenia ogólnodostępne warto dobierać według PN-EN 15312 (ogólnodostępne urządzenia sportowe), nawierzchnie syntetyczne opisuje PN-EN 14877. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak ją wykonać.</h2><p>Stabilny stół, nawierzchnia z dobrym chwytem i woda, która szybko schodzi.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez stół.</b> Stół stoi na nawierzchni i jest przykręcony kotwami do płyty albo fundamentu, zgodnie z instrukcją producenta.</figcaption>{leg(["Siatka sztywna, 14 cm nad blatem, na stałe połączona ze stołem", "Blat wygięty w łuk: 76 cm przy siatce, 56,5 cm na końcach", "Podstawa stołu przykręcona kotwami", "Fundament albo płyta betonowa według instrukcji producenta", "Nawierzchnia: akryl, poliuretan, EPDM albo sztuczna trawa", "Warstwa nośna: beton albo asfaltobeton", "Podbudowa z kruszywa na zagęszczonym gruncie"])}</figure>
<div class="gsp-txt"><div><h3>Stół</h3>{ul(["Stół przeznaczony do pracy na zewnątrz, odporny na deszcz, mróz i UV.", "Przykręcony do fundamentu albo płyty, tak żeby nie dało się go przesunąć ani przewrócić.", "Sztywna siatka na stałe połączona ze stołem.", "Bez ostrych krawędzi i szczelin, w które można włożyć palce."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Piłka odbija się tylko od stołu, więc nawierzchnia ma dawać pewny chwyt i być bezpieczna przy upadku.", "Akryl albo poliuretan na betonie lub asfaltobetonie: równo, łatwe utrzymanie, można malować we wzór.", "EPDM: bardziej miękki przy upadkach.", "Sztuczna trawa: dobra do gry rekreacyjnej.", "Piasek tylko w wersji plażowej, ze stołem do gry na piasku.", "Nie żwir ani kostka z szerokimi fugami: nierówno i ślisko."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Spadek ok. 0,5–1%, bez zastoisk wody, także pod stołem.", "Spływ na trawnik albo odwodnienie liniowe przy krawędzi.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka</h3>{ul(["Strefa gry może mieć kolor albo wzór, który odróżnia ją od otoczenia.", "Linia wokół strefy pomaga trzymać ławki i przechodniów poza polem gry.", "Grafika na nawierzchni jest możliwa: wokół stołu nie ma linii gry, które mogłaby zmylić."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Strefa to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie strefy.</b> Dwa słupy 4–6 m po przeciwnych stronach, oprawy skierowane na stół. Cel to ok. 75 lx i równomierność 0,5, bez oślepiania graczy patrzących na piłkę w górze.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 75 lx, równomierność 0,5 (gra rekreacyjna).", "Dwa słupy 4–6 m po przeciwnych stronach stołu albo oprawa podwieszona nad strefą.", "Sterowanie czasowe: wyłączanie o ustalonej godzinie zmniejsza uciążliwość dla sąsiadów."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki dla czekających na grę, poza strefą gry.", "Kosze na śmieci, stojaki rowerowe i poidełko przy większej strefie.", "Nawierzchnia przy strefie utwardzona i wolne miejsce na udzielenie pierwszej pomocy."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Zieleń wokół strefy, ale bez drzew nad stołem.", "Częściowy cień obok strefy: drzewa przy ławkach.", "Żywopłot od strony ulicy zatrzymuje piłkę i osłania przed wiatrem."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów FITEQ. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 1.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o teqballu i strefach sportu.</p></div><ul class="gfb-next"><li><a href="/boisko-do-teqballa/"><i>Oferta</i><b>Boisko do teqballa</b><span>Strefa 16 × 12 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/pilka-uliczna-panna/"><i>Karta sportu 01</i><b>Piłka uliczna (panna)</b><span>Gra 1 na 1 na małym boisku z bandą.</span></a></li><li><a href="/boisko-wielofunkcyjne/"><i>Oferta</i><b>Boisko wielofunkcyjne</b><span>Koszykówka i siatkówka na jednej nawierzchni.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "teqball.html").write_text(PAGE, encoding="utf-8")

# mini drawing for the tile on /karty-sportow/ (same frame as the other tiles)
TILE = svg("0 0 422 252", "Schemat strefy do teqballa: stół 3 × 1,7 m pośrodku strefy 10 × 8 m",
           f'<rect x="41" y="41" width="250" height="200" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>'
           f'<rect x="46" y="46" width="240" height="190" fill="{GREEN}" rx="3"/>' + table_top(166, 141, 24)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="24" x2="286" y2="24"/><line x1="46" y1="18" x2="46" y2="30"/><line x1="286" y1="18" x2="286" y2="30"/>'
           f'<line x1="320" y1="46" x2="320" y2="236"/><line x1="314" y1="46" x2="326" y2="46"/><line x1="314" y1="236" x2="326" y2="236"/></g>'
           + text(166, 18, "10 × 8 m", 15, 800) + text(330, 146, "8 m", 15, 800, anchor="start"))
(HERE / "teqball-tile.svg").write_text(TILE, encoding="utf-8")
print("teqball.html", len(PAGE))
