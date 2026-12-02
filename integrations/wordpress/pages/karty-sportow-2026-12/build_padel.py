#!/usr/bin/env python3
"""Karta sportu 10: Padel (2.12.2026).

Same layout as the other cards (cards_common.py). Facts: FIP Rules of Padel and LTA padel court guidance (court
20 × 10 m measured inside the walls, net 0,88 m in the middle and 0,92 m at the posts, service lines 6,95 m from the
net, end walls 4 m high: 3 m glass or solid + 1 m mesh, side walls glass at the corners and mesh in the middle, free
height indoors min. 6 m, 8 m suggested for new courts) and the Studio catalogue (padel: 20 × 10 m, sztuczna trawa).
Footprint with access, distances and lighting are Gamefields recommendations and labelled as such.

Output: padel.html (page /karty-sportow/padel/, parent 5531) and padel-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/padel"
URL = "https://www.gamefields.eu/" + SLUG + "/"
BLUEP, TEAL, GLASS = "#315F71", "#4E8F87", "#BFE3EE"


def court(x0, y0, s, lw=2.0, walls=True):
    """Top view of the court 20 × 10 m (x along the length), walls drawn as a frame."""
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(20*s)}" height="{f(10*s)}" fill="{BLUEP}"/>']
    st = f'stroke="#fff" stroke-width="{lw}" fill="none"'
    mid = x0 + 10 * s
    for xx in (mid - 6.95 * s, mid + 6.95 * s):
        o.append(f'<line x1="{f(xx)}" y1="{f(y0)}" x2="{f(xx)}" y2="{f(y0+10*s)}" {st}/>')
    o.append(f'<line x1="{f(mid-6.95*s)}" y1="{f(y0+5*s)}" x2="{f(mid+6.95*s)}" y2="{f(y0+5*s)}" {st}/>')
    o.append(f'<line x1="{f(mid)}" y1="{f(y0-0.2*s)}" x2="{f(mid)}" y2="{f(y0+10.2*s)}" stroke="{INK}" stroke-width="{max(2.5, lw*1.6)}"/>')
    if walls:
        g = f'stroke="{GLASS}" stroke-width="{max(4, .25*s)}" fill="none"'
        m = f'stroke="#8C7A88" stroke-width="{max(2, .1*s)}" stroke-dasharray="{max(3,.3*s)} {max(2,.2*s)}" fill="none"'
        for ex in (x0, x0 + 20 * s):
            o.append(f'<line x1="{f(ex)}" y1="{f(y0)}" x2="{f(ex)}" y2="{f(y0+10*s)}" {g}/>')
        for yy in (y0, y0 + 10 * s):
            o.append(f'<line x1="{f(x0)}" y1="{f(yy)}" x2="{f(x0+4*s)}" y2="{f(yy)}" {g}/><line x1="{f(x0+16*s)}" y1="{f(yy)}" x2="{f(x0+20*s)}" y2="{f(yy)}" {g}/>')
            o.append(f'<line x1="{f(x0+4*s)}" y1="{f(yy)}" x2="{f(x0+8.6*s)}" y2="{f(yy)}" {m}/><line x1="{f(x0+11.4*s)}" y1="{f(yy)}" x2="{f(x0+16*s)}" y2="{f(yy)}" {m}/>')
    return "".join(o)


# ---------- 1. hero ----------
def hero():
    s = 21.0
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.8: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    o = [poly([(-5, -5), (26, -5), (26, 16), (-5, 16)], GRASS),
         poly([(-1.5, -1.5), (21.5, -1.5), (21.5, 11.5), (-1.5, 11.5)], "#C9C1BB"),
         poly([(21.5, 4.2), (26, 4.2), (26, 5.8), (21.5, 5.8)], "#D9D1CB"),
         poly([(0, 0), (20, 0), (20, 10), (0, 10)], BLUEP),
         pl([(3.05, 0), (3.05, 10)], "#fff"), pl([(16.95, 0), (16.95, 10)], "#fff"), pl([(3.05, 5), (16.95, 5)], "#fff")]
    o.append(poly([(10, -.2, 0), (10, 10.2, 0), (10, 10.2, .92), (10, 5, .88), (10, -.2, .92)], "#fff", f' fill-opacity=".5" stroke="{INK}" stroke-width="1"'))

    def wall(a, b, h, kind):
        fill = GLASS if kind == "g" else "#fff"
        op = ".38" if kind == "g" else ".1"
        out = poly([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], h), (a[0], a[1], h)], fill, f' fill-opacity="{op}" stroke="{INK if kind == "g" else "#8C7A88"}" stroke-width="1"')
        if kind == "m":
            n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 1.0))
            for k in range(n + 1):
                x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
                out += line((x, y, 0), (x, y, h), "#8C7A88", 1.1)
        return out
    back = [((0, 0), (0, 10), 3, "g"), ((0, 0), (0, 10), 4, "m"), ((0, 0), (2, 0), 3, "g"), ((2, 0), (4, 0), 2, "g"), ((4, 0), (16, 0), 3, "m"), ((16, 0), (18, 0), 2, "g"), ((18, 0), (20, 0), 3, "g")]
    front = [((20, 0), (20, 10), 3, "g"), ((0, 10), (2, 10), 3, "g"), ((2, 10), (4, 10), 2, "g"), ((4, 10), (8.6, 10), 3, "m"), ((11.4, 10), (16, 10), 3, "m"), ((16, 10), (18, 10), 2, "g"), ((18, 10), (20, 10), 3, "g")]
    for a, b, h, k in back:
        o.append(wall(a, b, h, k))
    for (px, py, col) in ((5, 3, PINK), (6.5, 7.2, PINK), (14, 2.5, "#6336F5"), (15.5, 7, "#6336F5")):
        a, b = P(px, py, 0), P(px, py, 1.7)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="5" stroke-linecap="round"/><circle cx="{b[0]}" cy="{f(float(b[1])-6)}" r="6" fill="{col}"/>')
    bx, by = P(11.5, 4, 1.7)
    o.append(f'<circle cx="{bx}" cy="{by}" r="4" fill="#E8F55A" stroke="{INK}" stroke-width="1.2"/>')
    for a, b, h, k in front:
        o.append(wall(a, b, h, k))
    for (lx, ly) in ((0, 0), (0, 10), (20, 0), (20, 10)):
        o.append(line((lx, ly, 0), (lx, ly, 6), INK, 2.6))
        a = P(lx, ly, 6)
        o.append(f'<rect x="{f(float(a[0])-8)}" y="{f(float(a[1])-3)}" width="16" height="5" rx="2" fill="{INK}"/>')
    for bx0 in (5, 12):
        o.append(poly([(bx0, 12.6, .45), (bx0 + 3, 12.6, .45), (bx0 + 3, 13.1, .45), (bx0, 13.1, .45)], "#C99A6B"))
    for (tx, ty, r) in ((-3.5, 2, 1.4), (-3, 13, 1.6), (24, -3, 1.5), (24.5, 13, 1.3), (10, 15, 1.4)):
        a, b = P(tx, ty, 0), P(tx, ty, 2.6)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-300 -230 760 620", "Ilustracja: kort do padla 20 × 10 m ze szklanymi ścianami tylnymi, siatką na bokach, ławkami i oświetleniem na konstrukcji", "".join(o))


# ---------- 2. the game ----------
def game():
    s = 30
    x0, y0 = 40, 40
    o = [f'<rect width="{f(20*s+80)}" height="{f(10*s+110)}" fill="#F4EEE8"/>', court(x0, y0, s)]
    mid = x0 + 10 * s
    sx, sy = x0 + 1.6 * s, y0 + 7.6 * s
    o.append(f'<path d="M{f(sx)} {f(sy)} Q {f(mid)} {f(y0+1*s)} {f(mid+5.5*s)} {f(y0+2.4*s)}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 6"/>')
    o.append(f'<path d="M{f(mid+5.5*s)} {f(y0+2.4*s)} L {f(x0+20*s)} {f(y0+1.2*s)} L {f(x0+17.6*s)} {f(y0+0.9*s)}" fill="none" stroke="{LIME}" stroke-width="2.5"/>')
    o.append(f'<circle cx="{f(mid+5.5*s)}" cy="{f(y0+2.4*s)}" r="6" fill="#E8F55A" stroke="{INK}" stroke-width="1.5"/>')
    for (px, py, col, n) in ((sx, sy, PINK, "A"), (x0 + 6.5 * s, y0 + 2.6 * s, PINK, "A"), (x0 + 17.6 * s, y0 + 0.9 * s, "#6336F5", "B"), (x0 + 14 * s, y0 + 7.4 * s, "#6336F5", "B")):
        o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="14" fill="{col}" stroke="#fff" stroke-width="3"/>' + text(px, py + 5, n, 13, 800, "#fff"))
    o.append(badge(sx, sy + 30, 1, PINK))
    o.append(badge(mid + 5.5 * s, y0 + 2.4 * s + 28, 2))
    o.append(badge(x0 + 20 * s + 18, y0 + 1.2 * s, 3))
    o.append(f'<rect x="{f(mid-200)}" y="{f(y0+10*s+30)}" width="400" height="28" rx="14" fill="#fff"/>' + text(mid, y0 + 10 * s + 49, "najpierw podłoga, potem ściana · gra 2 na 2", 13, 800))
    return svg(f"0 0 {f(20*s+80)} {f(10*s+110)}", "Jak wygląda gra w padla: serwis od dołu po skosie, piłka odbija się od podłogi, a potem może odbić się od ściany", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="arpd" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzpd" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="620" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="352" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(208, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(10):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 9.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzpd)"/>')
    o.append(f'<line x1="0" y1="{f(80+30*s)}" x2="640" y2="{f(80+30*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    for k in range(9):
        o.append(f'<circle cx="{40+k*70}" cy="{f(80+20*s)}" r="18" fill="#4F8A5B"/><circle cx="{34+k*70}" cy="{f(80+20*s-6)}" r="9" fill="#6AA672"/>')
    o.append(f'<rect x="0" y="560" width="640" height="60" fill="#9D948E"/><rect x="0" y="588" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 582, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(560-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzpd)"/>')
    zx, zy = 200, 80 + 31.5 * s
    o.append(f'<rect x="{f(zx-1.5*s)}" y="{f(zy-1.5*s)}" width="{f(23*s)}" height="{f(13*s)}" fill="#C9C1BB"/>')
    o.append(court(zx, zy, s, lw=1.2))
    o.append(f'<rect x="{f(zx+21.5*s)}" y="{f(zy+4.1*s)}" width="{f(640-zx-21.5*s)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+4.1*s)} V 552" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arpd)"/>')
    o.append(f'<line x1="500" y1="84" x2="500" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arpd)" marker-end="url(#arpd)"/>' + text(510, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="460" y1="84" x2="460" y2="{f(80+30*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arpd)" marker-end="url(#arpd)"/>' + text(450, 80 + 26 * s, "30 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 10 * s, zy - 28, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 30 * s - 16, 3, "#6336F5"))
    o.append(badge(600, 80 + 20 * s, 4, "#4F8A5B"))
    o.append(badge(560, zy + 5 * s - 18, 5, MUTED))
    o.append(badge(600, 525, 6, ORANGE))
    return svg("0 0 640 620", "Plan sytuacyjny kortu do padla: min. 10 m od okien i ulicy, zalecane 30 m od okien, pas zieleni, dojście i dojazd służb", "".join(o))


# ---------- 4. two courts ----------
def zone():
    s = 15
    o = [f'<rect width="760" height="440" fill="{GRASS}"/>', f'<rect x="30" y="30" width="{f(23*s)}" height="{f(24*s)}" fill="#C9C1BB"/>']
    for j in range(2):
        o.append(court(30 + 1.5 * s, 30 + 1.5 * s + j * 11.5 * s, s, lw=1.5))
    o.append(f'<rect x="{f(30+23*s+16)}" y="30" width="60" height="{f(24*s)}" fill="#D9D1CB"/>')
    for k in range(4):
        o.append(f'<rect x="{f(30+23*s+40)}" y="{f(50+k*85)}" width="12" height="60" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(text(30 + 23 * s + 46, 22, "ławki i wejście", 12, 800, MUTED))
    o.append(dim_h(30, 30 + 23 * s, 30 + 24 * s + 20, "ok. 23 m"))
    o.append(dim_v(30 + 23 * s + 110, 30, 30 + 24 * s, "ok. 24 m"))
    return svg("0 0 760 440", "Dwa korty do padla obok siebie, ok. 23 × 24 m, z przejściem i ławkami", "".join(o))


# ---------- 5, 6. types ----------
def type_view(s, roof=False):
    x0, y0 = 50, 40
    o = [f'<rect x="{f(x0-1.5*s)}" y="{f(y0-1.5*s)}" width="{f(23*s)}" height="{f(13*s)}" fill="#C9C1BB"/>', court(x0, y0, s, lw=1.5)]
    if roof:
        o.append(f'<rect x="{f(x0-1.5*s)}" y="{f(y0-1.5*s)}" width="{f(23*s)}" height="{f(13*s)}" fill="#47132D" fill-opacity=".08" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>')
        o.append(text(x0 + 10 * s, y0 - 1.5 * s - 8, "obrys zadaszenia", 12, 800, MUTED))
    o += [dim_h(x0, x0 + 20 * s, y0 + 11.5 * s + 18, "20 m"), dim_v(x0 + 21.5 * s + 18, y0, y0 + 10 * s, "10 m")]
    return svg(f"0 0 {f(23*s+140)} {f(13*s+90)}", "Schemat kortu do padla 20 × 10 m" + (" pod zadaszeniem" if roof else ""), "".join(o))


# ---------- 7. walls and net (side elevation) ----------
def walls():
    s, g = 34, 250
    x0 = 110
    o = [f'<rect x="0" y="{g}" width="940" height="30" fill="#C9C1BB"/><rect x="{x0}" y="{g}" width="{f(20*s)}" height="5" fill="{BLUEP}"/>']
    seg = [(0, 2, 3, "g"), (2, 4, 2, "g"), (4, 16, 3, "m"), (16, 18, 2, "g"), (18, 20, 3, "g")]
    for a, b, h, k in seg:
        if k == "g":
            o.append(f'<rect x="{f(x0+a*s)}" y="{f(g-h*s)}" width="{f((b-a)*s)}" height="{f(h*s)}" fill="{GLASS}" fill-opacity=".6" stroke="{INK}" stroke-width="1.5"/>')
        else:
            o.append(f'<rect x="{f(x0+a*s)}" y="{f(g-h*s)}" width="{f((b-a)*s)}" height="{f(h*s)}" fill="url(#mesh10)" stroke="#8C7A88" stroke-width="1.5"/>')
    for a in (0, 18):
        o.append(f'<rect x="{f(x0+a*s)}" y="{f(g-4*s)}" width="{f(2*s)}" height="{f(1*s)}" fill="url(#mesh10)" stroke="#8C7A88" stroke-width="1.5"/>')
    o.insert(0, '<defs><pattern id="mesh10" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#fff" fill-opacity=".4"/><path d="M0 0L8 8M8 0L0 8" stroke="#8C7A88" stroke-width=".8"/></pattern></defs>')
    mid = x0 + 10 * s
    o.append(f'<rect x="{f(mid-3)}" y="{f(g-0.92*s)}" width="6" height="{f(0.92*s)}" fill="{INK}"/>')
    o.append(f'<path d="M{f(x0+8.6*s)} {f(g-0.92*s)} H {f(x0+11.4*s)}" stroke="{INK}" stroke-width="3"/>')
    o.append(dim_v(x0 - 14, g - 4 * s, g, "4 m", right=False))
    o.append(dim_v(x0 + 20 * s + 22, g - 3 * s, g, "3 m szkła"))
    o.append(dim_v(x0 + 10 * s + 20, g - 0.92 * s, g, "0,92 m siatka"))
    o.append(dim_h(x0, x0 + 20 * s, g + 44, "20 m"))
    o.append(text(x0 + 10 * s, g - 3 * s - 10, "siatka metalowa ok. 3 m", 13, 800, MUTED))
    return svg("0 0 940 320", "Ściany kortu do padla z boku: ściany tylne 4 m (3 m szkła i 1 m siatki), boki szklane przy narożnikach i z siatki pośrodku, siatka do gry 0,92 m przy słupkach", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grpd" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agpd" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grpd)"/>',
         '<rect x="20" y="276" width="860" height="24" fill="url(#agpd)"/>',
         '<rect x="140" y="262" width="740" height="14" fill="#9D948E"/>',
         f'<rect x="140" y="256" width="740" height="6" fill="{TEAL}"/>']
    for k in range(60):
        o.append(f'<line x1="{142+k*12.3:.1f}" y1="256" x2="{145+k*12.3:.1f}" y2="250" stroke="{TEAL}" stroke-width="1.5"/>')
    o.append('<rect x="100" y="250" width="50" height="100" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="118" y="40" width="12" height="212" fill="{INK}"/><rect x="130" y="110" width="12" height="142" fill="{GLASS}" fill-opacity=".8" stroke="{INK}" stroke-width="1.2"/>')
    o.append('<rect x="20" y="262" width="80" height="8" fill="#D9D1CB"/><rect x="40" y="270" width="30" height="20" fill="#55504D"/>')
    o.append(f'<line x1="600" y1="240" x2="700" y2="240" stroke="{MUTED}" stroke-width="1.5"/>' + text(650, 232, "spadek ok. 1%", 12, 800, MUTED))
    for (x, y, n) in ((124, 22, 1), (165, 150, 2), (125, 368, 3), (400, 238, 4), (400, 269, 5), (400, 290, 6), (55, 248, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój przez krawędź kortu do padla: słup i szyba na fundamencie, sztuczna trawa z piaskiem na płycie, podbudowa, odwodnienie za kortem", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="conepd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%90+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="150" y="258" width="600" height="6" fill="{BLUEP}"/>')
    for (px, dirn) in ((150, 1), (750, -1)):
        o.append(f'<polygon points="{px+dirn*16},100 {450-dirn*100},258 {450+dirn*300},258" fill="url(#conepd)"/>')
        o.append(f'<rect x="{px-3}" y="96" width="6" height="164" fill="#8C7A88"/><rect x="{px-14 if dirn>0 else px-6}" y="92" width="20" height="9" rx="2" fill="#FFE57A"/>')
        o.append(f'<rect x="{px}" y="{258-3*30}" width="{dirn*60}" height="{3*30}" fill="{GLASS}" fill-opacity=".25" stroke="#BFE3EE" stroke-width="1"/>' if dirn > 0 else f'<rect x="{px-60}" y="{258-3*30}" width="60" height="{3*30}" fill="{GLASS}" fill-opacity=".25" stroke="#BFE3EE" stroke-width="1"/>')
    o.append(f'<rect x="447" y="{f(258-0.92*30)}" width="6" height="{f(0.92*30)}" fill="#fff"/>')
    o.append(f'<rect x="{f(450-50)}" y="200" width="100" height="22" rx="11" fill="{LIME}"/>' + text(450, 215, "ok. 300 lx", 12, 800))
    o.append(text(150, 82, "ok. 6 m", 13, 800, "#fff") + text(750, 82, "ok. 6 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie kortu do padla: oprawy na słupach konstrukcji ok. 6 m, ok. 300 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Kort ma 20 × 10 m wewnątrz ścian. Z konstrukcją i przejściem wokół potrzeba ok. 23 × 13 m, czyli ok. 300 m². Dwa korty obok siebie z przejściem i ławkami zajmują ok. 23 × 24 m, ok. 550 m²."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Uderzenia piłki o szkło i siatkę są głośne i powtarzalne, a ściany odbijają dźwięk. Zalecamy min. 30 m od okien mieszkań i pas zieleni. Zadaszenie albo hala zmniejszają uciążliwość."),
    ("Czy kort można postawić pod dachem?", "Tak, i często tak się robi, bo gra się cały rok. W hali albo pod zadaszeniem potrzebna jest wolna wysokość min. 6 m, a dla nowych obiektów zaleca się 8 m."),
    ("Jaka nawierzchnia jest najlepsza?", "Najczęściej sztuczna trawa zasypana piaskiem kwarcowym, ułożona na płycie z betonu albo asfaltobetonu. Daje równe odbicie i pewny chwyt przy szybkich zmianach kierunku. Spotyka się też nawierzchnie akrylowe."),
    ("Czy ściany muszą być ze szkła?", "Ściany tylne i narożniki muszą odbijać piłkę równo, dlatego wykonuje się je ze szkła hartowanego albo z pełnego materiału, np. betonu. Szkło pozwala oglądać grę z zewnątrz. Część boczna to siatka metalowa."),
    ("Czy jest norma dla takiego kortu?", "Wymiary kortu, ścian i siatki opisują przepisy FIP (Międzynarodowej Federacji Padla). Dla kortów do padla nie ma osobnej normy PN-EN. Nawierzchnie syntetyczne opisuje PN-EN 14877 (sztuczna trawa także PN-EN 15330-1), oświetlenie PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Młodzież, dorośli, seniorzy", "Zawsze dwa na dwa. Łatwo zacząć, a ściany wydłużają wymiany, więc gra wciąga szybko."),
        ("Próg wejścia", 2, "Niski", "Potrzebne są rakietki i piłki. Zasady jak w tenisie, ale kort jest mniejszy, a piłka wolniejsza."),
        ("Infrastruktura", 5, "Kort z obudową", "Szklane ściany, siatka metalowa, konstrukcja stalowa, oświetlenie i nawierzchnia na płycie."),
        ("Sezon", None, "Wiosna–jesień, cały rok pod dachem", "Na zewnątrz gra przy suchej pogodzie. Pod zadaszeniem przez cały rok."),
        ("Hałas", 4, "Wyraźny", "Uderzenia piłki o szkło i siatkę, odbite od ścian. Lokalizacja i zieleń wokół mają duże znaczenie."),
        ("Utrzymanie", 3, "Umiarkowane", "Uzupełnianie i szczotkowanie piasku na trawie, mycie szyb, przeglądy konstrukcji i drzwi."),
        ("Krajobraz", 4, "Obiekt widoczny", "Ściany do 4 m i słupy oświetlenia. Przeszklenie sprawia, że kort jest lekki w odbiorze."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 200 m² kortu na płycie i przejście wokół. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 4, "Wysoka", "Gra towarzyska w czwórkach, ligi i turnieje, nowe miejsce spotkań dla dorosłych.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Padel", "item": URL}]},
    {"@type": "Article", "headline": "Padel — karta sportu: kort, ściany, wymiary, lokalizacja",
     "description": "Karta sportu: padel. Kort 20 × 10 m wewnątrz ścian, ściany tylne 4 m, siatka 0,88 / 0,92 m, teren ok. 300 m², hałas i odległości od okien, nawierzchnia, zadaszenie, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Padel"}, "dateModified": "2026-12-02"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Padel</p>
<p class="gsp-badge"><b>10</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Padel.</h1>
<div class="gsp-herogrid"><div><p class="lead">Gra rakietowa dwa na dwa na małym korcie otoczonym ścianami ze szkła i siatki. Piłka po odbiciu od podłogi może odbić się od ściany i gra toczy się dalej, więc wymiany są długie, a gra towarzyska. Zasady i liczenie punktów jak w tenisie, ale nauka jest dużo szybsza.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>2 na 2<small>zawsze w czwórkach</small></dd></div><div><dt>Kort</dt><dd>20 × 10 m<small>wymiar wewnątrz ścian</small></dd></div><div><dt>Ściany</dt><dd>do 4 m<small>szkło 3 m i siatka</small></dd></div><div><dt>Teren</dt><dd>ok. 300 m²<small>kort z przejściem wokół</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Grają dwie pary. Serwuje się od dołu, po odbiciu piłki od podłogi, po skosie do pola serwisowego rywala. Piłka musi najpierw odbić się od podłogi po stronie rywala, a dopiero potem może uderzyć w ścianę. Gracz może odbić piłkę także po tym, jak odbije się od ściany po jego stronie. Punkty liczy się jak w tenisie: 15, 30, 40, gem, a mecz trwa zwykle do dwóch wygranych setów.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Jak wygląda gra.</b> Serwis od dołu po skosie (1), piłka odbija się od podłogi po stronie rywala (2), a potem może odbić się od ściany (3) i nadal jest w grze.</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Kort otwarty</b> stoi pod gołym niebem: działa od wiosny do jesieni. <b>Kort zadaszony</b> albo w hali pozwala grać przez cały rok i ogranicza hałas na zewnątrz, ale wymaga wolnej wysokości min. 6 m, a najlepiej 8 m. Kort ma zawsze ten sam wymiar 20 × 10 m.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest kort, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie go zbudować.</h2><p>Kort jest mały, ale głośny i wysoki. Najlepiej sprawdza się w ośrodkach sportu i parkach, z dala od okien.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Kort stoi daleko od zabudowy, min. 30 m od okien mieszkań, za pasem drzew i krzewów. Wokół kortu jest przejście. Prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Kort 20 × 10 m z obudową, przejście wokół: ok. 23 × 13 m", "Strefa bez kortu: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: min. 30 m od okien mieszkań (hałas)", "Pas drzew i krzewów między zabudową a kortem", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["ośrodki sportu i rekreacji, kompleksy kortów tenisowych", "parki, z dala od zabudowy, z wyjątkiem parków historycznych", "tereny przy hotelach, klubach i centrach usługowych", "hale i zadaszenia: gra przez cały rok i mniej hałasu na zewnątrz", "strefy sportu razem z kortem tenisowym albo boiskami do pickleballa"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca bliżej niż ok. 30 m od okien mieszkań, szpitali i domów opieki bez osłon", "podwórka otoczone budynkami: dźwięk odbija się od ścian", "parki historyczne, polany parkowe i osie widokowe: obudowa ma do 4 m", "miejsca pod koronami drzew: liście na trawie i szybach"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują kort z konstrukcją i przejściem wokół.</p></div>
<dl class="gsp-area"><div><dt>Jeden kort</dt><dd>300 m²<small>ok. 23 × 13 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:35%"></i></div></div><div><dt>Dwa korty</dt><dd>550 m²<small>ok. 23 × 24 m z ławkami</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:65%"></i></div></div><div><dt>Trzy korty</dt><dd>850 m²<small>ok. 23 × 36 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Dwa korty obok siebie, ok. 23 × 24 m.</b> Między kortami jest przejście, a przy wejściach pas z ławkami. Korty stawia się zwykle dłuższym bokiem do siebie.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś kortu z północy na południe, żeby niskie słońce nie świeciło graczom w oczy", "nośny grunt: obudowa stoi na fundamencie wokół kortu", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 30 m od okien mieszkań", "przejście min. 1–1,5 m wokół kortu: wejścia, sprzątanie, serwis szyb", "pas zieleni od strony zabudowy", "przy kilku kortach jedno wspólne zadaszenie: mniej hałasu i gra cały rok"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Obudowa do 4 m jest widoczna, ale przeszklenie sprawia, że kort wygląda lekko.", "Jeśli kort leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do kortu musi dojechać pogotowie i inne służby, także po montaż i wymianę szyb.", "Wejścia na kort są po obu stronach siatki: od tej strony warto zaplanować ławki."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Sztuczna trawa z piaskiem przepuszcza część wody, ale płyta pod nią musi mieć spadek ok. 1% i odpływ za obrysem kortu. Woda nie może stać przy szybach ani pod nimi. Obudowa jest ciężka i narażona na wiatr, dlatego przed projektem trzeba ocenić grunt pod fundament.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry kortu.</h2><p>Wymiary kortu, ścian i siatki według przepisów FIP. Kort ma zawsze ten sam wymiar, różni się zadaszeniem.</p></div>
<div class="gsp-types"><article><figure>{type_view(16)}</figure><div class="tx"><p class="k">Typ I</p><h3>Kort otwarty</h3><p class="sub">park, ośrodek sportu, klub</p><dl><div><dt>Kort</dt><dd>20 × 10 m wewnątrz ścian</dd></div><div><dt>Z przejściem wokół</dt><dd>ok. 23 × 13 m</dd></div><div><dt>Linie serwisowe</dt><dd>6,95 m od siatki</dd></div><div><dt>Siatka</dt><dd>0,88 m pośrodku, 0,92 m przy słupkach</dd></div><div><dt>Źródło</dt><dd>FIP, Studio Gamefields</dd></div></dl></div></article><article><figure>{type_view(16, True)}</figure><div class="tx"><p class="k">Typ II</p><h3>Kort zadaszony</h3><p class="sub">gra przez cały rok</p><dl><div><dt>Kort</dt><dd>20 × 10 m wewnątrz ścian</dd></div><div><dt>Wolna wysokość</dt><dd>min. 6 m, zalecane 8 m</dd></div><div><dt>Zadaszenie</dt><dd>dach nad kortem, boki otwarte albo hala</dd></div><div><dt>Zaleta</dt><dd>mniej hałasu na zewnątrz</dd></div><div><dt>Źródło</dt><dd>FIP, zalecenie Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{walls()}<figcaption><b>Ściany kortu z boku.</b> Ściany tylne mają 4 m: 3 m szkła albo pełnego materiału i 1 m siatki. Na bokach przy narożnikach są szyby, a pośrodku siatka metalowa. Siatka do gry ma 0,92 m przy słupkach i 0,88 m pośrodku.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary kortu, ścian i siatki opisują przepisy FIP (Międzynarodowej Federacji Padla). Dla kortów do padla nie ma osobnej normy PN-EN. Sztuczną trawę opisują PN-EN 15330-1 i PN-EN 14877, oświetlenie obiektów sportowych PN-EN 12193. Szkło musi być hartowane i bezpieczne przy uderzeniu. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak go wykonać.</h2><p>Sztywna obudowa na fundamencie, bezpieczne szkło i nawierzchnia z pewnym chwytem.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez krawędź kortu.</b> Słupy i szyby stoją na fundamencie wokół kortu. Nawierzchnia leży na płycie ze spadkiem, a woda odpływa za obrysem kortu.</figcaption>{leg(["Słup stalowy konstrukcji, na nim oprawy oświetlenia", "Szyba z hartowanego szkła, ok. 12 mm, w uchwytach", "Fundament obwodowy pod obudowę", "Sztuczna trawa zasypana piaskiem kwarcowym", "Płyta z betonu albo asfaltobetonu, spadek ok. 1%", "Podbudowa z kruszywa na zagęszczonym gruncie", "Odwodnienie liniowe za obrysem kortu"])}</figure>
<div class="gsp-txt"><div><h3>Obudowa</h3>{ul(["Konstrukcja stalowa ocynkowana i malowana proszkowo, kotwiona do fundamentu.", "Szyby z hartowanego szkła bezpiecznego, w uchwytach z gumowymi podkładkami.", "Siatka metalowa na bokach i nad szybami tylnymi.", "Wejścia po obu stronach siatki, bez progów."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Sztuczna trawa do padla zasypana piaskiem kwarcowym: równe odbicie i pewny chwyt.", "Nawierzchnia akrylowa: łatwiejsza w utrzymaniu, szybsza gra.", "Płyta pod nawierzchnią równa i nośna, bez rys i uskoków.", "Kolor nawierzchni kontrastowy wobec piłki."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Płyta ze spadkiem ok. 1% w jednym kierunku.", "Odpływ za obrysem kortu, bez zastoisk przy szybach.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka</h3>{ul(["Nawierzchnia zwykle niebieska, zielona albo terakota, linie białe.", "Kolor konstrukcji spójny z otoczeniem; czarna i grafitowa znikają na tle zieleni.", "Grafika na szybach jest niewskazana: musi być dobrze widać piłkę."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Kort to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie kortu.</b> Oprawy montuje się na słupach konstrukcji, ok. 6 m nad kortem, zwykle cztery albo osiem. Do gry rekreacyjnej ok. 300 lx, bez oślepiania graczy patrzących w górę.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 300 lx do gry rekreacyjnej, równomierne na całym korcie (zalecenie Gamefields, PN-EN 12193).", "Oprawy na słupach konstrukcji ok. 6 m, skierowane do środka kortu.", "Sterowanie czasowe: przy zabudowie gra wieczorem tylko do ustalonej godziny."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki przy wejściach na kort, po obu stronach siatki.", "Poidełko, kosze na śmieci, stojaki rowerowe, tablica z rezerwacjami.", "Zadaszenie albo cień przy ławkach."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Gęsty pas drzew i krzewów od strony zabudowy: osłania przed wiatrem i wizualnie zasłania kort.", "Bez drzew nad kortem: liście i pyłki brudzą trawę i szyby.", "Trawnik wokół przejścia przyjmuje wodę deszczową."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów FIP i wytycznych LTA. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 2.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o kortach i grach rakietowych.</p></div><ul class="gfb-next"><li><a href="/kort-do-padla/"><i>Oferta</i><b>Kort do padla</b><span>20 × 10 m: kolor trawy, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/kort-tenisowy/"><i>Karta sportu 08</i><b>Tenis</b><span>Kort 23,77 × 10,97 m z wybiegami.</span></a></li><li><a href="/karty-sportow/pickleball/"><i>Karta sportu 07</i><b>Pickleball</b><span>Gra rakietkowa na małym boisku.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "padel.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat kortu do padla: 20 × 10 m, ściany ze szkła i siatki",
           f'<rect x="26" y="36" width="{f(20*12.4+20)}" height="{f(10*12.4+20)}" fill="#C9C1BB" rx="6"/>' + court(36, 46, 12.4, lw=1.6)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="36" y1="{f(46+10*12.4+34)}" x2="{f(36+20*12.4)}" y2="{f(46+10*12.4+34)}"/><line x1="36" y1="{f(46+10*12.4+28)}" x2="36" y2="{f(46+10*12.4+40)}"/><line x1="{f(36+20*12.4)}" y1="{f(46+10*12.4+28)}" x2="{f(36+20*12.4)}" y2="{f(46+10*12.4+40)}"/></g>'
           + text(36 + 10 * 12.4, 46 + 10 * 12.4 + 58, "20 × 10 m", 15, 800))
(HERE / "padel-tile.svg").write_text(TILE, encoding="utf-8")
print("padel.html", len(PAGE))
