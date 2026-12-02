#!/usr/bin/env python3
"""Karta sportu 12: Siatkówka (2.12.2026).

Same layout as the other cards (cards_common.py). Facts: FIVB Official Volleyball Rules (court 18 × 9 m, free zone
min. 3 m on all sides, attack lines 3 m from the centre line, net 2,43 m men / 2,24 m women, net 1 m deep and
9,5–10 m long, antennae 1,80 m long extending 0,80 m above the net, posts 2,55 m high and 0,50–1,00 m outside the
side lines, lines 5 cm) and FIVB Beach Volleyball Rules (court 16 × 8 m on sand, free zone min. 3 m, sand min. 40 cm)
and the Studio catalogue (volleyball: pole 18 × 9 m, nawierzchnia 24 × 15 m). Distances and lighting are Gamefields
recommendations and labelled as such.

Output: siatkowka.html (page /karty-sportow/siatkowka/, parent 5531) and siatkowka-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/siatkowka"
URL = "https://www.gamefields.eu/" + SLUG + "/"
VRUN, VCRT, VATT, SAND, SANDRUN = "#33658A", "#3F77A0", "#F6AE2D", "#EBCB8B", "#E2BD77"


def court(x0, y0, s, L=18.0, W=9.0, fz=3.0, lw=2.0, beach=False, net=True):
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f((L+2*fz)*s)}" height="{f((W+2*fz)*s)}" fill="{SANDRUN if beach else VRUN}"/>']
    X, Y = x0 + fz * s, y0 + fz * s
    st = f'stroke="{"#2F6DB5" if beach else "#fff"}" stroke-width="{lw}" fill="none"'
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L*s)}" height="{f(W*s)}" fill="{SAND if beach else VCRT}"/>')
    mid = X + L / 2 * s
    if not beach:
        o.append(f'<rect x="{f(mid-3*s)}" y="{f(Y)}" width="{f(6*s)}" height="{f(W*s)}" fill="{VATT}" fill-opacity=".85"/>')
        for xx in (mid - 3 * s, mid + 3 * s):
            o.append(f'<line x1="{f(xx)}" y1="{f(Y)}" x2="{f(xx)}" y2="{f(Y+W*s)}" {st}/>')
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L*s)}" height="{f(W*s)}" {st}/>')
    if net:
        o.append(f'<line x1="{f(mid)}" y1="{f(Y-0.75*s)}" x2="{f(mid)}" y2="{f(Y+(W+0.75)*s)}" stroke="{INK}" stroke-width="{max(2.5, lw*1.6)}"/>')
        for yy in (Y - 0.75 * s, Y + (W + 0.75) * s):
            o.append(f'<circle cx="{f(mid)}" cy="{f(yy)}" r="{f(max(2.5, .15*s))}" fill="{INK}"/>')
    return "".join(o)


# ---------- 1. hero ----------
def hero():
    s = 17.0
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.8: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    o = [poly([(-5, -5), (30, -5), (30, 21), (-5, 21)], GRASS),
         poly([(-1, -1), (25, -1), (25, 16), (-1, 16)], "#C9C1BB"),
         poly([(25, 6.5), (30, 6.5), (30, 8.3), (25, 8.3)], "#D9D1CB"),
         poly([(0, 0), (24, 0), (24, 15), (0, 15)], VRUN),
         poly([(3, 3), (21, 3), (21, 12), (3, 12)], VCRT),
         poly([(9, 3), (15, 3), (15, 12), (9, 12)], VATT, ' fill-opacity=".85"'),
         pl([(3, 3), (21, 3), (21, 12), (3, 12), (3, 3)], "#fff"), pl([(9, 3), (9, 12)], "#fff"), pl([(15, 3), (15, 12)], "#fff")]
    o.append(line((12, 2.25, 0), (12, 2.25, 2.55), INK, 3.2) + line((12, 12.75, 0), (12, 12.75, 2.55), INK, 3.2))
    o.append(poly([(12, 2.25, 1.43), (12, 12.75, 1.43), (12, 12.75, 2.43), (12, 2.25, 2.43)], "#fff", f' fill-opacity=".45" stroke="{INK}" stroke-width="1"'))
    for yy in (3, 12):
        o.append(line((12, yy, 1.43), (12, yy, 3.23), "#D52B1E", 2.2))
    for (px, py, col) in ((5, 5, PINK), (7.5, 9.5, PINK), (10.5, 6, PINK), (13.5, 8.5, "#6336F5"), (17, 5, "#6336F5"), (19, 10, "#6336F5")):
        a, b = P(px, py, 0), P(px, py, 1.8)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="5" stroke-linecap="round"/><circle cx="{b[0]}" cy="{f(float(b[1])-6)}" r="6" fill="{col}"/>')
    bx, by = P(12.8, 7, 3.6)
    o.append(f'<circle cx="{bx}" cy="{by}" r="5.5" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    for bx0 in (6, 14):
        o.append(poly([(bx0, 16.8, .45), (bx0 + 3, 16.8, .45), (bx0 + 3, 17.3, .45), (bx0, 17.3, .45)], "#C99A6B"))
    for (lx, ly) in ((-2, -2), (-2, 17), (26, -2), (26, 17)):
        a, b = P(lx, ly, 0), P(lx, ly, 8)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="2.6"/><rect x="{f(float(b[0])-8)}" y="{f(float(b[1])-3)}" width="16" height="5" rx="2" fill="{INK}"/>')
    for (tx, ty, r) in ((-4, 3, 1.8), (-4, 14, 2.0), (28.5, -3, 1.8), (28.5, 18, 1.6), (12, 20, 1.8)):
        a, b = P(tx, ty, 0), P(tx, ty, 3.2)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-290 -220 760 600", "Ilustracja: boisko do siatkówki 18 × 9 m ze strefą wolną 3 m, siatką z antenkami, ławkami i oświetleniem", "".join(o))


# ---------- 2. lines ----------
def game():
    s = 25
    x0, y0 = 40, 20
    X, Y = x0 + 3 * s, y0 + 3 * s
    mid = X + 9 * s
    o = [f'<rect width="{f(24*s+80)}" height="{f(15*s+80)}" fill="#F4EEE8"/>', court(x0, y0, s)]
    o.append(f'<path d="M{f(X-1.5*s)} {f(Y+7*s)} Q {f(mid)} {f(Y-3*s)} {f(X+15.5*s)} {f(Y+2*s)}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 6"/>')
    o.append(f'<circle cx="{f(X+15.5*s)}" cy="{f(Y+2*s)}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    for (x, y, n) in ((X - 1.5 * s, Y + 7 * s + 26, 1), (mid - 1.5 * s, Y + 4.5 * s, 2), (mid, Y - 0.75 * s - 22, 3), (X + 18 * s + 1.5 * s, Y + 4.5 * s, 4)):
        o.append(badge(x, y, n))
    o.append(f'<rect x="{f(x0+12*s-190)}" y="{f(y0+15*s+22)}" width="380" height="28" rx="14" fill="#fff"/>' + text(x0 + 12 * s, y0 + 15 * s + 41, "pole 18 × 9 m · strefa wolna 3 m · 6 na 6", 13, 800))
    return svg(f"0 0 {f(24*s+80)} {f(15*s+80)}", "Linie boiska do siatkówki: pole 18 × 9 m, linie ataku 3 m od siatki, strefa wolna 3 m wokół", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="arvb" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzvb" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="640" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="352" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(208, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(10):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 10.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzvb)"/>')
    o.append(f'<line x1="0" y1="{f(80+20*s)}" x2="640" y2="{f(80+20*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="580" width="640" height="60" fill="#9D948E"/><rect x="0" y="608" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 602, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(580-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzvb)"/>')
    zx, zy = 150, 80 + 22 * s
    o.append(f'<rect x="{f(zx-8)}" y="{f(zy-8)}" width="{f(24*s+16)}" height="{f(15*s+16)}" fill="#C9C1BB"/>')
    o.append(court(zx, zy, s, lw=1.3))
    o.append(f'<rect x="{f(zx+24*s+10)}" y="{f(zy+6.5*s)}" width="{f(640-zx-24*s-10)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+6.5*s)} V 572" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arvb)"/>')
    for (tx, ty, r) in ((60, 330, 22), (70, 410, 18), (560, 300, 22)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="500" y1="84" x2="500" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arvb)" marker-end="url(#arvb)"/>' + text(510, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="470" y1="84" x2="470" y2="{f(80+20*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arvb)" marker-end="url(#arvb)"/>' + text(460, 80 + 15 * s, "20 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 12 * s, zy - 22, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 20 * s - 14, 3, "#6336F5"))
    o.append(badge(zx - 22, zy + 7.5 * s, 4, "#C98E6B"))
    o.append(badge(560, zy + 7.5 * s - 18, 5, MUTED))
    o.append(badge(600, 540, 6, ORANGE))
    return svg("0 0 640 640", "Plan sytuacyjny boiska do siatkówki: min. 10 m od okien i ulicy, zalecane 20 m od okien, dojście i dojazd służb", "".join(o))


# ---------- 4. hard court + beach court ----------
def zone():
    s = 14
    o = [f'<rect width="760" height="440" fill="{GRASS}"/>', f'<rect x="30" y="30" width="{f(24*s+20+22*s+20)}" height="{f(15*s+20)}" fill="#C9C1BB"/>',
         court(40, 40, s, lw=1.5), court(40 + 24 * s + 20, 40 + 0.5 * s, s, L=16, W=8, beach=True, lw=1.5)]
    o.append(text(40 + 12 * s, 40 + 15 * s + 40, "boisko twarde 24 × 15 m", 13, 800, MUTED))
    o.append(text(40 + 24 * s + 20 + 11 * s, 40 + 15 * s + 40, "boisko plażowe 22 × 14 m", 13, 800, MUTED))
    for k in range(6):
        o.append(f'<rect x="{f(60+k*110)}" y="{f(40+15*s+60)}" width="80" height="12" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(dim_h(30, 30 + 46 * s + 40, 18, "ok. 49 m", below=False))
    return svg("0 0 760 440", "Strefa siatkówki: boisko twarde 24 × 15 m i boisko plażowe 22 × 14 m obok siebie, z ławkami", "".join(o))


# ---------- 5, 6. types ----------
def type_view(beach, s):
    L, W = (16, 8) if beach else (18, 9)
    TLs, TWs = L + 6, W + 6
    ll, lw_ = (f"{TLs} m", f"{TWs} m")
    return svg(f"0 0 {f(TLs*s+130)} {f(TWs*s+70)}", f"Schemat boiska do siatkówki {'plażowej ' if beach else ''}{ll} × {lw_}",
               court(50, 30, s, L=L, W=W, beach=beach, lw=1.5) + dim_h(50, 50 + TLs * s, 30 + TWs * s + 22, ll) + dim_v(50 + TLs * s + 22, 30, 30 + TWs * s, lw_))


# ---------- 7. net ----------
def net():
    s, g = 56, 300
    a, b = 110, 110 + 10.5 * s
    o = ['<defs><pattern id="netvb" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0 0H10M0 0V10" stroke="#8C7A88" stroke-width=".8"/></pattern></defs>',
         f'<rect x="0" y="{g}" width="900" height="30" fill="{VRUN}"/><rect x="{f(a+0.75*s)}" y="{g}" width="{f(9*s)}" height="5" fill="{VCRT}"/>']
    o.append(f'<rect x="{f(a-6)}" y="{f(g-2.55*s)}" width="12" height="{f(2.55*s)}" fill="{INK}"/><rect x="{f(b-6)}" y="{f(g-2.55*s)}" width="12" height="{f(2.55*s)}" fill="{INK}"/>')
    nx0, nx1 = a + 0.5 * s, b - 0.5 * s
    o.append(f'<rect x="{f(nx0)}" y="{f(g-2.43*s)}" width="{f(nx1-nx0)}" height="{f(1.0*s)}" fill="url(#netvb)" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<line x1="{f(nx0)}" y1="{f(g-2.43*s)}" x2="{f(nx1)}" y2="{f(g-2.43*s)}" stroke="#fff" stroke-width="6"/>')
    for xx in (a + 0.75 * s, a + 9.75 * s):
        o.append(f'<line x1="{f(xx)}" y1="{f(g-1.43*s)}" x2="{f(xx)}" y2="{f(g-3.23*s)}" stroke="#D52B1E" stroke-width="5" stroke-dasharray="10 8"/>')
    o.append(dim_v(b + 30, g - 2.43 * s, g, "2,43 m"))
    o.append(text(b + 40, g - 0.45 * s, "mężczyźni", 12, 700, MUTED, "start"))
    o.append(dim_v(a - 26, g - 2.24 * s, g, "2,24 m", right=False))
    o.append(text(a - 36, g - 0.45 * s, "kobiety", 12, 700, MUTED, "end"))
    o.append(dim_h(a + 0.75 * s, a + 9.75 * s, g + 44, "9 m szerokość boiska"))
    o.append(text(a + 5.25 * s, g - 3.23 * s - 12, "antenki 1,80 m, 0,80 m ponad siatkę", 13, 800))
    return svg("0 0 900 380", "Siatka do siatkówki: 2,43 m dla mężczyzn, 2,24 m dla kobiet, antenki nad liniami bocznymi, słupki 0,50–1,00 m za liniami", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grvb" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agvb" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern>'
         '<pattern id="sdvb" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#EBCB8B"/><circle cx="2" cy="3" r=".9" fill="#C9A35C"/><circle cx="6" cy="6" r=".8" fill="#C9A35C"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grvb)"/>']
    # left half: hard court
    o.append('<rect x="20" y="272" width="420" height="28" fill="url(#agvb)"/><rect x="20" y="258" width="420" height="14" fill="#55504D"/>')
    o.append(f'<rect x="20" y="254" width="420" height="4" fill="{VCRT}"/>')
    o.append('<rect x="200" y="258" width="50" height="90" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="219" y="258" width="12" height="60" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="220" y="110" width="10" height="200" fill="{INK}"/>')
    o.append(f'<rect x="230" y="118" width="200" height="56" fill="url(#agvb)" opacity=".5" stroke="{INK}" stroke-width="1.2"/>')
    o.append(text(230, 365, "boisko twarde", 13, 800, "#fff"))
    # right half: beach
    o.append('<rect x="470" y="300" width="410" height="10" fill="#6F5A66" opacity=".5"/><rect x="470" y="230" width="410" height="70" fill="url(#sdvb)"/>')
    o.append('<rect x="470" y="300" width="410" height="16" fill="url(#agvb)"/>')
    o.append(f'<rect x="660" y="230" width="10" height="140" fill="{INK}"/><rect x="650" y="330" width="30" height="40" fill="#B8B0AA" stroke="{INK}" stroke-width="1.2"/>')
    o.append(dim_v(870, 230, 300, "min. 40 cm"))
    o.append(text(675, 365, "boisko plażowe", 13, 800, "#fff"))
    for (x, y, n) in ((225, 92, 1), (260, 340, 2), (120, 246, 3), (120, 266, 4), (120, 288, 5), (560, 222, 6), (560, 330, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 960 380", "Przekrój: boisko twarde ze słupkiem w tulei i nawierzchnią akrylową oraz boisko plażowe z piaskiem min. 40 cm na drenażu", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="conevb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%110+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="120" y="258" width="660" height="6" fill="{VCRT}"/>')
    for px in (120, 780):
        dirn = 1 if px < 450 else -1
        o.append(f'<polygon points="{px},44 {450-dirn*150},258 {450+dirn*300},258" fill="url(#conevb)" opacity=".85"/>')
        o.append(f'<rect x="{px-3}" y="40" width="6" height="220" fill="#8C7A88"/><rect x="{px-10}" y="36" width="20" height="9" rx="2" fill="#FFE57A"/>')
    o.append(f'<rect x="447" y="{258-2.55*30:.1f}" width="6" height="{2.55*30:.1f}" fill="#fff"/><rect x="400" y="{258-2.43*30:.1f}" width="100" height="18" fill="#fff" fill-opacity=".3"/>')
    o.append(f'<rect x="{f(450-45)}" y="232" width="90" height="22" rx="11" fill="{LIME}"/>' + text(450, 247, "ok. 75 lx", 12, 800))
    o.append(text(120, 28, "8–10 m", 13, 800, "#fff") + text(780, 28, "8–10 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie boiska do siatkówki: słupy 8–10 m wzdłuż dłuższych boków, nie nad siatką, ok. 75 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Pole gry ma 18 × 9 m, a ze strefą wolną 3 m wokół nawierzchnia ma 24 × 15 m, czyli 360 m². Z ławkami i dojściem trzeba ok. 400 m². Boisko do siatkówki plażowej 16 × 8 m ze strefą wolną zajmuje ok. 22 × 14 m."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Siatkówka jest cichsza niż koszykówka, bo piłka rzadko odbija się od ziemi, ale okrzyki drużyn niosą się daleko. Zalecamy min. 20 m od okien mieszkań."),
    ("Twarda nawierzchnia czy piasek?", "Na twardej nawierzchni gra się w siatkówkę halową sześciu na sześciu, a boisko można łączyć z koszykówką. Siatkówka plażowa na piasku to gra dwóch na dwóch, bardzo popularna latem w parkach i nad wodą. Piasek wymaga warstwy min. 40 cm i regularnego wyrównywania."),
    ("Jak wysoko zawiesić siatkę?", "Według przepisów FIVB 2,43 m dla mężczyzn i 2,24 m dla kobiet. Dla dzieci i młodzieży siatkę zawiesza się niżej, dlatego warto wybrać słupki z regulacją wysokości."),
    ("Czy słupki mogą zostać na stałe?", "Mogą, ale na boisku wielofunkcyjnym lepiej osadzić je w tulejach z pokrywą i wyjmować po meczu. Słupki stoją 0,50–1,00 m za liniami bocznymi i muszą mieć osłony."),
    ("Czy jest norma dla takiego boiska?", "Wymiary i linie opisują przepisy FIVB. Wyposażenie do siatkówki opisuje PN-EN 1271, urządzenia ogólnodostępne PN-EN 15312, nawierzchnie PN-EN 14877, a oświetlenie PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Młodzież, dorośli, drużyny", "Sześciu na sześciu na twardym boisku, dwóch na dwóch na piasku. Szkoły, kluby i rekreacja."),
        ("Próg wejścia", 2, "Niski", "Wystarczy piłka i siatka. Do odbijania wystarczy kilka osób w kółku."),
        ("Infrastruktura", 3, "Nawierzchnia, słupki, siatka", "Równa nawierzchnia albo piasek, słupki w tulejach i siatka z antenkami."),
        ("Sezon", None, "Wiosna–jesień", "Gra przy suchej pogodzie. Siatkówka plażowa głównie latem."),
        ("Hałas", 3, "Umiarkowany", "Okrzyki drużyn i odbicia piłki. Ciszej niż koszykówka, bo piłka rzadko uderza w ziemię."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy słupków i siatki, odnawianie linii. Piasek trzeba regularnie wyrównywać i uzupełniać."),
        ("Krajobraz", 2, "Obiekt niski", "Boisko jest płaskie, wyróżniają się słupki i siatka. Piłkochwyt potrzebny tylko przy ulicy."),
        ("Przyroda", None, "Nawierzchnia utwardzona lub piasek", "Twarde boisko to ok. 360 m² nawierzchni. Boisko plażowe przepuszcza wodę."),
        ("Wartość społeczna", 4, "Wysoka", "Lekcje WF, kluby, turnieje osiedlowe i plażowe, gra rodzinna i towarzyska.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Siatkówka", "item": URL}]},
    {"@type": "Article", "headline": "Siatkówka — karta sportu: boisko, wymiary, siatka, lokalizacja",
     "description": "Karta sportu: siatkówka. Pole 18 × 9 m ze strefą wolną 3 m (24 × 15 m), siatka 2,43 / 2,24 m, boisko plażowe 16 × 8 m, teren, odległości od okien, nawierzchnia, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Siatkówka"}, "dateModified": "2026-12-02"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Siatkówka</p>
<p class="gsp-badge"><b>12</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Siatkówka.</h1>
<div class="gsp-herogrid"><div><p class="lead">Gra zespołowa przez wysoką siatkę: sześciu na sześciu na twardym boisku albo dwóch na dwóch na piasku. Piłkę odbija się rękami i nie wolno jej upuścić. Boisko zajmuje mało miejsca, a słupki można wyjmować, więc dobrze łączy się z koszykówką na jednej nawierzchni.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>6 na 6<small>na piasku 2 na 2</small></dd></div><div><dt>Boisko</dt><dd>18 × 9 m<small>strefa wolna 3 m wokół</small></dd></div><div><dt>Siatka</dt><dd>2,43 m<small>mężczyźni, 2,24 m kobiety</small></dd></div><div><dt>Teren</dt><dd>od 400 m²<small>nawierzchnia 24 × 15 m</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Drużyny odbijają piłkę nad siatką tak, żeby spadła na boisko rywala. Na odegranie drużyna ma najwyżej trzy odbicia, a ten sam zawodnik nie może odbić piłki dwa razy z rzędu. Zawodnicy z drugiej linii atakują zza linii 3 m od siatki. Każda wymiana daje punkt, set trwa do 25 punktów, a mecz do trzech wygranych setów. W siatkówce plażowej grają pary, a set trwa do 21 punktów.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Linie boiska.</b> Zagrywka zza linii końcowej (1), strefa ataku 3 m od siatki (2), siatka na słupkach z antenkami nad liniami bocznymi (3) i strefa wolna 3 m wokół pola gry (4).</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Boisko twarde</b> ma pole 18 × 9 m i nawierzchnię ze strefą wolną 24 × 15 m. <b>Boisko plażowe</b> ma pole 16 × 8 m na piasku, ze strefą wolną ok. 22 × 14 m. Na boisku wielofunkcyjnym siatkówka mieści się pośrodku pola do koszykówki.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest boisko, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie je zbudować.</h2><p>Boisko zajmuje mało miejsca i jest stosunkowo ciche. Dobrze sprawdza się przy szkołach, w parkach i nad wodą.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Boisko stoi poza pasami 10 m od okien i ulicy, a najlepiej 20 m od okien mieszkań. Dłuższa oś biegnie z północy na południe. Prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Boisko 18 × 9 m ze strefą wolną, nawierzchnia 24 × 15 m", "Strefa bez boiska: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 20 m od okien mieszkań", "Ławki przy dłuższym boku, poza strefą wolną", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["tereny szkół: lekcje WF i zajęcia po lekcjach", "ośrodki sportu i kluby siatkarskie", "parki, z wyjątkiem parków historycznych, i skwery", "plaże miejskie, bulwary i kąpieliska: siatkówka plażowa", "osiedla z przestrzenią wspólną, z dala od okien", "boiska wielofunkcyjne: siatkówka razem z koszykówką"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca tuż pod oknami mieszkań, szpitali i domów opieki", "parki historyczne, polany parkowe i osie widokowe", "miejsca otwarte na silny wiatr: lekka piłka zbacza z toru", "miejsca pod koronami drzew: gałęzie nad siatką i liście na nawierzchni"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują boisko ze strefą wolną i najbliższym otoczeniem.</p></div>
<dl class="gsp-area"><div><dt>Boisko plażowe</dt><dd>350 m²<small>22 × 14 m ze strefą wolną</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:35%"></i></div></div><div><dt>Boisko twarde</dt><dd>400 m²<small>24 × 15 m z ławkami</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:40%"></i></div></div><div><dt>Strefa siatkówki</dt><dd>1000 m²<small>boisko twarde i plażowe, ok. 49 × 20 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Strefa siatkówki, ok. 49 × 20 m.</b> Boisko twarde i plażowe obok siebie, ze wspólnym pasem ławek: wiosną i jesienią gra się na twardym, latem na piasku.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś boiska z północy na południe, żeby niskie słońce nie świeciło w oczy przy zagrywce", "nad boiskiem wolna przestrzeń min. 7 m: bez gałęzi i przewodów", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 20 m od okien mieszkań", "strefa wolna min. 3 m wokół pola gry (FIVB)", "piłkochwyt ok. 4 m tylko od strony ulicy i parkingu", "słupki w tulejach z regulacją wysokości siatki dla dzieci i młodzieży"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Boisko jest płaskie i niskie, łatwo je wpisać w park albo teren szkoły.", "Jeśli boisko leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do boiska musi dojechać pogotowie i inne służby.", "Boisko plażowe dobrze łączy się z kąpieliskiem, bulwarem albo strefą gastronomii."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Twarda nawierzchnia nie przepuszcza wody, więc wystarcza spadek ok. 0,5–1% w stronę trawnika albo odwodnienia liniowego. Boisko plażowe przepuszcza wodę: pod piaskiem potrzebna jest warstwa drenażowa i odpływ, żeby po deszczu piasek szybko wysychał. Przed projektem warto ocenić grunt.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry boiska.</h2><p>Wymiary, linie i siatka według przepisów FIVB. Wielkość zależy od tego, czy boisko jest twarde, czy plażowe.</p></div>
<div class="gsp-types"><article><figure>{type_view(False, 15)}</figure><div class="tx"><p class="k">Typ I</p><h3>Boisko twarde</h3><p class="sub">szkoła, klub, osiedle</p><dl><div><dt>Pole gry</dt><dd>18 × 9 m</dd></div><div><dt>Ze strefą wolną</dt><dd>24 × 15 m</dd></div><div><dt>Linie ataku</dt><dd>3 m od siatki</dd></div><div><dt>Linie</dt><dd>5 cm, białe</dd></div><div><dt>Źródło</dt><dd>FIVB, Studio Gamefields</dd></div></dl></div></article><article><figure>{type_view(True, 16.4)}</figure><div class="tx"><p class="k">Typ II</p><h3>Boisko plażowe</h3><p class="sub">plaża miejska, park, kąpielisko</p><dl><div><dt>Pole gry</dt><dd>16 × 8 m</dd></div><div><dt>Ze strefą wolną</dt><dd>ok. 22 × 14 m</dd></div><div><dt>Piasek</dt><dd>min. 40 cm, płukany, bez kamieni</dd></div><div><dt>Linie</dt><dd>taśmy 5–8 cm</dd></div><div><dt>Źródło</dt><dd>FIVB, siatkówka plażowa</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{net()}<figcaption><b>Siatka.</b> Górna krawędź na wysokości 2,43 m dla mężczyzn i 2,24 m dla kobiet, siatka ma 1 m szerokości i 9,5–10 m długości. Antenki nad liniami bocznymi wystają 0,80 m ponad siatkę. Słupki stoją 0,50–1,00 m za liniami bocznymi.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary, linie i siatkę opisują przepisy FIVB dla siatkówki i siatkówki plażowej. Wyposażenie do siatkówki, m.in. słupki i siatki, opisuje PN-EN 1271, a urządzenia ogólnodostępne PN-EN 15312. Nawierzchnie syntetyczne opisuje PN-EN 14877, oświetlenie obiektów sportowych PN-EN 12193. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak je wykonać.</h2><p>Stabilne słupki, równa nawierzchnia albo czysty piasek i woda, która szybko schodzi.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez boisko twarde i plażowe.</b> Na twardym boisku słupek stoi w tulei w fundamencie. Na plażowym słupek jest zakotwiony głęboko, a piasek leży na warstwie drenażowej.</figcaption>{leg(["Słupek z regulacją wysokości siatki, z osłoną", "Fundament z tuleją, pokrywa równo z nawierzchnią", "Nawierzchnia akrylowa z liniami", "Warstwa nośna: asfaltobeton albo beton", "Podbudowa z kruszywa na zagęszczonym gruncie", "Piasek płukany min. 40 cm", "Warstwa drenażowa i odpływ pod piaskiem"])}</figure>
<div class="gsp-txt"><div><h3>Słupki i siatka</h3>{ul(["Słupki stalowe albo aluminiowe w tulejach, z regulacją wysokości siatki.", "Osłony słupków i napinaczy, bez wystających elementów.", "Siatka z antenkami nad liniami bocznymi; na zimę i poza grą warto ją zdejmować.", "Na boisku plażowym słupki kotwione głęboko w gruncie pod piaskiem."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna, aluminium albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Akryl albo poliuretan na asfaltobetonie lub betonie: równe podłoże i łatwe utrzymanie.", "Poliuretan z warstwą amortyzującą: łagodniejszy przy skokach i padach.", "Piasek płukany, drobny, bez kamieni i pyłu, min. 40 cm: siatkówka plażowa.", "Nie kostka ani żwir: nierówno i niebezpiecznie przy padach."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Boisko twarde: spadek ok. 0,5–1%, bez zastoisk wody.", "Boisko plażowe: warstwa drenażowa i odpływ pod piaskiem.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka i linie</h3>{ul(["Pole gry, strefa ataku i strefa wolna w różnych kolorach, żeby strefy były czytelne.", "Linie białe, 5 cm. Na boisku wielofunkcyjnym linie siatkówki w innym kolorze niż koszykówki.", "Na piasku linie z taśm mocowanych kotwami."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Boisko to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie boiska.</b> Słupy 8–10 m wzdłuż dłuższych boków, nie nad siatką. Gracze często patrzą w górę, dlatego oprawy nie mogą świecić im w oczy. Do gry rekreacyjnej ok. 75 lx.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 75 lx, równomierność 0,5 (gra rekreacyjna, PN-EN 12193). Na mecze więcej.", "Słupy 8–10 m wzdłuż dłuższych boków, poza strefą wolną.", "Oprawy bez oślepiania graczy patrzących w górę na piłkę."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki wzdłuż dłuższego boku, poza strefą wolną.", "Poidełko, kosze na śmieci, stojaki rowerowe; przy boisku plażowym prysznic.", "Cień przy ławkach: latem grają też dzieci i rodziny."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Zieleń wokół boiska, ale bez gałęzi nad siatką i strefą wolną.", "Pas drzew i krzewów od strony wiatru i zabudowy.", "Trawnik przy krawędzi przyjmuje wodę deszczową z boiska twardego."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów FIVB. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 2.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o boiskach do siatkówki.</p></div><ul class="gfb-next"><li><a href="/boisko-do-siatkowki/"><i>Oferta</i><b>Boisko do siatkówki</b><span>24 × 15 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/boisko-wielofunkcyjne/"><i>Karta sportu 06</i><b>Boisko wielofunkcyjne</b><span>Siatkówka i koszykówka na jednej nawierzchni.</span></a></li><li><a href="/karty-sportow/koszykowka/"><i>Karta sportu 09</i><b>Koszykówka</b><span>Pełne boisko 28 × 15 m.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "siatkowka.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat boiska do siatkówki: 18 × 9 m, nawierzchnia 24 × 15 m",
           f'<rect x="41" y="41" width="{f(24*10+10)}" height="{f(15*10+10)}" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>' + court(46, 46, 10, lw=1.5)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="24" x2="286" y2="24"/><line x1="46" y1="18" x2="46" y2="30"/><line x1="286" y1="18" x2="286" y2="30"/>'
           f'<line x1="320" y1="46" x2="320" y2="196"/><line x1="314" y1="46" x2="326" y2="46"/><line x1="314" y1="196" x2="326" y2="196"/></g>'
           + text(166, 18, "24 × 15 m", 15, 800) + text(330, 126, "15 m", 15, 800, anchor="start"))
(HERE / "siatkowka-tile.svg").write_text(TILE, encoding="utf-8")
print("siatkowka.html", len(PAGE))
