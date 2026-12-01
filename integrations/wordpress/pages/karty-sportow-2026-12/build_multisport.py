#!/usr/bin/env python3
"""Karta sportu 06: Boisko wielofunkcyjne (1.12.2026).

Same layout as the other cards (cards_common.py). Facts: Studio catalogue (public/sport-surfaces/catalog.json,
multisport: pole 28 × 15 m, nawierzchnia 32 × 19 m, koszykówka + siatkówka 18 × 9 m, format typu Orlik), FIBA rules
(court 28 × 15 m, arc 6,75 m, key 4,9 × 5,8 m, ring 3,05 m, backboard 1,2 m from the end line, 2 m clear),
FIVB rules (court 18 × 9 m, net 2,43 / 2,24 m, posts 0,5–1 m outside the side lines, free zone min. 3 m).
Compact variant, distances and lighting values are Gamefields recommendations and are labelled as such.

Output: boisko-wielofunkcyjne.html (page /karty-sportow/boisko-wielofunkcyjne/, parent 5531) and a tile drawing.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/boisko-wielofunkcyjne"
URL = "https://www.gamefields.eu/" + SLUG + "/"
BLUE, YEL, RUN = "#2F6DB5", "#E8C547", "#24589A"


def arc_pts(cx, cy, r, a0, a1, n=40):
    return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


def court(x0, y0, s, volley=True, hoops=True, runout=2.0, lw=2.2):
    """Top view: surface 32 × 19 m (runout around 28 × 15 m), basketball lines white, volleyball yellow."""
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f((28+2*runout)*s)}" height="{f((15+2*runout)*s)}" fill="{RUN}"/>']
    X, Y = x0 + runout * s, y0 + runout * s
    L, W = 28 * s, 15 * s
    W2 = f'stroke="#fff" stroke-width="{lw}" fill="none"'
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L)}" height="{f(W)}" fill="{BLUE}"/>')
    if volley:
        vx, vy = X + 5 * s, Y + 3 * s
        o.append(f'<rect x="{f(vx)}" y="{f(vy)}" width="{f(18*s)}" height="{f(9*s)}" fill="{YEL}" fill-opacity=".28" stroke="{YEL}" stroke-width="{lw}"/>')
        o.append(f'<line x1="{f(vx+9*s)}" y1="{f(vy)}" x2="{f(vx+9*s)}" y2="{f(vy+9*s)}" stroke="{YEL}" stroke-width="{lw*1.6}"/>')
        for d in (-3, 3):
            o.append(f'<line x1="{f(vx+(9+d)*s)}" y1="{f(vy)}" x2="{f(vx+(9+d)*s)}" y2="{f(vy+9*s)}" stroke="{YEL}" stroke-width="{lw}"/>')
        for yy in (vy - 0.75 * s, vy + 9.75 * s):
            o.append(f'<circle cx="{f(vx+9*s)}" cy="{f(yy)}" r="{f(max(2.5, .18*s))}" fill="{INK}"/>')
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(L)}" height="{f(W)}" {W2}/>')
    o.append(f'<line x1="{f(X+14*s)}" y1="{f(Y)}" x2="{f(X+14*s)}" y2="{f(Y+W)}" {W2}/><circle cx="{f(X+14*s)}" cy="{f(Y+7.5*s)}" r="{f(1.8*s)}" {W2}/>')
    for side in (0, 1):
        sign = 1 if side == 0 else -1
        ex = X if side == 0 else X + L
        hx = ex + sign * 1.575 * s
        key = [(ex, Y + 5.05 * s), (ex + sign * 5.8 * s, Y + 5.05 * s), (ex + sign * 5.8 * s, Y + 9.95 * s), (ex, Y + 9.95 * s)]
        o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in key) + f'" {W2}/>')
        ang = math.asin(6.6 / 6.75)
        a0, a1 = (-ang, ang) if side == 0 else (math.pi - ang, math.pi + ang)
        pts = arc_pts(hx, Y + 7.5 * s, 6.75 * s, a0, a1)
        if side == 0:
            pts = [(ex, pts[0][1])] + pts + [(ex, pts[-1][1])]
        else:
            pts = [(ex, pts[0][1])] + pts + [(ex, pts[-1][1])]
        o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" {W2}/>')
        if hoops:
            bx = ex + sign * 1.2 * s
            o.append(f'<line x1="{f(bx)}" y1="{f(Y+6.6*s)}" x2="{f(bx)}" y2="{f(Y+8.4*s)}" stroke="{INK}" stroke-width="{max(3, .14*s)}"/>'
                     f'<circle cx="{f(hx)}" cy="{f(Y+7.5*s)}" r="{f(max(3, .3*s))}" fill="none" stroke="{ORANGE}" stroke-width="2"/>')
    return "".join(o)


# ---------- 1. hero (isometric) ----------
def hero():
    s = 11.5
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.6: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    o = [poly([(-7, -6), (40, -6), (40, 27), (-7, 27)], GRASS),
         poly([(-1.5, -1.5), (33.5, -1.5), (33.5, 20.5), (-1.5, 20.5)], "#C9C1BB"),
         poly([(33.5, 8.5), (40, 8.5), (40, 10.5), (33.5, 10.5)], "#D9D1CB"),
         poly([(0, 0), (32, 0), (32, 19), (0, 19)], RUN),
         poly([(2, 2), (30, 2), (30, 17), (2, 17)], BLUE),
         poly([(7, 5), (25, 5), (25, 14), (7, 14)], YEL, ' fill-opacity=".3"'),
         pl([(7, 5), (25, 5), (25, 14), (7, 14), (7, 5)], YEL, 1.8), pl([(13, 5), (13, 14)], YEL), pl([(19, 5), (19, 14)], YEL),
         pl([(2, 2), (30, 2), (30, 17), (2, 17), (2, 2)], "#fff", 1.8), pl([(16, 2), (16, 17)], "#fff")]
    o.append(pl([(16 + 1.8 * math.cos(t / 20 * 2 * math.pi), 9.5 + 1.8 * math.sin(t / 20 * 2 * math.pi)) for t in range(21)], "#fff"))
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        ex = 2 if side == 0 else 30
        o.append(pl([(ex, 7.05), (ex + sg * 5.8, 7.05), (ex + sg * 5.8, 11.95), (ex, 11.95)], "#fff"))
        ang = math.asin(6.6 / 6.75)
        a0, a1 = (-ang, ang) if side == 0 else (math.pi - ang, math.pi + ang)
        pts = arc_pts(ex + sg * 1.575, 9.5, 6.75, a0, a1, 24)
        o.append(pl([(ex, pts[0][1])] + pts + [(ex, pts[-1][1])], "#fff"))
    # ball-catch fences on the short sides
    for xx in (-1.2, 33.2):
        o.append(poly([(xx, 0, 0), (xx, 19, 0), (xx, 19, 4), (xx, 0, 4)], "#fff", ' fill-opacity=".16" stroke="#CFC6D8" stroke-width="1"'))
        for yy in range(0, 20, 3):
            o.append(line((xx, yy, 0), (xx, yy, 4), "#8C7A88", 1.6))
    # hoops
    for side in (0, 1):
        ex = 2 if side == 0 else 30
        sg = 1 if side == 0 else -1
        px = ex - sg * 1.0
        o.append(line((px, 9.5, 0), (px, 9.5, 3.4), INK, 3) + line((px, 9.5, 3.4), (ex + sg * 1.2, 9.5, 3.4), INK, 3))
        o.append(poly([(ex + sg * 1.2, 8.6, 2.9), (ex + sg * 1.2, 10.4, 2.9), (ex + sg * 1.2, 10.4, 3.95), (ex + sg * 1.2, 8.6, 3.95)], "#fff", f' stroke="{INK}" stroke-width="1.2"'))
    # volleyball posts and net
    o.append(line((16, 4.2, 0), (16, 4.2, 2.6), INK, 3) + line((16, 14.8, 0), (16, 14.8, 2.6), INK, 3))
    o.append(poly([(16, 4.2, 1.6), (16, 14.8, 1.6), (16, 14.8, 2.43), (16, 4.2, 2.43)], "#fff", f' fill-opacity=".35" stroke="{INK}" stroke-width="1"'))
    # benches, lamps, trees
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
    return svg("-300 -210 760 620", "Ilustracja: boisko wielofunkcyjne 32 × 19 m z liniami koszykówki i siatkówki, dwoma koszami, słupkami do siatki, piłkochwytami, ławkami i oświetleniem", "".join(o))


# ---------- 2. lines of both games ----------
def game():
    s = 19
    o = [f'<rect width="680" height="420" fill="#F4EEE8"/>', court(36, 20, s)]
    o.append(f'<rect x="150" y="{f(20+19*s+14)}" width="380" height="28" rx="14" fill="#fff"/>'
             + text(340, 20 + 19 * s + 33, "koszykówka: linie białe · siatkówka: linie żółte", 13, 800))
    for (x, y, n) in ((36 + 2 * s + 3.5 * s, 20 + 2 * s + 7.5 * s, 1), (36 + 16 * s, 20 + 2 * s - 12, 2), (36 + 16 * s - 3 * s, 20 + 2 * s + 15 * s - 20, 3)):
        o.append(badge(x, y, n))
    return svg("0 0 680 420", "Linie na boisku wielofunkcyjnym: koszykówka 28 × 15 m na białych liniach, siatkówka 18 × 9 m na żółtych liniach pośrodku", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="arm6" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzm6" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="620" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="420" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(242, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(12):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 9.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzm6)"/>')
    o.append(f'<line x1="0" y1="{f(80+25*s)}" x2="640" y2="{f(80+25*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="540" width="640" height="80" fill="#9D948E"/><rect x="0" y="576" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 568, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(540-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzm6)"/>')
    zx, zy = 120, 80 + 27 * s
    o.append(f'<rect x="{f(zx-10)}" y="{f(zy-10)}" width="{f(32*s+20)}" height="{f(19*s+20)}" fill="#C9C1BB"/>')
    o.append(court(zx, zy, s, lw=1.4))
    for xx in (zx - 6, zx + 32 * s + 6):
        o.append(f'<line x1="{f(xx)}" y1="{f(zy-6)}" x2="{f(xx)}" y2="{f(zy+19*s+6)}" stroke="{INK}" stroke-width="3" stroke-dasharray="2 3"/>')
    o.append(f'<rect x="{f(zx+32*s+14)}" y="{f(zy+8*s)}" width="{f(640-zx-32*s-14)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+8*s)} V 532" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arm6)"/>')
    for (tx, ty, r) in ((60, 220, 22), (520, 200, 24), (590, 300, 20), (60, 470, 18)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="480" y1="84" x2="480" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arm6)" marker-end="url(#arm6)"/>' + text(490, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="450" y1="84" x2="450" y2="{f(80+25*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arm6)" marker-end="url(#arm6)"/>' + text(440, 80 + 20 * s, "25 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 16 * s, zy - 24, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 25 * s, 3, "#6336F5"))
    o.append(badge(zx - 6, zy - 22, 4, "#C98E6B"))
    o.append(badge(560, zy + 9 * s, 5, MUTED))
    o.append(badge(600, 500, 6, ORANGE))
    return svg("0 0 640 620", "Plan sytuacyjny boiska wielofunkcyjnego: min. 10 m od okien i ulicy, zalecane 25 m od okien, piłkochwyty na krótszych bokach, dojście i dojazd służb", "".join(o))


# ---------- 4. complex with stands ----------
def zone():
    s = 15
    o = [f'<rect width="760" height="420" fill="{GRASS}"/>',
         f'<rect x="30" y="30" width="{f(42*s)}" height="{f(24*s)}" fill="#C9C1BB"/>', court(40, 40, s, lw=1.6)]
    o.append(f'<rect x="{f(40+32*s+12)}" y="40" width="{f(8*s)}" height="{f(19*s)}" fill="#C8553D" stroke="#fff" stroke-width="2"/>')
    o.append(text(40 + 32 * s + 12 + 4 * s, 40 + 9 * s, "strefa", 13, 800, "#fff") + text(40 + 32 * s + 12 + 4 * s, 40 + 9 * s + 18, "street workoutu", 13, 800, "#fff"))
    for k in range(6):
        o.append(f'<rect x="{f(60+k*75)}" y="{f(40+19*s+14)}" width="60" height="12" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(text(40 + 16 * s, 40 + 19 * s + 50, "ławki i miejsce dla kibiców", 13, 700, MUTED))
    o.append(dim_h(30, 30 + 42 * s, 18, "ok. 42 m", below=False))
    o.append(dim_v(30 + 42 * s + 18, 30, 30 + 24 * s, "ok. 24 m"))
    return svg("0 0 760 420", "Strefa sportu ok. 42 × 24 m: boisko wielofunkcyjne, strefa street workoutu i ławki dla kibiców", "".join(o))


# ---------- 5, 6. types ----------
def type_full():
    s = 13
    return svg(f"0 0 {f(32*s+120)} {f(19*s+70)}", "Schemat boiska wielofunkcyjnego 32 × 19 m",
               court(50, 30, s, lw=1.5) + dim_h(50, 50 + 32 * s, 30 + 19 * s + 22, "32 m") + dim_v(50 + 32 * s + 22, 30, 30 + 19 * s, "19 m"))


def type_compact():
    """Volleyball 18 × 9 m with 3 m free zone (24 × 15 m) and one basket at a short side (Gamefields proposal)."""
    s = 16
    x0, y0 = 50, 30
    o = [f'<rect x="{x0}" y="{y0}" width="{f(24*s)}" height="{f(15*s)}" fill="{RUN}"/>',
         f'<rect x="{f(x0+3*s)}" y="{f(y0+3*s)}" width="{f(18*s)}" height="{f(9*s)}" fill="{YEL}" fill-opacity=".3" stroke="{YEL}" stroke-width="2"/>',
         f'<line x1="{f(x0+12*s)}" y1="{f(y0+3*s)}" x2="{f(x0+12*s)}" y2="{f(y0+12*s)}" stroke="{YEL}" stroke-width="3.5"/>']
    for d in (-3, 3):
        o.append(f'<line x1="{f(x0+(12+d)*s)}" y1="{f(y0+3*s)}" x2="{f(x0+(12+d)*s)}" y2="{f(y0+12*s)}" stroke="{YEL}" stroke-width="2"/>')
    hx, hy = x0 + 1.575 * s, y0 + 7.5 * s
    o.append(f'<rect x="{x0}" y="{f(y0+5.05*s)}" width="{f(5.8*s)}" height="{f(4.9*s)}" fill="none" stroke="#fff" stroke-width="2"/>')
    ang = math.asin(6.6 / 6.75)
    pts = arc_pts(hx, hy, 6.75 * s, -ang, ang)
    pts = [(x0, pts[0][1])] + pts + [(x0, pts[-1][1])]
    o.append('<polyline points="' + " ".join(f"{f(a)},{f(b)}" for a, b in pts) + '" fill="none" stroke="#fff" stroke-width="2"/>')
    o.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="5" fill="none" stroke="{ORANGE}" stroke-width="2"/>')
    o += [dim_h(x0, x0 + 24 * s, y0 + 15 * s + 22, "24 m"), dim_v(x0 + 24 * s + 22, y0, y0 + 15 * s, "15 m")]
    return svg(f"0 0 {f(24*s+120)} {f(15*s+70)}", "Schemat kompaktowego boiska 24 × 15 m: siatkówka 18 × 9 m ze strefą wolną 3 m i kosz na krótszym boku", "".join(o))


# ---------- 7. heights: hoop and net ----------
def heights():
    s, g = 70, 290
    o = [f'<rect x="0" y="{g}" width="960" height="30" fill="{RUN}"/><rect x="60" y="{g}" width="840" height="5" fill="{BLUE}"/>']
    # hoop on the left
    px = 80
    o.append(f'<rect x="{px-6}" y="{f(g-3.5*s)}" width="12" height="{f(3.5*s)}" fill="{INK}"/><path d="M{px} {f(g-3.4*s)} H {f(px+1.6*s)}" stroke="{INK}" stroke-width="7"/>')
    o.append(f'<rect x="{f(px+1.6*s)}" y="{f(g-3.95*s)}" width="8" height="{f(1.05*s)}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<line x1="{f(px+1.6*s+8)}" y1="{f(g-3.05*s)}" x2="{f(px+1.6*s+40)}" y2="{f(g-3.05*s)}" stroke="{ORANGE}" stroke-width="5"/>')
    o.append(dim_v(px + 1.6 * s + 70, g - 3.05 * s, g, "3,05 m"))
    o.append(text(px + 1.6 * s + 20, g - 4.1 * s - 8, "kosz", 14, 800))
    # volleyball net in the middle
    a, b = 540, 830
    o.append(f'<rect x="{a-6}" y="{f(g-2.6*s)}" width="12" height="{f(2.6*s)}" fill="{INK}"/><rect x="{b-6}" y="{f(g-2.6*s)}" width="12" height="{f(2.6*s)}" fill="{INK}"/>')
    o.append(f'<rect x="{a+6}" y="{f(g-2.43*s)}" width="{b-a-12}" height="{f(1.0*s)}" fill="#E2DCD5" stroke="{INK}" stroke-width="1.5"/>'
             f'<line x1="{a+6}" y1="{f(g-2.43*s)}" x2="{b-6}" y2="{f(g-2.43*s)}" stroke="#fff" stroke-width="5"/>')
    o.append(dim_v(b + 30, g - 2.43 * s, g, "2,43 m"))
    o.append(text(b + 40, g - 1.0 * s, "mężczyźni", 12, 700, MUTED, "start"))
    o.append(dim_v(a - 30, g - 2.24 * s, g, "2,24 m", right=False))
    o.append(text(a - 40, g - 0.85 * s, "kobiety", 12, 700, MUTED, "end"))
    o.append(text((a + b) / 2, g - 2.6 * s - 14, "siatka do siatkówki, słupki w tulejach", 14, 800))
    for x in (a, b):
        o.append(f'<rect x="{x-10}" y="{g}" width="20" height="24" fill="#B8B0AA" stroke="{INK}" stroke-width="1.2"/>')
    return svg("0 0 960 330", "Wysokości: obręcz kosza 3,05 m, siatka do siatkówki 2,43 m dla mężczyzn i 2,24 m dla kobiet, słupki w tulejach", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grm8" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agm8" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grm8)"/>',
         '<rect x="20" y="272" width="860" height="28" fill="url(#agm8)"/>',
         '<rect x="20" y="258" width="860" height="14" fill="#55504D"/>',
         f'<rect x="20" y="254" width="860" height="4" fill="{BLUE}"/>']
    # net post sleeve (removable post)
    o.append('<rect x="560" y="258" width="70" height="100" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="588" y="258" width="14" height="70" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="590" y="80" width="10" height="230" fill="{INK}"/>')
    o.append(f'<rect x="600" y="100" width="240" height="60" fill="#E2DCD5" stroke="{INK}" stroke-width="1.2"/><line x1="600" y1="100" x2="840" y2="100" stroke="#fff" stroke-width="4"/>')
    # basket post with arm
    o.append('<rect x="60" y="258" width="80" height="110" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="94" y="40" width="12" height="260" fill="{INK}"/><path d="M100 52 H 250" stroke="{INK}" stroke-width="7"/><rect x="250" y="34" width="8" height="64" fill="#fff" stroke="{INK}" stroke-width="2"/><line x1="258" y1="88" x2="290" y2="88" stroke="{ORANGE}" stroke-width="5"/>')
    o.append(f'<rect x="88" y="170" width="24" height="88" rx="5" fill="{ORANGE}"/>')
    o.append(f'<line x1="380" y1="242" x2="480" y2="242" stroke="{MUTED}" stroke-width="1.5"/>' + text(430, 234, "spadek 0,5–1%", 12, 800, MUTED))
    for (x, y, n) in ((100, 22, 1), (140, 330, 2), (595, 62, 3), (650, 330, 4), (760, 250, 5), (820, 266, 6), (840, 288, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój: kosz na słupie z wysięgiem w fundamencie, słupek do siatki w tulei, nawierzchnia akrylowa na asfaltobetonie i podbudowie", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="cone6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%110+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="60" y="258" width="780" height="6" fill="{BLUE}"/>')
    for px in (60, 320, 580, 840):
        dirn = 1 if px < 450 else -1
        o.append(f'<polygon points="{px},44 {px+dirn*30},258 {px+dirn*260},258" fill="url(#cone6)" opacity=".8"/>')
        o.append(f'<rect x="{px-3}" y="40" width="6" height="220" fill="#8C7A88"/><rect x="{px-10}" y="36" width="20" height="9" rx="2" fill="#FFE57A"/>')
    o.append(f'<rect x="{f(450-45)}" y="222" width="90" height="22" rx="11" fill="{LIME}"/>' + text(450, 237, "ok. 75 lx", 12, 800))
    o.append(text(60, 28, "8–10 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie boiska wielofunkcyjnego: cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków, ok. 75 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Boisko wielofunkcyjne do koszykówki i siatkówki ma nawierzchnię 32 × 19 m (pole 28 × 15 m i 2 m wybiegu), czyli ok. 610 m². Z ławkami i dojściem trzeba ok. 700 m². Wersja kompaktowa 24 × 15 m zajmuje ok. 400 m² z otoczeniem."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Odbijanie piłki i gra drużynowa niosą się daleko, dlatego zalecamy min. 25 m od okien mieszkań."),
    ("Czy linie kilku gier nie mylą graczy?", "Nie, jeśli każda gra ma swój kolor: koszykówka zwykle białe linie, siatkówka żółte. Pole siatkówki można też wyróżnić kolorem nawierzchni. Gracze szybko uczą się patrzeć na swoje linie."),
    ("Jaka nawierzchnia jest najlepsza?", "Do koszykówki i siatkówki najlepsza jest twarda, równa nawierzchnia: akryl na asfaltobetonie albo betonie, z dobrym odbiciem piłki i łatwym utrzymaniem. Poliuretan jest bardziej miękki. Sztuczna trawa nie nadaje się do koszykówki."),
    ("Czy słupki do siatkówki przeszkadzają w koszykówce?", "Nie muszą. Słupki stoją w tulejach w fundamencie i wyjmuje się je po meczu, a tuleje zamyka się pokrywą równo z nawierzchnią."),
    ("Czy jest norma dla takiego boiska?", "Wymiary i linie opisują przepisy FIBA (koszykówka) i FIVB (siatkówka). Kosze dobiera się według PN-EN 1270, wyposażenie do siatkówki według PN-EN 1271, urządzenia ogólnodostępne według PN-EN 15312, nawierzchnie według PN-EN 14877, a oświetlenie według PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Dzieci, młodzież, dorośli, drużyny", "Koszykówka, siatkówka i gry rekreacyjne na jednym boisku. Szkoły, kluby i mieszkańcy."),
        ("Próg wejścia", 2, "Niski", "Wystarczy piłka. Do koszykówki może iść jedna osoba, do siatkówki potrzeba kilku."),
        ("Infrastruktura", 4, "Nawierzchnia, kosze, słupki", "Duża twarda nawierzchnia, dwa kosze na fundamentach, słupki w tulejach, piłkochwyty."),
        ("Sezon", None, "Większość roku", "Gra przy suchej pogodzie. Nawierzchnia akrylowa szybko schnie."),
        ("Hałas", 4, "Średni", "Odbijanie piłki, uderzenia w tablicę i głosy drużyn niosą się daleko, zwłaszcza wieczorem."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy koszy, słupków i piłkochwytów, wymiana siatek, odnawianie linii co kilka lat."),
        ("Krajobraz", 3, "Obiekt widoczny", "Duża płaska powierzchnia, wysokie są kosze, piłkochwyty i słupy oświetlenia."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 610 m² nieprzepuszczalnej nawierzchni. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 5, "Wysoka", "Lekcje WF, treningi klubów, turnieje osiedlowe, gra „kto wygrywa, zostaje” i wydarzenia lokalne.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Boisko wielofunkcyjne", "item": URL}]},
    {"@type": "Article", "headline": "Boisko wielofunkcyjne — karta sportu: koszykówka i siatkówka, wymiary, lokalizacja",
     "description": "Karta sportu: boisko wielofunkcyjne do koszykówki i siatkówki. Nawierzchnia 32 × 19 m, pole 28 × 15 m, siatkówka 18 × 9 m, wysokości kosza i siatki, potrzebny teren, odległości od okien, nawierzchnia, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Boisko wielofunkcyjne"}, "dateModified": "2026-12-01"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Boisko wielofunkcyjne</p>
<p class="gsp-badge"><b>06</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Boisko wielofunkcyjne.</h1>
<div class="gsp-herogrid"><div><p class="lead">Jedno boisko, kilka gier. Na wspólnej nawierzchni są linie koszykówki z dwoma koszami i siatkówki ze słupkami w tulejach. To najczęstszy wybór dla szkół, gmin i osiedli: jedna inwestycja obsługuje lekcje WF, treningi i grę mieszkańców.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gry</dt><dd>2 w 1<small>koszykówka i siatkówka</small></dd></div><div><dt>Boisko</dt><dd>28 × 15 m<small>siatkówka 18 × 9 m pośrodku</small></dd></div><div><dt>Nawierzchnia</dt><dd>32 × 19 m<small>z wybiegami, format typu Orlik</small></dd></div><div><dt>Teren</dt><dd>od 700 m²<small>z otoczeniem boiska</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega boisko.</h2><p>Na jednej nawierzchni wyznacza się linie kilku gier. Najczęściej to pełne boisko do koszykówki 28 × 15 m z dwoma koszami i boisko do siatkówki 18 × 9 m pośrodku. Każda gra ma swój kolor linii, więc gracze łatwo je odróżniają. Słupki do siatkówki stoją w tulejach i wyjmuje się je, gdy gra się w koszykówkę. Wokół pola gry jest wybieg, a na krótszych bokach piłkochwyty.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Linie dwóch gier.</b> Koszykówka na białych liniach: dwa kosze, łuki 6,75 m, pola trzech sekund (1). Siatkówka na żółtych liniach pośrodku, z siatką na środkowej linii (2) i liniami ataku 3 m od siatki (3).</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Boisko pełne</b> ma nawierzchnię 32 × 19 m, jak boisko wielofunkcyjne na Orliku: koszykówka 28 × 15 m i siatkówka 18 × 9 m. <b>Boisko kompaktowe</b> 24 × 15 m mieści siatkówkę ze strefą wolną 3 m i kosz na krótszym boku: to propozycja tam, gdzie miejsca jest mniej.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest boisko, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie je zbudować.</h2><p>Boisko jest duże i głośne w czasie gry, dlatego najlepiej sprawdza się przy szkołach i w strefach sportu, z dala od okien.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Boisko stoi poza pasami 10 m od okien i ulicy, a ze względu na odbijanie piłki najlepiej 25 m od okien mieszkań. Na krótszych bokach są piłkochwyty, a prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Boisko 28 × 15 m, nawierzchnia z wybiegami 32 × 19 m", "Strefa bez boiska: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 25 m od okien mieszkań", "Piłkochwyty na krótszych bokach, od strony ulicy i budynków", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["tereny szkół: lekcje WF i zajęcia po lekcjach", "ośrodki sportu i kompleksy sportowe", "osiedla, w miejscu oddalonym od okien", "parki, z wyjątkiem parków historycznych, i większe skwery", "strefy sportu razem z boiskiem do piłki ulicznej, street workoutem albo teqballem", "miejsce po starym boisku asfaltowym albo betonowym: można je odnowić"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca tuż pod oknami mieszkań, szpitali i domów opieki", "parki historyczne, polany parkowe i osie widokowe", "miejsca, z których piłka może wypaść na ulicę, parking lub drogę rowerową, jeśli nie ma piłkochwytów", "miejsca pod koronami drzew: liście i owoce brudzą nawierzchnię i robią ją śliską"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują boisko z najbliższym otoczeniem.</p></div>
<dl class="gsp-area"><div><dt>Boisko kompaktowe</dt><dd>400 m²<small>24 × 15 m z otoczeniem</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:40%"></i></div></div><div><dt>Boisko pełne</dt><dd>700 m²<small>32 × 19 m z ławkami i dojściem</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:70%"></i></div></div><div><dt>Strefa sportu</dt><dd>1000 m²<small>ok. 42 × 24 m: boisko + street workout</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Przykładowa strefa sportu, ok. 42 × 24 m.</b> Boisko wielofunkcyjne, obok strefa street workoutu, a wzdłuż ławki dla graczy i kibiców.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś boiska najlepiej z północy na południe, żeby niskie słońce nie świeciło w oczy", "drzewa na tyle daleko, żeby korzenie nie podnosiły nawierzchni", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 25 m od okien mieszkań", "wybieg min. 2 m wokół linii koszykówki", "strefa wolna min. 3 m wokół boiska do siatkówki", "piłkochwyty ok. 4–6 m na krótszych bokach od strony ulic, parkingów i budynków"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Boisko jest płaskie, ale duże: piłkochwyty i oświetlenie są widoczne z daleka.", "Jeśli boisko leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do boiska musi dojechać pogotowie i inne służby.", "Przy szkole boisko może być dostępne dla mieszkańców po lekcjach: wtedy warto zaplanować osobne wejście."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Nawierzchnia boiska nie przepuszcza wody, więc woda musi spłynąć. Wystarcza spadek poprzeczny ok. 0,5–1% w stronę trawnika albo odwodnienia liniowego. Przy ok. 610 m² nawierzchni ilość wody jest duża: przed projektem trzeba ocenić grunt i zaplanować, gdzie trafi woda. Asfaltobeton i beton potrzebują nośnej podbudowy.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry boiska.</h2><p>Linie koszykówki według przepisów FIBA, siatkówki według FIVB. Wymiary zależą od formatu.</p></div>
<div class="gsp-types"><article><figure>{type_full()}</figure><div class="tx"><p class="k">Typ I</p><h3>Boisko pełne</h3><p class="sub">szkoła, gmina, osiedle</p><dl><div><dt>Nawierzchnia</dt><dd>32 × 19 m</dd></div><div><dt>Koszykówka</dt><dd>28 × 15 m, dwa kosze</dd></div><div><dt>Siatkówka</dt><dd>18 × 9 m pośrodku</dd></div><div><dt>Wybieg</dt><dd>2 m wokół pola koszykówki</dd></div><div><dt>Źródło</dt><dd>FIBA, FIVB, Studio Gamefields</dd></div></dl></div></article><article><figure>{type_compact()}</figure><div class="tx"><p class="k">Typ II</p><h3>Boisko kompaktowe</h3><p class="sub">mniejsza szkoła, osiedle</p><dl><div><dt>Nawierzchnia</dt><dd>24 × 15 m</dd></div><div><dt>Siatkówka</dt><dd>18 × 9 m, strefa wolna 3 m</dd></div><div><dt>Koszykówka</dt><dd>jeden kosz na krótszym boku</dd></div><div><dt>Teren z otoczeniem</dt><dd>ok. 400 m²</dd></div><div><dt>Źródło</dt><dd>propozycja Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{heights()}<figcaption><b>Kosz i siatka.</b> Obręcz kosza na wysokości 3,05 m, tablica 1,2 m od linii końcowej. Siatka do siatkówki na wysokości 2,43 m dla mężczyzn i 2,24 m dla kobiet. Słupki stoją 0,5–1 m za liniami bocznymi, w tulejach.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary i linie opisują przepisy FIBA (koszykówka) i FIVB (siatkówka). Kosze dobiera się według PN-EN 1270, wyposażenie do siatkówki według PN-EN 1271, a urządzenia ogólnodostępne według PN-EN 15312. Nawierzchnie syntetyczne opisuje PN-EN 14877, oświetlenie obiektów sportowych PN-EN 12193. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak je wykonać.</h2><p>Trwała konstrukcja, równa nawierzchnia i linie, które łatwo odczytać.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez kosz i słupek.</b> Kosz stoi za linią końcową na własnym fundamencie. Słupek do siatki stoi w tulei osadzonej w fundamencie i można go wyjąć.</figcaption>{leg(["Kosz na słupie z wysięgiem, tablica 1,2 m od linii końcowej, słup z miękką osłoną", "Fundament kosza według obliczeń producenta (wysięg i wiatr)", "Słupek do siatkówki w tulei, wyjmowany", "Fundament z tuleją, pokrywa równo z nawierzchnią", "Nawierzchnia akrylowa z liniami gier", "Warstwa nośna: asfaltobeton albo beton", "Podbudowa z kruszywa na zagęszczonym gruncie"])}</figure>
<div class="gsp-txt"><div><h3>Kosze i słupki</h3>{ul(["Kosze na słupach z wysięgiem, słupy poza boiskiem, z miękką osłoną do ok. 2 m.", "Obręcze uchylne, siatki łańcuchowe albo z mocnej liny.", "Słupki do siatkówki w tulejach z pokrywą; siatkę zdejmuje się poza meczami.", "Piłkochwyty z siatki na słupach stalowych na krótszych bokach."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Akryl na asfaltobetonie lub betonie: równe odbicie piłki i łatwe utrzymanie.", "Poliuretan: bardziej miękki dla stawów, droższy.", "Stare boisko z asfaltu lub betonu często można odnowić zamiast budować od nowa.", "Nie sztuczna trawa, kostka ani żwir: piłka odbija się nierówno."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Spadek poprzeczny ok. 0,5–1%, bez zastoisk wody.", "Odwodnienie liniowe przy krawędzi albo spływ na trawnik lub do zbiornika.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka i linie</h3>{ul(["Każda gra ma swój kolor linii: zwykle koszykówka biała, siatkówka żółta. Linie mają 5 cm.", "Pole siatkówki albo pola trzech sekund mogą mieć kontrastowy kolor nawierzchni.", "Grafika na nawierzchni jest możliwa, jeśli nie myli linii gier.", "Kosze, słupki i piłkochwyty w kolorze spójnym z małą architekturą miejsca."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Boisko to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie boiska.</b> Cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków, oprawy skierowane na boisko. Cel to ok. 75 lx i równomierność 0,5 dla gry rekreacyjnej, bez oślepiania graczy i sąsiadów.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 75 lx, równomierność 0,5 (gra rekreacyjna, według PN-EN 12193). Na zawody więcej.", "Cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków.", "Sterowanie czasowe: wyłączanie o ustalonej godzinie zmniejsza uciążliwość dla sąsiadów."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki wzdłuż dłuższego boku dla graczy i kibiców.", "Poidełko, kosze na śmieci i stojaki rowerowe.", "Nawierzchnia przy boisku utwardzona i wolne miejsce na udzielenie pierwszej pomocy."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Zieleń wokół boiska, ale bez drzew nad nawierzchnią.", "Pas drzew i krzewów od strony zabudowy osłania przed wiatrem i nieco tłumi dźwięk.", "Trawnik albo ogród deszczowy przy krawędzi może przyjmować wodę spływającą z boiska."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów FIBA i FIVB. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 1.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o boiskach wielofunkcyjnych.</p></div><ul class="gfb-next"><li><a href="/boisko-wielofunkcyjne/"><i>Oferta</i><b>Boisko wielofunkcyjne</b><span>32 × 19 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/koszykowka-3x3/"><i>Karta sportu 03</i><b>Koszykówka 3×3</b><span>Boisko 15 × 11 m na jeden kosz.</span></a></li><li><a href="/wymiary-boiska-wielofunkcyjnego/"><i>Poradnik</i><b>Jak dobrać wielkość boiska?</b><span>Sporty, strefy bezpieczeństwa i metraż.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "boisko-wielofunkcyjne.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat boiska wielofunkcyjnego 32 × 19 m: koszykówka i siatkówka",
           f'<rect x="41" y="41" width="{f(32*7.5+10)}" height="{f(19*7.5+10)}" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>' + court(46, 46, 7.5, lw=1.4)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="24" x2="{f(46+32*7.5)}" y2="24"/><line x1="46" y1="18" x2="46" y2="30"/><line x1="{f(46+32*7.5)}" y1="18" x2="{f(46+32*7.5)}" y2="30"/>'
           f'<line x1="320" y1="46" x2="320" y2="{f(46+19*7.5)}"/><line x1="314" y1="46" x2="326" y2="46"/><line x1="314" y1="{f(46+19*7.5)}" x2="326" y2="{f(46+19*7.5)}"/></g>'
           + text(46 + 16 * 7.5, 18, "32 × 19 m", 15, 800) + text(330, 46 + 9.5 * 7.5 + 5, "19 m", 15, 800, anchor="start"))
(HERE / "boisko-wielofunkcyjne-tile.svg").write_text(TILE, encoding="utf-8")
print("boisko-wielofunkcyjne.html", len(PAGE))
