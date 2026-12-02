#!/usr/bin/env python3
"""Karta sportu 09: Koszykówka, pełne boisko (2.12.2026).

Same layout as the other cards (cards_common.py). Facts: FIBA Official Basketball Rules (court 28 × 15 m,
three-point line 6,75 m and 0,90 m from the side lines, restricted area 4,90 × 5,80 m, free-throw line 5,80 m from
the end line, centre circle and free-throw circles r 1,80 m, no-charge semicircle r 1,25 m, ring 3,05 m, backboard
1,80 × 1,05 m with the lower edge at 2,90 m and 1,20 m from the end line, 2 m clear around the court) and the Studio
catalogue (basketball-full: pole 28 × 15 m, nawierzchnia 32 × 19 m). The 26 × 14 m school court, distances and
lighting are Gamefields recommendations / common practice and labelled as such.

Output: koszykowka.html (page /karty-sportow/koszykowka/, parent 5531) and koszykowka-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/koszykowka"
URL = "https://www.gamefields.eu/" + SLUG + "/"
RED, RUNR, KEY = "#B24A3B", "#8E3A2F", "#EACB65"


def arc_pts(cx, cy, r, a0, a1, n=40):
    return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


def court(x0, y0, s, L=28.0, W=15.0, run=2.0, lw=2.0, hoops=True):
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f((L+2*run)*s)}" height="{f((W+2*run)*s)}" fill="{RUNR}"/>']
    X, Y = x0 + run * s, y0 + run * s
    st = f'stroke="#fff" stroke-width="{lw}" fill="none"'
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L*s)}" height="{f(W*s)}" fill="{RED}"/>')
    cy = Y + W / 2 * s
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        ex = X if side == 0 else X + L * s
        hx = ex + sg * 1.575 * s
        kx = ex if side == 0 else ex - 5.8 * s
        o.append(f'<rect x="{f(kx)}" y="{f(cy-2.45*s)}" width="{f(5.8*s)}" height="{f(4.9*s)}" fill="{KEY}" fill-opacity=".9" {st}/>')
        ftx = ex + sg * 5.8 * s
        a0, a1 = (-math.pi / 2, math.pi / 2) if side == 0 else (math.pi / 2, 3 * math.pi / 2)
        o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in arc_pts(ftx, cy, 1.8 * s, a0, a1, 24)) + f'" {st}/>')
        o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in arc_pts(hx, cy, 1.25 * s, a0, a1, 16)) + f'" {st}/>')
        side_off = W / 2 - 0.9
        ang = math.asin(side_off / 6.75)
        b0, b1 = (-ang, ang) if side == 0 else (math.pi - ang, math.pi + ang)
        pts = arc_pts(hx, cy, 6.75 * s, b0, b1)
        pts = [(ex, pts[0][1])] + pts + [(ex, pts[-1][1])]
        o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" {st}/>')
        if hoops:
            bx = ex + sg * 1.2 * s
            o.append(f'<line x1="{f(bx)}" y1="{f(cy-0.9*s)}" x2="{f(bx)}" y2="{f(cy+0.9*s)}" stroke="{INK}" stroke-width="{max(3, .14*s)}"/>'
                     f'<circle cx="{f(hx)}" cy="{f(cy)}" r="{f(max(3, .3*s))}" fill="none" stroke="{ORANGE}" stroke-width="2"/>')
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L*s)}" height="{f(W*s)}" {st}/>')
    o.append(f'<line x1="{f(X+L/2*s)}" y1="{f(Y)}" x2="{f(X+L/2*s)}" y2="{f(Y+W*s)}" {st}/><circle cx="{f(X+L/2*s)}" cy="{f(cy)}" r="{f(1.8*s)}" {st}/>')
    return "".join(o)


# ---------- 1. hero ----------
def hero():
    s = 11.5
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.7: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    o = [poly([(-7, -6), (40, -6), (40, 27), (-7, 27)], GRASS),
         poly([(-1.5, -1.5), (33.5, -1.5), (33.5, 20.5), (-1.5, 20.5)], "#C9C1BB"),
         poly([(33.5, 8.5), (40, 8.5), (40, 10.5), (33.5, 10.5)], "#D9D1CB"),
         poly([(0, 0), (32, 0), (32, 19), (0, 19)], RUNR),
         poly([(2, 2), (30, 2), (30, 17), (2, 17)], RED)]
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        ex = 2 if side == 0 else 30
        o.append(poly([(ex, 7.05), (ex + sg * 5.8, 7.05), (ex + sg * 5.8, 11.95), (ex, 11.95)], KEY))
        o.append(pl([(ex, 7.05), (ex + sg * 5.8, 7.05), (ex + sg * 5.8, 11.95), (ex, 11.95)], "#fff"))
        ang = math.asin(6.6 / 6.75)
        a0, a1 = (-ang, ang) if side == 0 else (math.pi - ang, math.pi + ang)
        pts = arc_pts(ex + sg * 1.575, 9.5, 6.75, a0, a1, 24)
        o.append(pl([(ex, pts[0][1])] + pts + [(ex, pts[-1][1])], "#fff"))
    o.append(pl([(2, 2), (30, 2), (30, 17), (2, 17), (2, 2)], "#fff", 2) + pl([(16, 2), (16, 17)], "#fff"))
    o.append(pl([(16 + 1.8 * math.cos(t / 20 * 2 * math.pi), 9.5 + 1.8 * math.sin(t / 20 * 2 * math.pi)) for t in range(21)], "#fff"))
    for side in (0, 1):
        ex = 2 if side == 0 else 30
        sg = 1 if side == 0 else -1
        px = ex - sg * 1.0
        o.append(line((px, 9.5, 0), (px, 9.5, 3.4), INK, 3.2) + line((px, 9.5, 3.4), (ex + sg * 1.2, 9.5, 3.4), INK, 3.2))
        o.append(poly([(ex + sg * 1.2, 8.6, 2.9), (ex + sg * 1.2, 10.4, 2.9), (ex + sg * 1.2, 10.4, 3.95), (ex + sg * 1.2, 8.6, 3.95)], "#fff", f' stroke="{INK}" stroke-width="1.2"'))
        o.append(line((px, 9.5, 0), (px, 9.5, 1.9), ORANGE, 5))
    for xx in (-1.2, 33.2):
        o.append(poly([(xx, 0, 0), (xx, 19, 0), (xx, 19, 4), (xx, 0, 4)], "#fff", ' fill-opacity=".16" stroke="#CFC6D8" stroke-width="1"'))
        for yy in range(0, 20, 3):
            o.append(line((xx, yy, 0), (xx, yy, 4), "#8C7A88", 1.6))
    for (px, py, col) in ((8, 6, PINK), (11, 12, PINK), (20, 8, "#6336F5"), (24, 11, "#6336F5")):
        a, b = P(px, py, 0), P(px, py, 1.8)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="5" stroke-linecap="round"/><circle cx="{b[0]}" cy="{f(float(b[1])-6)}" r="6" fill="{col}"/>')
    for bx in (6, 13, 20):
        o.append(poly([(bx, 21.2, .45), (bx + 3, 21.2, .45), (bx + 3, 21.8, .45), (bx, 21.8, .45)], "#C99A6B"))
    for (lx, ly) in ((-2.5, -2.5), (-2.5, 21.5), (34.5, -2.5), (34.5, 21.5)):
        a, b = P(lx, ly, 0), P(lx, ly, 9)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="2.6"/><rect x="{f(float(b[0])-8)}" y="{f(float(b[1])-3)}" width="16" height="5" rx="2" fill="{INK}"/>')
    for (tx, ty, r) in ((-5, 4, 2.6), (-5, 17, 3.0), (38, -3, 2.6), (38, 22, 2.4), (14, 25, 2.6), (26, 25.5, 2.2)):
        a, b = P(tx, ty, 0), P(tx, ty, 4.5)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-300 -210 760 620", "Ilustracja: pełne boisko do koszykówki 28 × 15 m z dwoma koszami, piłkochwytami, ławkami i oświetleniem", "".join(o))


# ---------- 2. court lines ----------
def game():
    s = 19
    x0, y0 = 36, 20
    X, Y = x0 + 2 * s, y0 + 2 * s
    o = [f'<rect width="680" height="420" fill="#F4EEE8"/>', court(x0, y0, s)]
    pts = [(X + 6.6 * s, Y + 7.5 * s, 1), (X + 5.8 * s, Y + 5.05 * s - 18, 2), (X + 1.575 * s + 1.6 * s, Y + 7.5 * s + 26, 3), (X + 14 * s, Y - 12, 4), (X + 0.9 * s + 22, Y + 0.9 * s + 4, 5)]
    for (x, y, n) in pts:
        o.append(badge(x, y, n))
    o.append(f'<rect x="150" y="{f(y0+19*s+14)}" width="380" height="28" rx="14" fill="#fff"/>' + text(340, y0 + 19 * s + 33, "pole 28 × 15 m · wybieg 2 m · dwa kosze", 13, 800))
    return svg("0 0 680 420", "Linie boiska do koszykówki według FIBA: linia za 3 punkty 6,75 m, pole ograniczone 4,90 × 5,80 m, linia rzutów wolnych, koło środkowe, półkole bez szarży", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="arb9" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzb9" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="680" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="420" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(242, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(12):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 9.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzb9)"/>')
    o.append(f'<line x1="0" y1="{f(80+25*s)}" x2="640" y2="{f(80+25*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="620" width="640" height="60" fill="#9D948E"/><rect x="0" y="648" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 642, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(620-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzb9)"/>')
    zx, zy = 120, 80 + 27 * s
    o.append(f'<rect x="{f(zx-10)}" y="{f(zy-10)}" width="{f(32*s+20)}" height="{f(19*s+20)}" fill="#C9C1BB"/>')
    o.append(court(zx, zy, s, lw=1.3))
    for xx in (zx - 6, zx + 32 * s + 6):
        o.append(f'<line x1="{f(xx)}" y1="{f(zy-6)}" x2="{f(xx)}" y2="{f(zy+19*s+6)}" stroke="{INK}" stroke-width="3" stroke-dasharray="2 3"/>')
    o.append(f'<rect x="{f(zx+32*s+14)}" y="{f(zy+8*s)}" width="{f(640-zx-32*s-14)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+8*s)} V 612" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arb9)"/>')
    for (tx, ty, r) in ((60, 220, 22), (520, 200, 24), (590, 300, 20), (60, 470, 18)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="480" y1="84" x2="480" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arb9)" marker-end="url(#arb9)"/>' + text(490, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="450" y1="84" x2="450" y2="{f(80+25*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arb9)" marker-end="url(#arb9)"/>' + text(440, 80 + 20 * s, "25 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 16 * s, zy - 24, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 25 * s, 3, "#6336F5"))
    o.append(badge(zx - 6, zy - 22, 4, "#C98E6B"))
    o.append(badge(560, zy + 9 * s, 5, MUTED))
    o.append(badge(600, 580, 6, ORANGE))
    return svg("0 0 640 680", "Plan sytuacyjny boiska do koszykówki: min. 10 m od okien i ulicy, zalecane 25 m od okien, piłkochwyty na krótszych bokach, dojście i dojazd służb", "".join(o))


# ---------- 4. court with stands ----------
def zone():
    s = 15
    o = [f'<rect width="760" height="440" fill="{GRASS}"/>', f'<rect x="30" y="30" width="{f(32*s+20)}" height="{f(27*s)}" fill="#C9C1BB"/>', court(40, 40, s, lw=1.6)]
    for r in range(3):
        o.append(f'<rect x="{f(60+0)}" y="{f(40+19*s+14+r*26)}" width="{f(32*s-40)}" height="18" fill="#B8B0AA" stroke="{INK}" stroke-width="1.2"/>')
    o.append(text(40 + 16 * s, 40 + 19 * s + 14 + 3 * 26 + 16, "trybuna albo stopnie dla kibiców", 13, 700, MUTED))
    o.append(dim_h(30, 30 + 32 * s + 20, 18, "ok. 34 m", below=False))
    o.append(dim_v(30 + 32 * s + 40, 30, 30 + 27 * s, "ok. 27 m"))
    return svg("0 0 760 440", "Boisko do koszykówki z trybuną albo stopniami dla kibiców, ok. 34 × 27 m", "".join(o))


# ---------- 5, 6. types ----------
def type_view(L, W, s, ll, lw_):
    return svg(f"0 0 {f((L+4)*s+130)} {f((W+4)*s+70)}", f"Schemat boiska do koszykówki {ll} × {lw_}",
               court(50, 30, s, L=L, W=W, lw=1.4) + dim_h(50, 50 + (L + 4) * s, 30 + (W + 4) * s + 22, ll) + dim_v(50 + (L + 4) * s + 22, 30, 30 + (W + 4) * s, lw_))


# ---------- 7. basket front view ----------
def basket():
    s, g = 80, 370
    cx = 300
    o = [f'<rect x="0" y="{g}" width="760" height="30" fill="{RUNR}"/>']
    o.append(f'<rect x="{f(cx-0.9*s)}" y="{f(g-3.95*s)}" width="{f(1.8*s)}" height="{f(1.05*s)}" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="{f(cx-0.295*s)}" y="{f(g-3.05*s-0.45*s+0.15*s)}" width="{f(0.59*s)}" height="{f(0.45*s)}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<ellipse cx="{cx}" cy="{f(g-3.05*s)}" rx="{f(0.225*s+3)}" ry="7" fill="none" stroke="{ORANGE}" stroke-width="4"/>')
    o.append(f'<path d="M{f(cx-0.225*s)} {f(g-3.05*s)} L {f(cx-0.12*s)} {f(g-2.65*s)} L {f(cx+0.12*s)} {f(g-2.65*s)} L {f(cx+0.225*s)} {f(g-3.05*s)}" fill="none" stroke="#8C7A88" stroke-width="1.5"/>')
    o.append(f'<rect x="{f(cx-0.9*s-90)}" y="{f(g-3.6*s)}" width="12" height="{f(3.6*s)}" fill="{INK}"/><path d="M{f(cx-0.9*s-84)} {f(g-3.45*s)} H {f(cx-0.9*s)}" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<rect x="{f(cx-0.9*s-96)}" y="{f(g-1.9*s)}" width="24" height="{f(1.9*s)}" rx="5" fill="{ORANGE}"/>')
    o.append(dim_h(cx - 0.9 * s, cx + 0.9 * s, g - 3.95 * s - 14, "1,80 m", below=False))
    o.append(dim_v(cx + 0.9 * s + 20, g - 3.95 * s, g - 2.9 * s, "1,05 m"))
    o.append(dim_v(cx + 0.9 * s + 110, g - 2.9 * s, g, "2,90 m"))
    o.append(dim_v(cx + 0.9 * s + 190, g - 3.05 * s, g, "3,05 m (obręcz)"))
    o.append(text(cx - 0.9 * s - 84, g + 22, "słup z osłoną", 12, 800, "#fff"))
    return svg("0 0 760 400", "Kosz od przodu: tablica 1,80 × 1,05 m, dolna krawędź na 2,90 m, obręcz Ø 45 cm na 3,05 m", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grb8" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agb8" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="330" width="900" height="50" fill="url(#grb8)"/>',
         '<rect x="20" y="310" width="860" height="20" fill="url(#agb8)"/>',
         '<rect x="20" y="302" width="860" height="8" fill="#55504D"/>',
         f'<rect x="20" y="300" width="860" height="3" fill="{RED}"/>',
         '<rect x="46" y="302" width="60" height="78" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>',
         f'<rect x="69" y="67.5" width="14" height="232.5" fill="{INK}"/><rect x="63" y="182" width="26" height="118" rx="5" fill="{ORANGE}"/>',
         f'<path d="M76 67.5 L268 67.5 M76 107.8 L268 76.8" stroke="{INK}" stroke-width="6" fill="none"/>',
         f'<rect x="271" y="55" width="8" height="65" fill="#fff" stroke="{INK}" stroke-width="2"/><line x1="279" y1="111" x2="307" y2="111" stroke="{ORANGE}" stroke-width="5"/>',
         '<line x1="200" y1="296" x2="200" y2="304" stroke="#fff" stroke-width="4"/>' + text(200, 322, "linia końcowa", 12, 700, "#fff"),
         f'<line x1="520" y1="288" x2="620" y2="288" stroke="{MUTED}" stroke-width="1.5"/>' + text(570, 280, "spadek 0,5–1%", 12, 800, MUTED)]
    for (x, y, n) in ((76, 30, 1), (130, 350, 2), (180, 52, 3), (300, 36, 4), (720, 292, 5), (760, 306, 6), (800, 320, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój przez kosz: słup z osłoną za linią końcową na fundamencie, ramię, tablica 1,2 m od linii końcowej, nawierzchnia akrylowa na asfaltobetonie i podbudowie", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="cone9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%110+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="60" y="258" width="780" height="6" fill="{RED}"/>')
    for px in (60, 320, 580, 840):
        dirn = 1 if px < 450 else -1
        o.append(f'<polygon points="{px},44 {px+dirn*30},258 {px+dirn*260},258" fill="url(#cone9)" opacity=".8"/>')
        o.append(f'<rect x="{px-3}" y="40" width="6" height="220" fill="#8C7A88"/><rect x="{px-10}" y="36" width="20" height="9" rx="2" fill="#FFE57A"/>')
    for bx, d in ((100, 1), (800, -1)):
        o.append(f'<rect x="{bx-3}" y="150" width="6" height="110" fill="{INK}"/><path d="M{bx} 156 H {bx+d*40}" stroke="{INK}" stroke-width="5"/><rect x="{bx+d*40-3}" y="140" width="6" height="34" fill="#fff"/>')
    o.append(f'<rect x="{f(450-45)}" y="222" width="90" height="22" rx="11" fill="{LIME}"/>' + text(450, 237, "ok. 75 lx", 12, 800))
    o.append(text(60, 28, "8–10 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie boiska do koszykówki: cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków, ok. 75 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Pole gry według FIBA ma 28 × 15 m, a z wybiegiem 2 m wokół nawierzchnia ma 32 × 19 m, czyli ok. 610 m². Z ławkami i dojściem trzeba ok. 700 m². Mniejsze boisko szkolne 26 × 14 m z wybiegami zajmuje ok. 540 m²."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Odbijanie piłki i uderzenia w tablicę niosą się daleko, dlatego zalecamy min. 25 m od okien mieszkań."),
    ("Pełne boisko czy 3×3?", "Pełne boisko 28 × 15 m pozwala grać pięciu na pięciu, prowadzić treningi i mecze ligowe, a na każdej połowie także 3 na 3. Boisko 3×3 ma 15 × 11 m i mieści się tam, gdzie pełne się nie zmieści."),
    ("Jaka nawierzchnia jest najlepsza?", "Na zewnątrz najczęściej nawierzchnia akrylowa na asfaltobetonie lub betonie: piłka odbija się równo, a nawierzchnię łatwo utrzymać. Poliuretan jest bardziej miękki dla stawów. Sztuczna trawa, kostka i żwir się nie nadają."),
    ("Czy kosze muszą mieć fundament?", "Tak. Kosze stałe stoją na słupach z wysięgiem, zakotwionych w fundamentach według obliczeń producenta. Słup stoi za linią końcową i ma miękką osłonę."),
    ("Czy jest norma dla takiego boiska?", "Wymiary i linie opisują przepisy FIBA. Kosze dobiera się według PN-EN 1270, urządzenia ogólnodostępne według PN-EN 15312, nawierzchnie według PN-EN 14877, a oświetlenie według PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Młodzież, dorośli, drużyny", "Mecze 5 na 5, treningi klubów i szkół, a na połowach gra 3 na 3."),
        ("Próg wejścia", 2, "Niski", "Wystarczy piłka. Rzucać do kosza można samemu, mecz wymaga drużyn."),
        ("Infrastruktura", 4, "Nawierzchnia, dwa kosze, linie", "Duża twarda nawierzchnia, dwa kosze na fundamentach i piłkochwyty."),
        ("Sezon", None, "Większość roku", "Gra przy suchej pogodzie. Nawierzchnia akrylowa szybko schnie."),
        ("Hałas", 4, "Średni", "Odbijanie piłki, uderzenia w tablicę i głosy drużyn niosą się daleko, zwłaszcza wieczorem."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy koszy i mocowań, wymiana siatek, odnawianie linii co kilka lat."),
        ("Krajobraz", 3, "Obiekt widoczny", "Duża płaska powierzchnia, wysokie są kosze, piłkochwyty i słupy oświetlenia."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 610 m² nieprzepuszczalnej nawierzchni. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 5, "Wysoka", "Lekcje WF, kluby, ligi amatorskie, turnieje i gra „kto wygrywa, zostaje”.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Koszykówka", "item": URL}]},
    {"@type": "Article", "headline": "Koszykówka — karta sportu: pełne boisko, wymiary FIBA, kosze, lokalizacja",
     "description": "Karta sportu: koszykówka na pełnym boisku. Pole 28 × 15 m, nawierzchnia 32 × 19 m, linie FIBA, wymiary kosza i tablicy, potrzebny teren, odległości od okien, nawierzchnia, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Koszykówka"}, "dateModified": "2026-12-02"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Koszykówka</p>
<p class="gsp-badge"><b>09</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Koszykówka.</h1>
<div class="gsp-herogrid"><div><p class="lead">Pełne boisko z dwoma koszami do gry pięciu na pięciu. To boisko dla szkół, klubów i lig amatorskich: mecze, treningi i lekcje WF, a na każdej połowie także szybka gra 3 na 3. Wymiary i linie według przepisów FIBA.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>5 na 5<small>na połowach także 3 na 3</small></dd></div><div><dt>Boisko</dt><dd>28 × 15 m<small>wymiar FIBA, dwa kosze</small></dd></div><div><dt>Kosz</dt><dd>3,05 m<small>tablica 1,80 × 1,05 m</small></dd></div><div><dt>Teren</dt><dd>od 700 m²<small>nawierzchnia 32 × 19 m</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Dwie drużyny po pięciu zawodników grają na dwa kosze. Rzut z gry wewnątrz linii 6,75 m daje 2 punkty, zza niej 3 punkty, a rzut wolny 1 punkt. Piłkę kozłuje się i podaje, nie wolno z nią biegać. Mecz według FIBA trwa cztery kwarty po 10 minut. Na boiskach rekreacyjnych gra się zwykle do ustalonej liczby punktów, często na jeden kosz.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Linie boiska.</b> Linia za 3 punkty 6,75 m od środka kosza (1), pole ograniczone 4,90 × 5,80 m z linią rzutów wolnych (2), półkole bez szarży 1,25 m pod koszem (3), linia środkowa z kołem (4) i narożniki, gdzie linia za 3 punkty biegnie 0,90 m od linii bocznej (5).</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Boisko FIBA</b> ma pole 28 × 15 m i nawierzchnię 32 × 19 m z wybiegiem 2 m. <b>Boisko szkolne</b> bywa mniejsze, np. 26 × 14 m: wystarcza do lekcji i gry rekreacyjnej, ale nowe boiska warto budować w wymiarze FIBA. Gdy chce się grać też w siatkówkę, zobacz kartę boiska wielofunkcyjnego.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest boisko, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie je zbudować.</h2><p>Boisko jest duże i głośne w czasie gry, dlatego najlepiej sprawdza się przy szkołach i w strefach sportu, z dala od okien.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Boisko stoi poza pasami 10 m od okien i ulicy, a ze względu na odbijanie piłki najlepiej 25 m od okien mieszkań. Na krótszych bokach, za koszami, są piłkochwyty. Prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Boisko 28 × 15 m, nawierzchnia z wybiegami 32 × 19 m", "Strefa bez boiska: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 25 m od okien mieszkań", "Piłkochwyty za koszami, od strony ulicy i budynków", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["tereny szkół: lekcje WF, treningi i zajęcia po lekcjach", "ośrodki sportu i kompleksy sportowe", "parki, z wyjątkiem parków historycznych, i duże skwery", "osiedla z dużą przestrzenią wspólną, z dala od okien", "strefy sportu razem z boiskiem 3×3, street workoutem albo skateparkiem", "miejsce po starym boisku asfaltowym albo betonowym: można je odnowić"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca tuż pod oknami mieszkań, szpitali i domów opieki", "parki historyczne, polany parkowe i osie widokowe", "miejsca, z których piłka może wypaść na ulicę, parking lub drogę rowerową, jeśli nie ma piłkochwytów", "miejsca pod koronami drzew: liście i owoce brudzą nawierzchnię i robią ją śliską"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują boisko z najbliższym otoczeniem.</p></div>
<dl class="gsp-area"><div><dt>Boisko szkolne</dt><dd>540 m²<small>26 × 14 m z wybiegami 30 × 18 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:59%"></i></div></div><div><dt>Boisko FIBA</dt><dd>700 m²<small>32 × 19 m z ławkami i dojściem</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:76%"></i></div></div><div><dt>Boisko z trybuną</dt><dd>920 m²<small>ok. 34 × 27 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Boisko z miejscem dla kibiców, ok. 34 × 27 m.</b> Wzdłuż dłuższego boku są stopnie albo niska trybuna: przy szkole i klubie przydają się na mecze i turnieje.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś boiska najlepiej z północy na południe, żeby niskie słońce nie świeciło w oczy rzucającym", "drzewa na tyle daleko, żeby korzenie nie podnosiły nawierzchni", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 25 m od okien mieszkań", "wybieg min. 2 m wokół linii boiska (FIBA)", "piłkochwyty ok. 4–6 m za koszami od strony ulic, parkingów i budynków", "przy szkole osobne wejście dla mieszkańców po lekcjach"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Boisko jest płaskie, ale duże: kosze, piłkochwyty i oświetlenie są widoczne z daleka.", "Jeśli boisko leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do boiska musi dojechać pogotowie i inne służby.", "Obok pełnego boiska dobrze sprawdza się boisko 3×3: młodsi i mniejsze grupy grają obok."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Nawierzchnia boiska nie przepuszcza wody, więc woda musi spłynąć. Wystarcza spadek poprzeczny ok. 0,5–1% w stronę trawnika albo odwodnienia liniowego. Przy ok. 610 m² nawierzchni wody jest dużo: przed projektem trzeba ocenić grunt i zaplanować, gdzie trafi. Asfaltobeton i beton potrzebują nośnej podbudowy.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry boiska.</h2><p>Wymiary i linie według przepisów FIBA. Wielkość boiska zależy od tego, kto i jak będzie grać.</p></div>
<div class="gsp-types"><article><figure>{type_view(28, 15, 13, "32 m", "19 m")}</figure><div class="tx"><p class="k">Typ I</p><h3>Boisko FIBA</h3><p class="sub">szkoła, klub, ośrodek sportu</p><dl><div><dt>Pole gry</dt><dd>28 × 15 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>32 × 19 m</dd></div><div><dt>Linia za 3 punkty</dt><dd>6,75 m, w narożnikach 0,90 m od linii bocznej</dd></div><div><dt>Pole ograniczone</dt><dd>4,90 × 5,80 m</dd></div><div><dt>Źródło</dt><dd>FIBA, Studio Gamefields</dd></div></dl></div></article><article><figure>{type_view(26, 14, 14, "30 m", "18 m")}</figure><div class="tx"><p class="k">Typ II</p><h3>Boisko szkolne</h3><p class="sub">mniejsza szkoła, osiedle</p><dl><div><dt>Pole gry</dt><dd>26 × 14 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>30 × 18 m</dd></div><div><dt>Linie</dt><dd>jak FIBA, krótsze narożniki</dd></div><div><dt>Kiedy</dt><dd>gdy miejsca brakuje na 32 × 19 m</dd></div><div><dt>Źródło</dt><dd>praktyka szkolna, zalecenie Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{basket()}<figcaption><b>Kosz od przodu.</b> Tablica 1,80 × 1,05 m z dolną krawędzią na 2,90 m, obręcz Ø 45 cm na 3,05 m. Tablica stoi 1,20 m od linii końcowej, a słup za linią, z miękką osłoną.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary i linie boiska opisują przepisy FIBA. Kosze dobiera się według PN-EN 1270 (wyposażenie do koszykówki), urządzenia ogólnodostępne według PN-EN 15312. Nawierzchnie syntetyczne opisuje PN-EN 14877, oświetlenie obiektów sportowych PN-EN 12193. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak je wykonać.</h2><p>Trwałe kosze, równa nawierzchnia i woda, która szybko schodzi.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez kosz.</b> Słup stoi za linią końcową na własnym fundamencie, a ramię wysuwa tablicę 1,20 m nad boisko.</figcaption>{leg(["Słup za linią końcową, z miękką osłoną do wysokości ok. 2 m", "Fundament betonowy według obliczeń producenta (wysięg i wiatr)", "Ramię o wysięgu, dzięki któremu słup stoi poza boiskiem", "Tablica 1,80 × 1,05 m, 1,20 m od linii końcowej; obręcz na 3,05 m, najlepiej uchylna", "Nawierzchnia akrylowa z liniami", "Warstwa nośna: asfaltobeton albo beton", "Podbudowa z kruszywa na zagęszczonym gruncie"])}</figure>
<div class="gsp-txt"><div><h3>Kosze</h3>{ul(["Słupy stalowe ocynkowane na fundamentach, poza boiskiem.", "Ramię z wysięgiem tak, żeby tablica była 1,20 m od linii końcowej.", "Miękka osłona słupa do wysokości ok. 2 m.", "Tablice z HPL, poliwęglanu lub stali, obręcze uchylne, siatki łańcuchowe albo z mocnej liny."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Akryl na asfaltobetonie lub betonie: równe odbicie piłki i łatwe utrzymanie.", "Poliuretan: bardziej miękki dla stawów, droższy.", "Stare boisko z asfaltu lub betonu często można odnowić zamiast budować od nowa.", "Nie sztuczna trawa, kostka ani żwir: piłka odbija się nierówno."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Spadek poprzeczny ok. 0,5–1%, bez zastoisk wody.", "Odwodnienie liniowe przy krawędzi albo spływ na trawnik lub do zbiornika.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka i linie</h3>{ul(["Pole gry, pola ograniczone i wybiegi w różnych kolorach, żeby strefy były czytelne.", "Linie białe, 5 cm.", "Grafika na nawierzchni jest możliwa, np. we wzorze Gamefields, jeśli nie myli linii gry.", "Kosze i piłkochwyty w kolorze spójnym z małą architekturą miejsca."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Boisko to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie boiska.</b> Cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków, oprawy skierowane na boisko. Cel to ok. 75 lx i równomierność 0,5 dla gry rekreacyjnej, bez oślepiania graczy patrzących na kosz.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 75 lx, równomierność 0,5 (gra rekreacyjna, PN-EN 12193). Na mecze ligowe więcej.", "Słupy 8–10 m wzdłuż dłuższych boków, nie za koszami.", "Sterowanie czasowe: wyłączanie o ustalonej godzinie zmniejsza uciążliwość dla sąsiadów."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki dla zawodników wzdłuż dłuższego boku, poza wybiegiem.", "Poidełko, kosze na śmieci, stojaki rowerowe.", "Nawierzchnia przy boisku utwardzona i wolne miejsce na udzielenie pierwszej pomocy."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Zieleń wokół boiska, ale bez drzew nad nawierzchnią.", "Pas drzew i krzewów od strony zabudowy osłania przed wiatrem i nieco tłumi dźwięk.", "Trawnik albo ogród deszczowy przy krawędzi może przyjmować wodę spływającą z boiska."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów FIBA. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 2.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o boiskach do koszykówki.</p></div><ul class="gfb-next"><li><a href="/boisko-do-koszykowki/"><i>Oferta</i><b>Boisko do koszykówki</b><span>32 × 19 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/koszykowka-3x3/"><i>Karta sportu 03</i><b>Koszykówka 3×3</b><span>Boisko 15 × 11 m na jeden kosz.</span></a></li><li><a href="/karty-sportow/boisko-wielofunkcyjne/"><i>Karta sportu 06</i><b>Boisko wielofunkcyjne</b><span>Koszykówka i siatkówka na jednej nawierzchni.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "koszykowka.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat boiska do koszykówki: 28 × 15 m, nawierzchnia 32 × 19 m",
           f'<rect x="41" y="41" width="{f(32*7.5+10)}" height="{f(19*7.5+10)}" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>' + court(46, 46, 7.5, lw=1.3)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="24" x2="{f(46+32*7.5)}" y2="24"/><line x1="46" y1="18" x2="46" y2="30"/><line x1="{f(46+32*7.5)}" y1="18" x2="{f(46+32*7.5)}" y2="30"/>'
           f'<line x1="320" y1="46" x2="320" y2="{f(46+19*7.5)}"/><line x1="314" y1="46" x2="326" y2="46"/><line x1="314" y1="{f(46+19*7.5)}" x2="326" y2="{f(46+19*7.5)}"/></g>'
           + text(46 + 16 * 7.5, 18, "32 × 19 m", 15, 800) + text(330, 46 + 9.5 * 7.5 + 5, "19 m", 15, 800, anchor="start"))
(HERE / "koszykowka-tile.svg").write_text(TILE, encoding="utf-8")
print("koszykowka.html", len(PAGE))
