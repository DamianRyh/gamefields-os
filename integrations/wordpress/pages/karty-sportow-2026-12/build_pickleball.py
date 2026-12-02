#!/usr/bin/env python3
"""Karta sportu 07: Pickleball (2.12.2026).

Same layout as the other cards (cards_common.py). Facts: USA Pickleball rules (court 20 × 44 ft = 6,10 × 13,41 m,
non-volley zone 7 ft = 2,13 m, net 36 in = 0,914 m at the posts and 34 in = 0,864 m in the middle, posts 12 in
outside the side lines, lines 2 in), common guidance for the total area (30 × 60 ft minimum = 9,14 × 18,29 m,
34 × 64 ft preferred = 10,36 × 19,51 m; the same 18,29 × 9,14 m as the Studio catalogue), four courts on one tennis
court footprint. Noise: US local codes commonly use 150–250 ft (45–75 m) setbacks from homes; acoustic barriers
reduce impact noise by roughly 5–12 dB. Distances and lighting are Gamefields recommendations and labelled as such.

Output: pickleball.html (page /karty-sportow/pickleball/, parent 5531) and pickleball-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/pickleball"
URL = "https://www.gamefields.eu/" + SLUG + "/"
PURP, PURP2, KIT = "#7B6BCB", "#5E50A8", "#D8FF77"
CL, CW, KZ = 13.41, 6.10, 2.13          # court length, width, kitchen depth
TL, TW = 18.29, 9.14                     # minimum total area


def court(x0, y0, s, total=(TL, TW), lw=2.0, net=True):
    """Top view: total area, court centred, kitchens lime, lines white."""
    L, W = total
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(L*s)}" height="{f(W*s)}" fill="{PURP2}"/>']
    X, Y = x0 + (L - CL) / 2 * s, y0 + (W - CW) / 2 * s
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(CL*s)}" height="{f(CW*s)}" fill="{PURP}"/>')
    mid = X + CL / 2 * s
    o.append(f'<rect x="{f(mid-KZ*s)}" y="{f(Y)}" width="{f(2*KZ*s)}" height="{f(CW*s)}" fill="{KIT}" fill-opacity=".85"/>')
    st = f'stroke="#fff" stroke-width="{lw}" fill="none"'
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(CL*s)}" height="{f(CW*s)}" {st}/>')
    for xx in (mid - KZ * s, mid + KZ * s):
        o.append(f'<line x1="{f(xx)}" y1="{f(Y)}" x2="{f(xx)}" y2="{f(Y+CW*s)}" {st}/>')
    o.append(f'<line x1="{f(X)}" y1="{f(Y+CW/2*s)}" x2="{f(mid-KZ*s)}" y2="{f(Y+CW/2*s)}" {st}/>')
    o.append(f'<line x1="{f(mid+KZ*s)}" y1="{f(Y+CW/2*s)}" x2="{f(X+CL*s)}" y2="{f(Y+CW/2*s)}" {st}/>')
    if net:
        o.append(f'<line x1="{f(mid)}" y1="{f(Y-0.3*s)}" x2="{f(mid)}" y2="{f(Y+(CW+0.3)*s)}" stroke="{INK}" stroke-width="{max(2.5, lw*1.6)}"/>')
        for yy in (Y - 0.3 * s, Y + (CW + 0.3) * s):
            o.append(f'<circle cx="{f(mid)}" cy="{f(yy)}" r="{f(max(2.5, .12*s))}" fill="{INK}"/>')
    return "".join(o)


# ---------- 1. hero ----------
def hero():
    s = 24.0
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.8: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    X0, Y0 = (TL - CL) / 2, (TW - CW) / 2
    mid = TL / 2
    o = [poly([(-4, -4), (23, -4), (23, 14), (-4, 14)], GRASS),
         poly([(-0.8, -0.8), (TL + .8, -0.8), (TL + .8, TW + .8), (-0.8, TW + .8)], "#C9C1BB"),
         poly([(TL + .8, 3.8), (23, 3.8), (23, 5.4), (TL + .8, 5.4)], "#D9D1CB"),
         poly([(0, 0), (TL, 0), (TL, TW), (0, TW)], PURP2),
         poly([(X0, Y0), (X0 + CL, Y0), (X0 + CL, Y0 + CW), (X0, Y0 + CW)], PURP),
         poly([(mid - KZ, Y0), (mid + KZ, Y0), (mid + KZ, Y0 + CW), (mid - KZ, Y0 + CW)], KIT, ' fill-opacity=".85"'),
         pl([(X0, Y0), (X0 + CL, Y0), (X0 + CL, Y0 + CW), (X0, Y0 + CW), (X0, Y0)], "#fff"),
         pl([(mid - KZ, Y0), (mid - KZ, Y0 + CW)], "#fff"), pl([(mid + KZ, Y0), (mid + KZ, Y0 + CW)], "#fff"),
         pl([(X0, TW / 2), (mid - KZ, TW / 2)], "#fff"), pl([(mid + KZ, TW / 2), (X0 + CL, TW / 2)], "#fff")]
    # net
    o.append(line((mid, Y0 - .3, 0), (mid, Y0 - .3, .95), INK, 3) + line((mid, Y0 + CW + .3, 0), (mid, Y0 + CW + .3, .95), INK, 3))
    o.append(poly([(mid, Y0 - .3, .2), (mid, Y0 + CW + .3, .2), (mid, Y0 + CW + .3, .914), (mid, Y0 - .3, .914)], "#fff", f' fill-opacity=".45" stroke="{INK}" stroke-width="1"'))
    # fence 3 m around the area (back two sides drawn solid, front two light)
    for a, b in (((0, 0), (TL, 0)), ((0, 0), (0, TW))):
        o.append(poly([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], 3), (a[0], a[1], 3)], "#2C2140", ' fill-opacity=".22"'))
    for a, b in (((TL, 0), (TL, TW)), ((0, TW), (TL, TW))):
        o.append(poly([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], 3), (a[0], a[1], 3)], "#fff", ' fill-opacity=".12" stroke="#CFC6D8" stroke-width="1"'))
        n = 6
        for k in range(n + 1):
            x = a[0] + (b[0] - a[0]) * k / n
            y = a[1] + (b[1] - a[1]) * k / n
            o.append(line((x, y, 0), (x, y, 3), "#8C7A88", 1.4))
    # players and ball
    for (px, py, col) in ((X0 + 2.5, Y0 + 1.5, PINK), (X0 + 3.5, Y0 + 4.6, PINK), (X0 + CL - 3, Y0 + 1.8, "#6336F5"), (X0 + CL - 2.2, Y0 + 4.4, "#6336F5")):
        a, b = P(px, py, 0), P(px, py, 1.6)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="5" stroke-linecap="round"/><circle cx="{b[0]}" cy="{f(float(b[1])-6)}" r="6" fill="{col}"/>')
    bx, by = P(mid - 1.5, 3.2, 1.8)
    o.append(f'<circle cx="{bx}" cy="{by}" r="4.5" fill="{KIT}" stroke="{INK}" stroke-width="1.5"/>')
    for bx0 in (3, 11):
        o.append(poly([(bx0, TW + 1.6, .45), (bx0 + 3, TW + 1.6, .45), (bx0 + 3, TW + 2.1, .45), (bx0, TW + 2.1, .45)], "#C99A6B"))
    for (lx, ly) in ((-1.4, TW + 1.4), (TL + 1.4, -1.4)):
        a, b = P(lx, ly, 0), P(lx, ly, 6.5)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="3"/><rect x="{f(float(b[0])-9)}" y="{f(float(b[1])-3)}" width="18" height="6" rx="2" fill="{INK}"/>')
    for (tx, ty, r) in ((-3, 2, 1.4), (-2.6, 11, 1.6), (21, -2.5, 1.5), (21.5, 11, 1.3), (8, 13, 1.4)):
        a, b = P(tx, ty, 0), P(tx, ty, 2.6)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-310 -190 790 600", "Ilustracja: boisko do pickleballa 13,41 × 6,10 m z kuchnią przy siatce, ogrodzeniem 3 m, ławkami i oświetleniem", "".join(o))


# ---------- 2. the game ----------
def game():
    s = 40
    x0, y0 = 40, 30
    X, Y = x0 + (TL - CL) / 2 * s, y0 + (TW - CW) / 2 * s
    o = [f'<rect width="{f(TL*s+80)}" height="{f(TW*s+100)}" fill="#F4EEE8"/>', court(x0, y0, s)]
    sx, sy = X - 0.3 * s, Y + 4.6 * s          # server, right court
    rx, ry = X + CL * s - 1.2 * s, Y + 1.6 * s    # receiver, diagonal
    o.append(f'<path d="M{f(sx)} {f(sy)} Q {f(X+CL/2*s)} {f(Y-1.6*s)} {f(X+CL*s-2.8*s)} {f(Y+1.4*s)}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 6"/>')
    o.append(f'<circle cx="{f(X+CL*s-2.8*s)}" cy="{f(Y+1.4*s)}" r="7" fill="{KIT}" stroke="{INK}" stroke-width="2"/>')
    for (px, py, col, n) in ((sx, sy, PINK, "A"), (X + 2 * s, Y + 1.5 * s, PINK, "A"), (rx, ry, "#6336F5", "B"), (X + CL * s - 1.4 * s, Y + 4.5 * s, "#6336F5", "B")):
        o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="15" fill="{col}" stroke="#fff" stroke-width="3"/>' + text(px, py + 5, n, 13, 800, "#fff"))
    o.append(badge(sx, sy - 30, 1, PINK))
    o.append(badge(X + CL * s - 2.8 * s, Y + 1.4 * s - 28, 2))
    o.append(badge(X + CL / 2 * s, Y + CW * s + 0.3 * s + 22, 3))
    o.append(f'<rect x="{f(X+CL/2*s-180)}" y="{f(y0+TW*s+38)}" width="360" height="28" rx="14" fill="#fff"/>' + text(X + CL / 2 * s, y0 + TW * s + 57, "serwis po skosie · dwa odbicia · bez woleja w kuchni", 13, 800))
    return svg(f"0 0 {f(TL*s+80)} {f(TW*s+100)}", "Jak wygląda gra w pickleball: serwis od dołu po skosie, piłka musi odbić się raz po każdej stronie, w strefie przy siatce nie wolno grać z powietrza", "".join(o))


# ---------- 3. site plan (noise: 50 m) ----------
def site():
    o = ['<defs><marker id="arp7" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzp7" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="680" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="352" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(208, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(10):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 7.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzp7)"/>')
    o.append(f'<line x1="0" y1="{f(80+50*s)}" x2="640" y2="{f(80+50*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="620" width="640" height="60" fill="#9D948E"/><rect x="0" y="648" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 642, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(620-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzp7)"/>')
    # trees and shrubs as a green buffer between the houses and the courts
    for k in range(9):
        o.append(f'<circle cx="{40+k*70}" cy="{f(80+30*s)}" r="20" fill="#4F8A5B"/><circle cx="{34+k*70}" cy="{f(80+30*s-6)}" r="10" fill="#6AA672"/>')
    zx, zy = 210, 80 + 52 * s
    o.append(f'<rect x="{f(zx-6)}" y="{f(zy-6)}" width="{f(TL*s+12)}" height="{f(TW*s+12)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    o.append(court(zx, zy, s, lw=1.2))
    o.append(f'<rect x="{f(zx+TL*s+14)}" y="{f(zy+3.5*s)}" width="{f(640-zx-TL*s-14)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+3.5*s)} V 612" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arp7)"/>')
    o.append(f'<line x1="500" y1="84" x2="500" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arp7)" marker-end="url(#arp7)"/>' + text(510, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="460" y1="84" x2="460" y2="{f(80+50*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arp7)" marker-end="url(#arp7)"/>' + text(450, 80 + 40 * s, "50 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + TL / 2 * s, zy - 24, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 50 * s - 16, 3, "#6336F5"))
    o.append(badge(600, 80 + 30 * s, 4, "#4F8A5B"))
    o.append(badge(zx - 22, zy + TW / 2 * s, 5, "#C98E6B"))
    o.append(badge(560, zy + 4.4 * s, 6, MUTED))
    return svg("0 0 640 680", "Plan sytuacyjny boiska do pickleballa: min. 10 m od okien i ulicy, zalecane min. 50 m od okien ze względu na hałas, pas zieleni, ogrodzenie z osłoną akustyczną, dojście i dojazd służb", "".join(o))


# ---------- 4. four courts on a tennis court ----------
def zone():
    s = 17
    o = [f'<rect width="760" height="420" fill="#F4EEE8"/>']
    x0, y0 = 40, 40
    # tennis court footprint 36,58 × 18,29 m (120 × 60 ft): 2 × 2 pickleball areas 18,29 × 9,14 m
    for i in range(2):
        for j in range(2):
            o.append(court(x0 + i * TL * s, y0 + j * TW * s, s, lw=1.4))
    o.append(f'<rect x="{x0}" y="{y0}" width="{f(2*TL*s)}" height="{f(2*TW*s)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    o.append(dim_h(x0, x0 + 2 * TL * s, 22, "36,6 m (wymiar kortu tenisowego z wybiegami)", below=False))
    o.append(dim_v(x0 + 2 * TL * s + 20, y0, y0 + 2 * TW * s, "18,3 m"))
    return svg("0 0 760 420", "Cztery boiska do pickleballa na powierzchni jednego kortu tenisowego, ok. 36,6 × 18,3 m", "".join(o))


# ---------- 5, 6. types ----------
def type_view(total, s, ll, lw_):
    L, W = total
    o = [court(50, 30, s, total=total, lw=1.6), dim_h(50, 50 + L * s, 30 + W * s + 22, ll), dim_v(50 + L * s + 22, 30, 30 + W * s, lw_)]
    return svg(f"0 0 {f(L*s+130)} {f(W*s+70)}", f"Schemat boiska do pickleballa z wybiegami {ll} × {lw_}", "".join(o))


# ---------- 7. net ----------
def net():
    s, g = 90, 230
    a, b = 140, 140 + 6.71 * s
    o = [f'<rect x="0" y="{g}" width="880" height="30" fill="{PURP2}"/><rect x="{f(a+0.3*s)}" y="{g}" width="{f(CW*s)}" height="5" fill="{PURP}"/>']
    o.append(f'<rect x="{f(a-6)}" y="{f(g-0.95*s)}" width="12" height="{f(0.95*s)}" fill="{INK}"/><rect x="{f(b-6)}" y="{f(g-0.95*s)}" width="12" height="{f(0.95*s)}" fill="{INK}"/>')
    top = f"M{f(a)} {f(g-0.914*s)} Q {f((a+b)/2)} {f(g-0.814*s)} {f(b)} {f(g-0.914*s)}"
    o.append(f'<path d="{top} L {f(b)} {f(g-0.2*s)} L {f(a)} {f(g-0.2*s)} Z" fill="#E2DCD5" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<path d="{top}" fill="none" stroke="#fff" stroke-width="5"/>')
    o.append(dim_v(a - 20, g - 0.914 * s, g, "0,914 m", right=False))
    o.append(dim_v((a + b) / 2 + 20, g - 0.864 * s, g, "0,864 m"))
    o.append(dim_h(a, b, 30, "6,71 m między słupkami", below=False))
    o.append(dim_h(a + 0.3 * s, a + (0.3 + CW) * s, g + 44, "6,10 m szerokość boiska"))
    return svg("0 0 880 320", "Siatka do pickleballa: 0,914 m przy słupkach, 0,864 m pośrodku, słupki 0,30 m za liniami bocznymi", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grp8" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agp8" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grp8)"/>',
         '<rect x="20" y="272" width="860" height="28" fill="url(#agp8)"/>',
         '<rect x="20" y="258" width="860" height="14" fill="#55504D"/>',
         f'<rect x="20" y="254" width="860" height="4" fill="{PURP}"/>']
    # net post in sleeve
    o.append('<rect x="400" y="258" width="60" height="90" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="424" y="258" width="12" height="60" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="425" y="150" width="10" height="160" fill="{INK}"/>')
    o.append(f'<rect x="435" y="158" width="200" height="66" fill="#E2DCD5" stroke="{INK}" stroke-width="1.2"/><line x1="435" y1="158" x2="635" y2="158" stroke="#fff" stroke-width="4"/>')
    # fence with acoustic panel at the edge
    o.append('<rect x="750" y="258" width="60" height="100" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="774" y="30" width="10" height="280" fill="{INK}"/><rect x="784" y="40" width="14" height="220" fill="#2C2140" fill-opacity=".75"/>')
    o.append(f'<line x1="120" y1="242" x2="220" y2="242" stroke="{MUTED}" stroke-width="1.5"/>' + text(170, 234, "spadek 0,5–1%", 12, 800, MUTED))
    for (x, y, n) in ((430, 130, 1), (460, 330, 2), (830, 120, 3), (830, 330, 4), (300, 246, 5), (300, 266, 6), (300, 288, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój: słupek siatki w tulei, ogrodzenie z osłoną akustyczną, nawierzchnia akrylowa na asfaltobetonie i podbudowie", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="cone7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%110+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="150" y="258" width="600" height="6" fill="{PURP}"/>')
    for (px, dirn) in ((150, 1), (750, -1)):
        o.append(f'<polygon points="{px+dirn*14},50 {450-dirn*120},258 {450+dirn*300},258" fill="url(#cone7)"/>')
        o.append(f'<rect x="{px-3}" y="46" width="6" height="214" fill="#8C7A88"/><rect x="{px-14 if dirn>0 else px-6}" y="42" width="20" height="9" rx="2" fill="#FFE57A"/>')
    o.append(f'<rect x="447" y="{f(258-0.95*40)}" width="6" height="{f(0.95*40)}" fill="{INK}"/>')
    o.append(f'<rect x="{f(450-50)}" y="200" width="100" height="22" rx="11" fill="{LIME}"/>' + text(450, 215, "ok. 200 lx", 12, 800))
    o.append(text(150, 34, "6–8 m", 13, 800, "#fff") + text(750, 34, "6–8 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie boiska do pickleballa: słupy 6–8 m po obu stronach, ok. 200 lx jak przy tenisie rekreacyjnym", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Samo boisko ma 13,41 × 6,10 m. Z wybiegami minimum to ok. 18,3 × 9,1 m (ok. 170 m²), a wygodniej ok. 19,5 × 10,4 m (ok. 200 m²). Na powierzchni jednego kortu tenisowego mieszczą się cztery boiska."),
    ("Czy pickleball jest głośny?", "Tak. Uderzenie twardej rakietki w plastikową piłkę daje ostry, powtarzalny dźwięk, który niesie się dalej niż gra w kosza czy piłkę. W USA gminy wymagają zwykle 45–75 m odstępu od domów. Zalecamy min. 50 m od okien mieszkań, a bliżej osłony akustyczne i pas zieleni."),
    ("Czy można grać na korcie tenisowym?", "Tak. Na korcie tenisowym można dorysować linie pickleballa innym kolorem i używać przenośnych siatek. Na powierzchni jednego kortu mieszczą się cztery boiska do pickleballa."),
    ("Jaka nawierzchnia jest najlepsza?", "Twarda i równa, jak na korcie tenisowym: nawierzchnia akrylowa na asfaltobetonie albo betonie. Piłka odbija się równo, a nawierzchnię łatwo utrzymać. Kuchnię przy siatce zwykle maluje się innym kolorem."),
    ("Ile osób gra?", "Najczęściej dwie pary, dwa na dwa, ale można też grać jeden na jednego. Wystarczą rakietki i plastikowa piłka z otworami."),
    ("Czy jest norma dla takiego boiska?", "Wymiary boiska i siatki opisują przepisy USA Pickleball, które stosują też federacje w Europie. Urządzenia ogólnodostępne warto dobierać według PN-EN 15312, nawierzchnie syntetyczne według PN-EN 14877, oświetlenie według PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Dzieci, dorośli, seniorzy", "Gra rodzinna i towarzyska. Mało biegania, więc chętnie grają też osoby starsze."),
        ("Próg wejścia", 1, "Bardzo niski", "Zasady poznaje się w kilka minut. Wystarczą rakietki i plastikowa piłka."),
        ("Infrastruktura", 3, "Nawierzchnia, siatka, ogrodzenie", "Twarda nawierzchnia z liniami, siatka na słupkach i ogrodzenie ok. 3 m."),
        ("Sezon", None, "Większość roku", "Gra przy suchej pogodzie. Lekka piłka jest wrażliwa na wiatr."),
        ("Hałas", 5, "Wysoki", "Ostre, powtarzalne uderzenia rakietki w piłkę. To główny powód skarg sąsiadów: lokalizacja jest kluczowa."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy siatki i słupków, czyszczenie nawierzchni, odnawianie linii co kilka lat."),
        ("Krajobraz", 2, "Obiekt niski", "Boisko jest płaskie. Widoczne są ogrodzenie i słupy oświetlenia."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 170–200 m² nieprzepuszczalnej nawierzchni na jedno boisko. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 5, "Wysoka", "Gra międzypokoleniowa, ligi osiedlowe, zajęcia dla seniorów, szybka integracja nowych graczy.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Pickleball", "item": URL}]},
    {"@type": "Article", "headline": "Pickleball — karta sportu: boisko, wymiary, hałas, lokalizacja",
     "description": "Karta sportu: pickleball. Boisko 13,41 × 6,10 m, kuchnia 2,13 m, siatka 0,914 / 0,864 m, nawierzchnia z wybiegami od 18,3 × 9,1 m, hałas i odległości od okien, nawierzchnia, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Pickleball"}, "dateModified": "2026-12-02"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Pickleball</p>
<p class="gsp-badge"><b>07</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Pickleball.</h1>
<div class="gsp-herogrid"><div><p class="lead">Gra rakietkowa na małym boisku, coś pomiędzy tenisem, badmintonem i tenisem stołowym. Gra się twardą rakietką i lekką plastikową piłką z otworami, najczęściej dwa na dwa. Zasady są proste, a biegania mało, więc razem grają dzieci, dorośli i seniorzy.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>2 na 2<small>albo 1 na 1</small></dd></div><div><dt>Boisko</dt><dd>13,41 × 6,10 m<small>44 × 20 stóp</small></dd></div><div><dt>Siatka</dt><dd>0,91 m<small>przy słupkach, 0,86 m pośrodku</small></dd></div><div><dt>Teren</dt><dd>od 170 m²<small>nawierzchnia od 18,3 × 9,1 m</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Serwuje się od dołu, po skosie, na pole serwisowe rywala za kuchnią. Po serwisie piłka musi odbić się raz po każdej stronie, dopiero potem wolno grać z powietrza. Przy siatce jest strefa 2,13 m, nazywana kuchnią: stojąc w niej, nie wolno odbijać piłki z powietrza. Dlatego przy siatce gra się krótkimi, miękkimi zagraniami. Gra toczy się zwykle do 11 punktów, wygrywa się różnicą dwóch.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Jak wygląda gra.</b> Serwis od dołu po skosie (1), piłka odbija się raz po stronie odbierającego (2), a w kuchni przy siatce (3) nie wolno grać z powietrza.</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Boisko pojedyncze</b> z wybiegami ma od 18,3 × 9,1 m. <b>Zespół boisk</b> to zwykle 2–4 boiska obok siebie, rozdzielone niskimi siatkami albo ogrodzeniem: na powierzchni jednego kortu tenisowego mieszczą się cztery. Linie pickleballa można też dorysować na istniejącym korcie albo boisku wielofunkcyjnym.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest boisko, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie je zbudować.</h2><p>Boisko jest małe, ale głośne. Najważniejsza decyzja to odległość od okien.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Boisko stoi daleko od zabudowy, min. 50 m od okien mieszkań, za pasem drzew i krzewów. Ogrodzenie od strony budynków ma osłonę akustyczną. Prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Boisko z wybiegami od 18,3 × 9,1 m, ogrodzenie ok. 3 m", "Strefa bez boiska: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: min. 50 m od okien mieszkań (hałas)", "Pas drzew i krzewów między zabudową a boiskiem", "Ogrodzenie z osłoną akustyczną od strony budynków", "Utwardzone dojście i dojazd służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["ośrodki sportu i rekreacji, kompleksy kortów", "istniejące korty tenisowe i boiska wielofunkcyjne: dodatkowe linie i przenośne siatki", "parki, z dala od zabudowy, z wyjątkiem parków historycznych", "tereny przy szkołach, jeśli boisko stoi daleko od okien sąsiadów", "strefy sportu przy ruchliwych ulicach i terenach usługowych, gdzie tło hałasu jest wyższe", "hale i zadaszenia: gra przez cały rok i mniejszy hałas na zewnątrz"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca bliżej niż ok. 50 m od okien mieszkań, szpitali i domów opieki bez osłon akustycznych", "podwórka i dziedzińce otoczone budynkami: dźwięk odbija się od ścian", "parki historyczne, polany parkowe i miejsca ciszy", "miejsca pod koronami drzew: liście i owoce robią nawierzchnię śliską"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują boisko z wybiegami. Do tego dochodzi dojście i miejsce na ławki.</p></div>
<dl class="gsp-area"><div><dt>Jedno boisko</dt><dd>170 m²<small>minimum 18,3 × 9,1 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:25%"></i></div></div><div><dt>Jedno boisko, zalecane</dt><dd>200 m²<small>ok. 19,5 × 10,4 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:30%"></i></div></div><div><dt>Cztery boiska</dt><dd>670 m²<small>ok. 36,6 × 18,3 m, jak kort tenisowy</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Cztery boiska na powierzchni kortu tenisowego, ok. 36,6 × 18,3 m.</b> Każde boisko ma własne wybiegi. Między boiskami warto postawić niskie siatki, żeby piłki nie wpadały na sąsiednie pole.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś boiska najlepiej z północy na południe, żeby niskie słońce nie świeciło w oczy", "miejsce osłonięte od wiatru: lekka piłka łatwo zmienia tor", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 50 m od okien mieszkań; w USA gminy wymagają zwykle 45–75 m", "przy bliższej zabudowie osłony akustyczne ok. 3 m na ogrodzeniu od strony budynków", "pas drzew i krzewów między boiskiem a zabudową", "godziny gry ustalone w regulaminie, bez gry późnym wieczorem przy zabudowie"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Boisko jest płaskie, ale ogrodzenie i osłony są widoczne. Warto dobrać ich kolor do otoczenia.", "Jeśli boisko leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do boiska musi dojechać pogotowie i inne służby.", "Kilka boisk obok siebie tworzy miejsce na ligi i turnieje: wtedy warto zaplanować ławki i zadaszenie."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Nawierzchnia boiska nie przepuszcza wody, więc woda musi spłynąć. Wystarcza spadek ok. 0,5–1% w jednym kierunku, w stronę trawnika albo odwodnienia liniowego. Asfaltobeton i beton potrzebują nośnej podbudowy. Kałuże są uciążliwe, bo lekka piłka w nich gaśnie, a mokra nawierzchnia jest śliska.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry boiska.</h2><p>Wymiary boiska i siatki według przepisów USA Pickleball. Wielkość wybiegów zależy od tego, ile jest miejsca.</p></div>
<div class="gsp-types"><article><figure>{type_view((TL, TW), 22, "18,3 m", "9,1 m")}</figure><div class="tx"><p class="k">Typ I</p><h3>Boisko, minimum</h3><p class="sub">osiedle, park, szkoła</p><dl><div><dt>Pole gry</dt><dd>13,41 × 6,10 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>18,29 × 9,14 m (60 × 30 stóp)</dd></div><div><dt>Kuchnia przy siatce</dt><dd>2,13 m z każdej strony</dd></div><div><dt>Linie</dt><dd>5 cm, białe</dd></div><div><dt>Źródło</dt><dd>USA Pickleball, Studio Gamefields</dd></div></dl></div></article><article><figure>{type_view((19.51, 10.36), 20.6, "19,5 m", "10,4 m")}</figure><div class="tx"><p class="k">Typ II</p><h3>Boisko, zalecane</h3><p class="sub">ośrodki sportu, ligi i turnieje</p><dl><div><dt>Pole gry</dt><dd>13,41 × 6,10 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>19,51 × 10,36 m (64 × 34 stopy)</dd></div><div><dt>Ogrodzenie</dt><dd>ok. 3 m</dd></div><div><dt>Między boiskami</dt><dd>niskie siatki rozdzielające</dd></div><div><dt>Źródło</dt><dd>zalecenia obiektowe, Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{net()}<figcaption><b>Siatka.</b> Wysokość 0,914 m przy słupkach i 0,864 m pośrodku. Słupki stoją 0,30 m za liniami bocznymi, więc siatka ma ok. 6,7 m długości.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary boiska, linii i siatki opisują przepisy USA Pickleball, które stosują też federacje w Europie. Dla boisk do pickleballa nie ma osobnej normy PN-EN. Urządzenia ogólnodostępne warto dobierać według PN-EN 15312 (ogólnodostępne urządzenia sportowe), nawierzchnie syntetyczne opisuje PN-EN 14877, a oświetlenie obiektów sportowych PN-EN 12193. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak je wykonać.</h2><p>Równa nawierzchnia jak na korcie, stabilna siatka i ogrodzenie, które zatrzyma piłkę i część dźwięku.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez słupek siatki i ogrodzenie.</b> Słupek stoi w tulei w fundamencie. Ogrodzenie od strony zabudowy ma osłonę akustyczną.</figcaption>{leg(["Siatka na słupkach, 0,914 m przy słupkach", "Fundament z tuleją na słupek, pokrywa równo z nawierzchnią", "Ogrodzenie ok. 3 m z osłoną akustyczną od strony budynków", "Fundament słupka ogrodzenia", "Nawierzchnia akrylowa z liniami", "Warstwa nośna: asfaltobeton albo beton", "Podbudowa z kruszywa na zagęszczonym gruncie"])}</figure>
<div class="gsp-txt"><div><h3>Siatka i ogrodzenie</h3>{ul(["Słupki stałe w tulejach albo przenośna siatka, gdy linie są dorysowane na korcie.", "Ogrodzenie ok. 3 m z siatki, z furtką; między boiskami niskie siatki rozdzielające.", "Osłony akustyczne mocowane do ogrodzenia od strony zabudowy obniżają hałas o ok. 5–12 dB, ale nie zastąpią odległości.", "Osłony muszą sięgać wysoko: piłkę uderza się od samej nawierzchni do ok. 2,5 m."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Akryl na asfaltobetonie albo betonie, jak na korcie tenisowym: równe odbicie i łatwe utrzymanie.", "Nawierzchnia z drobnym kruszywem w farbie: piłka nie ślizga się, a stopy mają pewny chwyt.", "Płyty modułowe z tworzywa: szybki montaż, także na wydarzenia.", "Nie sztuczna trawa, kostka ani żwir: lekka piłka odbija się nierówno."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Spadek ok. 0,5–1% w jednym kierunku, bez zastoisk wody.", "Odwodnienie liniowe przy krawędzi albo spływ na trawnik.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka i linie</h3>{ul(["Pole gry, kuchnia i wybiegi zwykle w trzech kolorach, żeby od razu było widać strefy.", "Linie białe, 5 cm. Na korcie tenisowym linie pickleballa w innym kolorze niż tenisowe.", "Grafika na wybiegach jest możliwa; pole gry lepiej zostawić czytelne."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Boisko to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie boiska.</b> Słupy 6–8 m po obu stronach boiska. Mała, szybka piłka wymaga więcej światła niż gra w kosza: ok. 200 lx, jak przy tenisie rekreacyjnym.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 200 lx, równomierność ok. 0,6, jak przy tenisie rekreacyjnym (PN-EN 12193).", "Słupy 6–8 m wzdłuż dłuższych boków, oprawy bez oślepiania graczy i sąsiadów.", "Sterowanie czasowe: przy zabudowie gra wieczorem tylko do ustalonej godziny."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki przy furtce dla czekających: przy pickleballu pary często się zmieniają.", "Tablica z kolejką i zasadami gry, poidełko, kosze na śmieci, stojaki rowerowe.", "Zadaszenie albo cień przy ławkach: grają też seniorzy."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Gęsty pas drzew i krzewów od strony zabudowy: osłania przed wiatrem i wizualnie zasłania boisko.", "Bez drzew nad nawierzchnią.", "Trawnik albo ogród deszczowy przy krawędzi może przyjmować wodę spływającą z boiska."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów USA Pickleball i wytycznych dotyczących hałasu stosowanych przez gminy w USA. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 2.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o boiskach do pickleballa.</p></div><ul class="gfb-next"><li><a href="/boisko-do-pickleballa/"><i>Oferta</i><b>Boisko do pickleballa</b><span>18,3 × 9,1 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/teqball/"><i>Karta sportu 05</i><b>Teqball</b><span>Cicha gra przy stole, mało miejsca.</span></a></li><li><a href="/karty-sportow/boisko-wielofunkcyjne/"><i>Karta sportu 06</i><b>Boisko wielofunkcyjne</b><span>Koszykówka i siatkówka na jednej nawierzchni.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "pickleball.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat boiska do pickleballa: 13,41 × 6,10 m, kuchnia 2,13 m przy siatce",
           f'<rect x="41" y="66" width="{f(TL*13+10)}" height="{f(TW*13+10)}" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>' + court(46, 71, 13, lw=1.6)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="44" x2="{f(46+TL*13)}" y2="44"/><line x1="46" y1="38" x2="46" y2="50"/><line x1="{f(46+TL*13)}" y1="38" x2="{f(46+TL*13)}" y2="50"/></g>'
           + text(46 + TL * 13 / 2, 34, "18,3 × 9,1 m", 15, 800))
(HERE / "pickleball-tile.svg").write_text(TILE, encoding="utf-8")
print("pickleball.html", len(PAGE))
