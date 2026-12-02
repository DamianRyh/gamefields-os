#!/usr/bin/env python3
"""Karta sportu 11: Futsal (2.12.2026).

Same layout as the other cards (cards_common.py). Facts: FIFA Futsal Laws of the Game (pitch 25–42 × 16–25 m,
international 38–42 × 20–25 m, penalty area of quarter circles r 6 m from the posts joined by a 3,16 m line,
penalty mark 6 m, second penalty mark 10 m, centre circle r 3 m, substitution zones 5 m long, goals 3 × 2 m, lines
8 cm) and the Studio catalogue (futsal: pole 40 × 20 m, nawierzchnia 44 × 24 m, akryl). Handball uses the same
40 × 20 m court and 3 × 2 m goals (PN-EN 749). The school court, distances and lighting are Gamefields
recommendations and labelled as such.

Output: futsal.html (page /karty-sportow/futsal/, parent 5531) and futsal-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/futsal"
URL = "https://www.gamefields.eu/" + SLUG + "/"
FG, FRUN, FZONE = "#2E7068", "#245E58", "#D8FF77"


def arc_pts(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


def court(x0, y0, s, L=40.0, W=20.0, run=2.0, lw=2.0, goals=True):
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f((L+2*run)*s)}" height="{f((W+2*run)*s)}" fill="{FRUN}"/>']
    X, Y = x0 + run * s, y0 + run * s
    cy = Y + W / 2 * s
    st = f'stroke="#fff" stroke-width="{lw}" fill="none"'
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L*s)}" height="{f(W*s)}" fill="{FG}"/>')
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        ex = X if side == 0 else X + L * s
        p1, p2 = cy - 1.5 * s, cy + 1.5 * s
        # penalty area: quarter circles r 6 m around each post, joined by a 3,16 m line (the posts are 3 m apart)
        a_top = arc_pts(ex, p1, 6 * s, -math.pi / 2, 0, 16) if side == 0 else arc_pts(ex, p1, 6 * s, -math.pi / 2, -math.pi, 16)
        a_bot = arc_pts(ex, p2, 6 * s, 0, math.pi / 2, 16) if side == 0 else arc_pts(ex, p2, 6 * s, math.pi, math.pi / 2, 16)
        pts = a_top + a_bot
        o.append(f'<polygon points="{" ".join(f"{f(a)},{f(b)}" for a, b in pts)}" fill="{FZONE}" fill-opacity=".18"/>')
        o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" {st}/>')
        for d in (6, 10):
            o.append(f'<circle cx="{f(ex+sg*d*s)}" cy="{f(cy)}" r="{f(max(1.8, .12*s))}" fill="#fff"/>')
        if goals:
            o.append(f'<rect x="{f(ex - (1.0*s if side == 0 else 0))}" y="{f(p1)}" width="{f(1.0*s)}" height="{f(3*s)}" fill="#fff" fill-opacity=".35" stroke="#fff" stroke-width="{lw}"/>')
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L*s)}" height="{f(W*s)}" {st}/>')
    o.append(f'<line x1="{f(X+L/2*s)}" y1="{f(Y)}" x2="{f(X+L/2*s)}" y2="{f(Y+W*s)}" {st}/><circle cx="{f(X+L/2*s)}" cy="{f(cy)}" r="{f(3*s)}" {st}/>')
    for d in (-10, -5, 5, 10):
        xx = X + (L / 2 + d) * s
        o.append(f'<line x1="{f(xx)}" y1="{f(Y+W*s-0.4*s)}" x2="{f(xx)}" y2="{f(Y+W*s+0.4*s)}" stroke="#fff" stroke-width="{lw}"/>')
    return "".join(o)


# ---------- 1. hero ----------
def hero():
    s = 8.6
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.6: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    o = [poly([(-8, -7), (52, -7), (52, 33), (-8, 33)], GRASS),
         poly([(-2, -2), (46, -2), (46, 26), (-2, 26)], "#C9C1BB"),
         poly([(46, 11), (52, 11), (52, 13), (46, 13)], "#D9D1CB"),
         poly([(0, 0), (44, 0), (44, 24), (0, 24)], FRUN),
         poly([(2, 2), (42, 2), (42, 22), (2, 22)], FG),
         pl([(2, 2), (42, 2), (42, 22), (2, 22), (2, 2)], "#fff", 1.8), pl([(22, 2), (22, 22)], "#fff")]
    o.append(pl([(22 + 3 * math.cos(t / 24 * 2 * math.pi), 12 + 3 * math.sin(t / 24 * 2 * math.pi)) for t in range(25)], "#fff"))
    for side in (0, 1):
        ex, sg = (2, 1) if side == 0 else (42, -1)
        top = [(ex + sg * 6 * math.sin(t / 12 * math.pi / 2), 10.5 - 6 * math.cos(t / 12 * math.pi / 2)) for t in range(13)]
        bot = [(ex + sg * 6 * math.sin(t / 12 * math.pi / 2), 13.5 + 6 * math.cos(t / 12 * math.pi / 2)) for t in range(13)]
        pts = top + list(reversed(bot))
        o.append(poly(pts, FZONE, ' fill-opacity=".2"') + pl(pts, "#fff"))
        gx = ex - sg * 1.0
        o.append(line((ex, 10.5, 0), (ex, 10.5, 2), "#fff", 3) + line((ex, 13.5, 0), (ex, 13.5, 2), "#fff", 3) + line((ex, 10.5, 2), (ex, 13.5, 2), "#fff", 3))
        o.append(poly([(gx, 10.5, 0), (gx, 13.5, 0), (ex, 13.5, 2), (ex, 10.5, 2)], "#fff", ' fill-opacity=".25"'))
    for xx in (-1.2, 45.2):
        o.append(poly([(xx, 0, 0), (xx, 24, 0), (xx, 24, 5), (xx, 0, 5)], "#fff", ' fill-opacity=".14" stroke="#CFC6D8" stroke-width="1"'))
        for yy in range(0, 25, 4):
            o.append(line((xx, yy, 0), (xx, yy, 5), "#8C7A88", 1.5))
    for (px, py, col) in ((10, 8, PINK), (14, 16, PINK), (18, 11, PINK), (27, 9, "#6336F5"), (31, 15, "#6336F5"), (40, 12, "#6336F5"), (4, 12, PINK)):
        a, b = P(px, py, 0), P(px, py, 1.8)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/><circle cx="{b[0]}" cy="{f(float(b[1])-5)}" r="5" fill="{col}"/>')
    bx, by = P(21, 13, 0.3)
    o.append(f'<circle cx="{bx}" cy="{by}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
    for bx0 in (14, 25):
        o.append(poly([(bx0, 26.6, .45), (bx0 + 4, 26.6, .45), (bx0 + 4, 27.2, .45), (bx0, 27.2, .45)], "#C99A6B"))
    for (lx, ly) in ((-3, -3), (-3, 27), (47, -3), (47, 27), (22, -3), (22, 27)):
        a, b = P(lx, ly, 0), P(lx, ly, 10)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="2.4"/><rect x="{f(float(b[0])-8)}" y="{f(float(b[1])-3)}" width="16" height="5" rx="2" fill="{INK}"/>')
    for (tx, ty, r) in ((-6, 5, 3.2), (-6, 20, 3.6), (50, -4, 3.2), (50, 28, 3.0), (18, 31, 3.0), (34, 31, 2.8)):
        a, b = P(tx, ty, 0), P(tx, ty, 5.5)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-300 -200 760 600", "Ilustracja: boisko do futsalu 40 × 20 m z bramkami 3 × 2 m, polami karnymi, piłkochwytami, ławkami i oświetleniem", "".join(o))


# ---------- 2. lines ----------
def game():
    s = 14
    x0, y0 = 30, 20
    X, Y = x0 + 2 * s, y0 + 2 * s
    o = [f'<rect width="{f(44*s+60)}" height="{f(24*s+80)}" fill="#F4EEE8"/>', court(x0, y0, s)]
    for (x, y, n) in ((X + 4.5 * s, Y + 2.6 * s, 1), (X + 6 * s, Y + 10 * s - 20, 2), (X + 10 * s, Y + 10 * s - 20, 3), (X + 20 * s + 3 * s + 14, Y + 6 * s, 4), (X + 15 * s, Y + 20 * s + 24, 5), (X - 1.4 * s, Y + 10 * s - 30, 6)):
        o.append(badge(x, y, n))
    o.append(f'<rect x="{f(x0+22*s-190)}" y="{f(y0+24*s+22)}" width="380" height="28" rx="14" fill="#fff"/>' + text(x0 + 22 * s, y0 + 24 * s + 41, "pole 40 × 20 m · bramki 3 × 2 m · 5 na 5", 13, 800))
    return svg(f"0 0 {f(44*s+60)} {f(24*s+80)}", "Linie boiska do futsalu: pole karne z ćwiartek koła 6 m, punkty karne 6 m i 10 m, koło środkowe 3 m, strefy zmian 5 m, bramki 3 × 2 m", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="arfu" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzfu" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="680" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="452" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(258, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(13):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 8.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzfu)"/>')
    o.append(f'<line x1="0" y1="{f(80+25*s)}" x2="640" y2="{f(80+25*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="620" width="640" height="60" fill="#9D948E"/><rect x="0" y="648" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 642, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(620-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzfu)"/>')
    zx, zy = 70, 80 + 27 * s
    o.append(f'<rect x="{f(zx-8)}" y="{f(zy-8)}" width="{f(44*s+16)}" height="{f(24*s+16)}" fill="#C9C1BB"/>')
    o.append(court(zx, zy, s, lw=1.2))
    for xx in (zx - 5, zx + 44 * s + 5):
        o.append(f'<line x1="{f(xx)}" y1="{f(zy-5)}" x2="{f(xx)}" y2="{f(zy+24*s+5)}" stroke="{INK}" stroke-width="3" stroke-dasharray="2 3"/>')
    o.append(f'<rect x="{f(zx+44*s+12)}" y="{f(zy+11*s)}" width="{f(640-zx-44*s-12)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+11*s)} V 612" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arfu)"/>')
    for (tx, ty, r) in ((560, 200, 22), (600, 290, 20)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="520" y1="84" x2="520" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arfu)" marker-end="url(#arfu)"/>' + text(530, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="490" y1="84" x2="490" y2="{f(80+25*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arfu)" marker-end="url(#arfu)"/>' + text(480, 80 + 20 * s, "25 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 22 * s, zy - 22, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 25 * s - 14, 3, "#6336F5"))
    o.append(badge(zx - 5, zy - 22, 4, "#C98E6B"))
    o.append(badge(560, zy + 12 * s - 18, 5, MUTED))
    o.append(badge(600, 585, 6, ORANGE))
    return svg("0 0 640 680", "Plan sytuacyjny boiska do futsalu: min. 10 m od okien i ulicy, zalecane 25 m od okien, piłkochwyty za bramkami, dojście i dojazd służb", "".join(o))


# ---------- 4. with stands ----------
def zone():
    s = 13
    o = [f'<rect width="760" height="460" fill="{GRASS}"/>', f'<rect x="30" y="30" width="{f(44*s+20)}" height="{f(32*s)}" fill="#C9C1BB"/>', court(40, 40, s, lw=1.5)]
    for r in range(3):
        o.append(f'<rect x="60" y="{f(40+24*s+14+r*24)}" width="{f(44*s-40)}" height="16" fill="#B8B0AA" stroke="{INK}" stroke-width="1.2"/>')
    o.append(dim_h(30, 30 + 44 * s + 20, 18, "ok. 46 m", below=False))
    o.append(dim_v(30 + 44 * s + 40, 30, 30 + 32 * s, "ok. 32 m"))
    return svg("0 0 760 460", "Boisko do futsalu 44 × 24 m z trzema rzędami stopni dla kibiców, ok. 46 × 32 m", "".join(o))


# ---------- 5, 6. types ----------
def type_view(L, W, run, s, ll, lw_):
    TLs, TWs = L + 2 * run, W + 2 * run
    return svg(f"0 0 {f(TLs*s+130)} {f(TWs*s+70)}", f"Schemat boiska do futsalu z wybiegami {ll} × {lw_}",
               court(50, 30, s, L=L, W=W, run=run, lw=1.4) + dim_h(50, 50 + TLs * s, 30 + TWs * s + 22, ll) + dim_v(50 + TLs * s + 22, 30, 30 + TWs * s, lw_))


# ---------- 7. goal ----------
def goal():
    s, g = 100, 280
    cx = 300
    o = ['<defs><pattern id="netfu" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0 0L10 10M10 0L0 10" stroke="#8C7A88" stroke-width=".8"/></pattern></defs>',
         f'<rect x="0" y="{g}" width="760" height="30" fill="{FRUN}"/><rect x="0" y="{g}" width="760" height="5" fill="{FG}"/>']
    o.append(f'<rect x="{f(cx-1.5*s)}" y="{f(g-2*s)}" width="{f(3*s)}" height="{f(2*s)}" fill="url(#netfu)"/>')
    o.append(f'<path d="M{f(cx-1.5*s)} {g} V {f(g-2*s)} H {f(cx+1.5*s)} V {g}" fill="none" stroke="#fff" stroke-width="8"/>')
    o.append(f'<path d="M{f(cx-1.5*s)} {g} V {f(g-2*s)} H {f(cx+1.5*s)} V {g}" fill="none" stroke="{INK}" stroke-width="2"/>')
    for x in (cx - 1.5 * s, cx + 1.5 * s):
        o.append(f'<rect x="{f(x-14)}" y="{g-6}" width="28" height="12" fill="{ORANGE}"/>')
    o.append(dim_h(cx - 1.5 * s, cx + 1.5 * s, g - 2 * s - 24, "3 m (wewnątrz)", below=False))
    o.append(dim_v(cx + 1.5 * s + 30, g - 2 * s, g, "2 m"))
    o.append(text(cx, g + 24, "kotwy albo obciążenie przeciw przewróceniu", 12, 800, "#fff"))
    o.append(text(600, 120, "piłka nr 4", 14, 800) + text(600, 140, "o małym odbiciu", 12, 700, MUTED))
    o.append(f'<circle cx="600" cy="80" r="20" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M590 72 L600 66 L610 72 L606 84 L594 84 Z" fill="{INK}"/>')
    return svg("0 0 760 320", "Bramka do futsalu: 3 × 2 m w świetle, kotwiona albo obciążona przeciw przewróceniu, piłka nr 4", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grfu" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agfu" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grfu)"/>',
         '<rect x="20" y="272" width="860" height="28" fill="url(#agfu)"/>',
         '<rect x="20" y="258" width="860" height="14" fill="#55504D"/>',
         f'<rect x="20" y="254" width="860" height="4" fill="{FG}"/>']
    o.append(f'<path d="M300 254 V 54 H 340" fill="none" stroke="#fff" stroke-width="10"/><path d="M300 254 V 54 H 340" fill="none" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<path d="M340 54 L 400 120 L 400 254" fill="none" stroke="#8C7A88" stroke-width="2" stroke-dasharray="5 4"/>')
    o.append(f'<rect x="290" y="254" width="20" height="40" fill="#B8B0AA" stroke="{INK}" stroke-width="1.2"/>')
    o.append('<rect x="720" y="258" width="50" height="100" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="740" y="20" width="10" height="290" fill="{INK}"/><rect x="750" y="28" width="6" height="226" fill="url(#agfu)" opacity=".4"/>')
    o.append(f'<line x1="480" y1="242" x2="580" y2="242" stroke="{MUTED}" stroke-width="1.5"/>' + text(530, 234, "spadek 0,5–1%", 12, 800, MUTED))
    for (x, y, n) in ((300, 34, 1), (290, 320, 2), (790, 110, 3), (790, 330, 4), (160, 246, 5), (160, 266, 6), (160, 288, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój: bramka zakotwiona w tulei, piłkochwyt na fundamencie, nawierzchnia akrylowa na asfaltobetonie i podbudowie", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="conefu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%110+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="40" y="258" width="820" height="6" fill="{FG}"/>')
    for px in (40, 310, 590, 860):
        dirn = 1 if px < 450 else -1
        o.append(f'<polygon points="{px},34 {px+dirn*30},258 {px+dirn*280},258" fill="url(#conefu)" opacity=".8"/>')
        o.append(f'<rect x="{px-3}" y="30" width="6" height="230" fill="#8C7A88"/><rect x="{px-10}" y="26" width="20" height="9" rx="2" fill="#FFE57A"/>')
    for gx in (80, 820):
        o.append(f'<path d="M{gx} 258 V 238 H {gx+(30 if gx < 450 else -30)} V 258" fill="none" stroke="#fff" stroke-width="3"/>')
    o.append(f'<rect x="{f(450-45)}" y="222" width="90" height="22" rx="11" fill="{LIME}"/>' + text(450, 237, "ok. 75 lx", 12, 800))
    o.append(text(40, 18, "10–12 m", 13, 800, "#fff", "start"))
    return svg("0 0 900 300", "Oświetlenie boiska do futsalu: cztery do sześciu słupów 10–12 m wzdłuż dłuższych boków, ok. 75 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Boisko meczowe ma 40 × 20 m, a z wybiegiem 2 m wokół nawierzchnia ma 44 × 24 m, czyli ok. 1060 m². Przepisy dopuszczają mniejsze boiska, od 25 × 16 m. Rekreacyjne boisko szkolne 30 × 18 m z wybiegami zajmuje ok. 750 m²."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Uderzenia piłki, okrzyki drużyn i gwizdek niosą się daleko. Zalecamy min. 25 m od okien mieszkań."),
    ("Czym futsal różni się od piłki na trawie?", "Futsal gra się pięciu na pięciu na twardej nawierzchni, mniejszą piłką o małym odbiciu (nr 4), na bramki 3 × 2 m. Piłka jest często przy nodze, gra jest szybka i techniczna. Na sztucznej trawie gra się w piłkę nożną, nie w futsal."),
    ("Czy na tym boisku można grać w piłkę ręczną?", "Tak. Boisko 40 × 20 m i bramki 3 × 2 m są takie same. Do piłki ręcznej potrzebne są tylko jej linie: pole bramkowe 6 m i linia rzutów wolnych 9 m, najlepiej w innym kolorze."),
    ("Czy bramki trzeba zabezpieczać?", "Tak. Bramka nie może się przewrócić, nawet gdy ktoś na niej zawiśnie. Bramki kotwi się do podłoża albo obciąża zgodnie z PN-EN 749 i instrukcją producenta. Niezabezpieczone bramki to jedna z częstszych przyczyn poważnych wypadków na boiskach."),
    ("Czy jest norma dla takiego boiska?", "Wymiary i linie opisują przepisy gry w futsal FIFA. Bramki dobiera się według PN-EN 749, urządzenia ogólnodostępne według PN-EN 15312, nawierzchnie według PN-EN 14877, a oświetlenie według PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Dzieci, młodzież, dorośli, drużyny", "Mecze pięć na pięć, treningi szkółek piłkarskich, lekcje WF i ligi amatorskie."),
        ("Próg wejścia", 2, "Niski", "Wystarczy piłka. Mecz wymaga dwóch drużyn, ale do treningu wystarczy kilka osób."),
        ("Infrastruktura", 4, "Nawierzchnia, bramki, piłkochwyty", "Duża twarda nawierzchnia, bramki zabezpieczone przed przewróceniem i piłkochwyty za bramkami."),
        ("Sezon", None, "Wiosna–jesień", "Gra przy suchej pogodzie. Zimą futsal przenosi się do hal."),
        ("Hałas", 4, "Średni", "Uderzenia piłki, okrzyki drużyn i gwizdek niosą się daleko, zwłaszcza wieczorem."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy bramek, kotew i piłkochwytów, wymiana siatek, odnawianie linii co kilka lat."),
        ("Krajobraz", 3, "Obiekt widoczny", "Duża płaska powierzchnia; wysokie są piłkochwyty i słupy oświetlenia."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 1060 m² nieprzepuszczalnej nawierzchni na boisko meczowe. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 5, "Wysoka", "Szkółki piłkarskie, turnieje szkolne i osiedlowe, ligi amatorskie, a na tym samym boisku piłka ręczna.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Futsal", "item": URL}]},
    {"@type": "Article", "headline": "Futsal — karta sportu: boisko, wymiary, bramki, lokalizacja",
     "description": "Karta sportu: futsal. Boisko 40 × 20 m, nawierzchnia 44 × 24 m, linie według przepisów FIFA, bramki 3 × 2 m, teren, odległości od okien, nawierzchnia, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Futsal"}, "dateModified": "2026-12-02"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Futsal</p>
<p class="gsp-badge"><b>11</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Futsal.</h1>
<div class="gsp-herogrid"><div><p class="lead">Piłka nożna pięciu na pięciu na twardej nawierzchni, mniejszą piłką o małym odbiciu i na bramki 3 × 2 m. Gra jest szybka i techniczna, a piłka często przy nodze. To boisko dla szkółek piłkarskich, szkół i lig amatorskich, a te same wymiary i bramki służą też do piłki ręcznej.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>5 na 5<small>z bramkarzami</small></dd></div><div><dt>Boisko</dt><dd>40 × 20 m<small>dopuszczalne od 25 × 16 m</small></dd></div><div><dt>Bramka</dt><dd>3 × 2 m<small>jak do piłki ręcznej</small></dd></div><div><dt>Teren</dt><dd>od 750 m²<small>meczowe ok. 1060 m²</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Dwie drużyny po pięciu zawodników, w tym bramkarz, grają mniejszą piłką (nr 4) o małym odbiciu. Zmiany są lotne i nieograniczone, w strefach zmian przy linii bocznej. Piłkę wznawia się nogą z linii bocznej, a bramkarz wyrzuca ją ręką. Mecz według przepisów FIFA trwa dwa razy po 20 minut czystej gry. Na boiskach szkolnych i osiedlowych gra się zwykle krócej i z prostszymi zasadami.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Linie boiska.</b> Pole karne z ćwiartek koła o promieniu 6 m od słupków (1), punkt karny 6 m (2) i drugi punkt karny 10 m (3), koło środkowe o promieniu 3 m (4), strefy zmian 5 m przy linii bocznej (5) i bramki 3 × 2 m (6).</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Boisko meczowe</b> ma 40 × 20 m, a z wybiegiem 44 × 24 m, tak jak w Studiu. <b>Boisko szkolne</b> może być mniejsze, np. 30 × 18 m: przepisy dopuszczają boiska od 25 × 16 m. Na boisku 40 × 20 m można też grać w piłkę ręczną, po dorysowaniu jej linii innym kolorem.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest boisko, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie je zbudować.</h2><p>Boisko jest duże i głośne w czasie gry, dlatego najlepiej sprawdza się przy szkołach i w strefach sportu, z dala od okien.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Boisko stoi poza pasami 10 m od okien i ulicy, a najlepiej 25 m od okien mieszkań. Za bramkami są piłkochwyty. Prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Boisko 40 × 20 m, nawierzchnia z wybiegami 44 × 24 m", "Strefa bez boiska: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 25 m od okien mieszkań", "Piłkochwyty za bramkami, od strony ulicy i budynków", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["tereny szkół: lekcje WF, turnieje szkolne i zajęcia po lekcjach", "ośrodki sportu, kluby i szkółki piłkarskie", "parki, z wyjątkiem parków historycznych, i duże skwery", "osiedla z dużą przestrzenią wspólną, z dala od okien", "strefy sportu razem z boiskiem do piłki ulicznej, koszykówki albo street workoutem", "miejsce po starym boisku asfaltowym: można je odnowić"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca tuż pod oknami mieszkań, szpitali i domów opieki", "parki historyczne, polany parkowe i osie widokowe", "miejsca, z których piłka może wypaść na ulicę, parking lub drogę rowerową, jeśli nie ma piłkochwytów", "miejsca pod koronami drzew: liście i owoce robią nawierzchnię śliską"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują boisko z najbliższym otoczeniem.</p></div>
<dl class="gsp-area"><div><dt>Boisko szkolne</dt><dd>750 m²<small>30 × 18 m z wybiegami 34 × 22 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:51%"></i></div></div><div><dt>Boisko meczowe</dt><dd>1060 m²<small>40 × 20 m z wybiegami 44 × 24 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:72%"></i></div></div><div><dt>Boisko z kibicami</dt><dd>1470 m²<small>ok. 46 × 32 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Boisko z miejscem dla kibiców, ok. 46 × 32 m.</b> Wzdłuż dłuższego boku są trzy rzędy stopni albo ławek: przy szkole i klubie przydają się na mecze i turnieje.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś boiska najlepiej z północy na południe, żeby niskie słońce nie świeciło w oczy bramkarzom", "drzewa na tyle daleko, żeby korzenie nie podnosiły nawierzchni", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 25 m od okien mieszkań", "wybieg min. 2 m wokół linii boiska", "piłkochwyty ok. 4–6 m za bramkami, od strony ulic, parkingów i budynków", "ławki dla drużyn przy strefach zmian, poza wybiegiem"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Boisko jest płaskie, ale duże: piłkochwyty i oświetlenie są widoczne z daleka.", "Jeśli boisko leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do boiska musi dojechać pogotowie i inne służby.", "Obok pełnego boiska dobrze sprawdza się mała arena do piłki ulicznej: młodsi grają obok."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Nawierzchnia boiska nie przepuszcza wody, więc woda musi spłynąć. Wystarcza spadek poprzeczny ok. 0,5–1% w stronę trawnika albo odwodnienia liniowego. Przy ponad 1000 m² nawierzchni wody jest dużo: przed projektem trzeba ocenić grunt i zaplanować, gdzie trafi. Asfaltobeton i beton potrzebują nośnej podbudowy.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry boiska.</h2><p>Linie i bramki według przepisów gry w futsal FIFA. Wielkość boiska mieści się w zakresie z przepisów.</p></div>
<div class="gsp-types"><article><figure>{type_view(40, 20, 2, 9.4, "44 m", "24 m")}</figure><div class="tx"><p class="k">Typ I</p><h3>Boisko meczowe</h3><p class="sub">szkoła, klub, ośrodek sportu</p><dl><div><dt>Pole gry</dt><dd>40 × 20 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>44 × 24 m</dd></div><div><dt>Mecze międzynarodowe</dt><dd>38–42 × 20–25 m</dd></div><div><dt>Piłka ręczna</dt><dd>ten sam wymiar i bramki</dd></div><div><dt>Źródło</dt><dd>FIFA, Studio Gamefields</dd></div></dl></div></article><article><figure>{type_view(30, 18, 2, 12.2, "34 m", "22 m")}</figure><div class="tx"><p class="k">Typ II</p><h3>Boisko szkolne</h3><p class="sub">mniejsza szkoła, osiedle</p><dl><div><dt>Pole gry</dt><dd>30 × 18 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>34 × 22 m</dd></div><div><dt>Zakres z przepisów</dt><dd>25–42 × 16–25 m</dd></div><div><dt>Linie</dt><dd>jak na boisku meczowym</dd></div><div><dt>Źródło</dt><dd>FIFA, zalecenie Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{goal()}<figcaption><b>Bramka i piłka.</b> Bramka ma w świetle 3 m szerokości i 2 m wysokości, jak do piłki ręcznej. Musi być zakotwiona albo obciążona tak, żeby się nie przewróciła. Gra się piłką nr 4 o małym odbiciu.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary i linie boiska opisują przepisy gry w futsal FIFA. Bramki dobiera się według PN-EN 749 (bramki do piłki ręcznej, ten sam wymiar 3 × 2 m), a urządzenia ogólnodostępne według PN-EN 15312. Nawierzchnie syntetyczne opisuje PN-EN 14877, oświetlenie obiektów sportowych PN-EN 12193. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak je wykonać.</h2><p>Bezpieczne bramki, równa nawierzchnia i woda, która szybko schodzi.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez bramkę i piłkochwyt.</b> Bramka stoi na nawierzchni i jest zakotwiona w tulejach. Za nią stoi piłkochwyt na własnych fundamentach.</figcaption>{leg(["Bramka 3 × 2 m, stalowa albo aluminiowa, z siatką", "Kotwa w tulei w podłożu albo obciążenie według instrukcji", "Piłkochwyt z siatki ok. 4–6 m na słupach stalowych", "Fundament słupa piłkochwytu", "Nawierzchnia akrylowa albo poliuretanowa z liniami", "Warstwa nośna: asfaltobeton albo beton", "Podbudowa z kruszywa na zagęszczonym gruncie"])}</figure>
<div class="gsp-txt"><div><h3>Bramki i piłkochwyty</h3>{ul(["Bramki 3 × 2 m z aluminium albo stali, z siatką, zakotwione albo obciążone przeciw przewróceniu.", "Słupki i poprzeczka w kolorze kontrastowym wobec tła.", "Piłkochwyty ok. 4–6 m za bramkami, z siatki na słupach stalowych.", "Wzdłuż dłuższych boków niższe ogrodzenie albo pas zieleni."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Akryl albo poliuretan na asfaltobetonie lub betonie: równe toczenie piłki i łatwe utrzymanie.", "Poliuretan z warstwą amortyzującą: bardziej miękki przy upadkach.", "Stare boisko asfaltowe często można odnowić zamiast budować od nowa.", "Nie sztuczna trawa: na niej gra się w piłkę nożną, nie w futsal."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Spadek poprzeczny ok. 0,5–1%, bez zastoisk wody.", "Odwodnienie liniowe przy krawędzi albo spływ na trawnik lub do zbiornika.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka i linie</h3>{ul(["Pole gry, pola karne i wybiegi w różnych kolorach, żeby strefy były czytelne.", "Linie futsalu białe, 8 cm. Linie piłki ręcznej w innym kolorze.", "Grafika na nawierzchni jest możliwa, np. we wzorze Gamefields, jeśli nie myli linii gry."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Boisko to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie boiska.</b> Cztery do sześciu słupów 10–12 m wzdłuż dłuższych boków, oprawy skierowane na boisko. Cel to ok. 75 lx i równomierność 0,5 dla gry rekreacyjnej, bez oślepiania bramkarzy.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 75 lx, równomierność 0,5 (gra rekreacyjna, PN-EN 12193). Na mecze ligowe więcej.", "Słupy 10–12 m wzdłuż dłuższych boków, nie za bramkami.", "Sterowanie czasowe: wyłączanie o ustalonej godzinie zmniejsza uciążliwość dla sąsiadów."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki dla drużyn przy strefach zmian, poza wybiegiem.", "Poidełko, kosze na śmieci, stojaki rowerowe.", "Nawierzchnia przy boisku utwardzona i wolne miejsce na udzielenie pierwszej pomocy."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Zieleń wokół boiska, ale bez drzew nad nawierzchnią.", "Pas drzew i krzewów od strony zabudowy osłania przed wiatrem i nieco tłumi dźwięk.", "Trawnik albo ogród deszczowy przy krawędzi może przyjmować wodę spływającą z boiska."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów gry w futsal FIFA. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 2.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o boiskach do gry w piłkę.</p></div><ul class="gfb-next"><li><a href="/boisko-do-futsalu/"><i>Oferta</i><b>Boisko do futsalu</b><span>44 × 24 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/pilka-uliczna-3x3/"><i>Karta sportu 02</i><b>Piłka uliczna 3×3</b><span>Mniejsze boisko z bandą, 15 × 10 m.</span></a></li><li><a href="/karty-sportow/pilka-uliczna-panna/"><i>Karta sportu 01</i><b>Piłka uliczna (panna)</b><span>Gra 1 na 1 na boisku cage albo arena.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "futsal.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat boiska do futsalu: 40 × 20 m, nawierzchnia 44 × 24 m",
           f'<rect x="41" y="41" width="{f(44*5.6+10)}" height="{f(24*5.6+10)}" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>' + court(46, 46, 5.6, lw=1.2)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="24" x2="{f(46+44*5.6)}" y2="24"/><line x1="46" y1="18" x2="46" y2="30"/><line x1="{f(46+44*5.6)}" y1="18" x2="{f(46+44*5.6)}" y2="30"/>'
           f'<line x1="320" y1="46" x2="320" y2="{f(46+24*5.6)}"/><line x1="314" y1="46" x2="326" y2="46"/><line x1="314" y1="{f(46+24*5.6)}" x2="326" y2="{f(46+24*5.6)}"/></g>'
           + text(46 + 22 * 5.6, 18, "44 × 24 m", 15, 800) + text(330, 46 + 12 * 5.6 + 5, "24 m", 15, 800, anchor="start"))
(HERE / "futsal-tile.svg").write_text(TILE, encoding="utf-8")
print("futsal.html", len(PAGE))
