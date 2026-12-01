#!/usr/bin/env python3
"""Karta sportu 04: Street workout i kalistenika (1.12.2026).

Same layout as the other cards (cards_common.py). Facts: PN-EN 16630 (stationary outdoor fitness equipment:
safety requirements, free space and falling space defined by the producer), PN-EN 1177 (impact attenuating
surfacing, critical fall height), PN-EN 1176-7 (inspection and maintenance by analogy). Heights of bars, the
zone sizes and the distances are typical values / Gamefields recommendations and are labelled as such.

Output: street-workout.html (page /karty-sportow/street-workout/, parent 5531) and street-workout-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/street-workout"
URL = "https://www.gamefields.eu/" + SLUG + "/"
RUBBER, RUBBER2, STEEL, POST = "#C8553D", "#B4472F", "#47132D", "#2C2140"


# ---------- equipment seen from the front: list of (kind, x [m], width [m], height [m]) ----------
SET = [("bar", 0.0, 1.6, 1.0), ("bar", 1.6, 1.6, 2.0), ("bar", 3.2, 1.6, 2.4),
       ("monkey", 4.8, 2.4, 2.3), ("dip", 7.6, 1.4, 1.1), ("low", 9.4, 1.0, 0.3)]


def elevation(s, x0, g, labels=True, dims=False, figures=False):
    o = []
    for kind, x, w, h in SET:
        a, b = x0 + x * s, x0 + (x + w) * s
        if kind in ("bar", "monkey"):
            o.append(f'<rect x="{f(a-4)}" y="{f(g-h*s-8)}" width="8" height="{f(h*s+8)}" fill="{POST}"/>'
                     f'<rect x="{f(b-4)}" y="{f(g-h*s-8)}" width="8" height="{f(h*s+8)}" fill="{POST}"/>'
                     f'<line x1="{f(a)}" y1="{f(g-h*s)}" x2="{f(b)}" y2="{f(g-h*s)}" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"/>')
            if kind == "monkey":
                for k in range(1, 6):
                    xx = a + (b - a) * k / 6
                    o.append(f'<line x1="{f(xx)}" y1="{f(g-h*s-6)}" x2="{f(xx)}" y2="{f(g-h*s+6)}" stroke="{ORANGE}" stroke-width="5"/>')
        elif kind == "dip":
            o.append(f'<rect x="{f(a)}" y="{f(g-h*s)}" width="{f(b-a)}" height="7" rx="3" fill="{ORANGE}"/>'
                     f'<rect x="{f(a+6)}" y="{f(g-h*s)}" width="8" height="{f(h*s)}" fill="{POST}"/><rect x="{f(b-14)}" y="{f(g-h*s)}" width="8" height="{f(h*s)}" fill="{POST}"/>')
        else:
            o.append(f'<rect x="{f(a)}" y="{f(g-h*s)}" width="{f(b-a)}" height="7" rx="3" fill="{ORANGE}"/>'
                     f'<rect x="{f(a+4)}" y="{f(g-h*s)}" width="6" height="{f(h*s)}" fill="{POST}"/><rect x="{f(b-10)}" y="{f(g-h*s)}" width="6" height="{f(h*s)}" fill="{POST}"/>')
        if dims:
            o.append(text((a + b) / 2, g - h * s - 16, f"{h:.1f} m".replace(".", ","), 15, 800))
    return "".join(o)


def person(x, g, s, pose):
    """Very simple figure; pose: hang (from bar at height), dip, plank."""
    sw = f'stroke="{PINK}" stroke-width="5" stroke-linecap="round" fill="none"'
    if pose[0] == "hang":
        hb = pose[1]
        top = g - hb * s
        return (f'<path d="M{f(x-10)} {f(top)} L{f(x)} {f(top+30)} L{f(x+10)} {f(top)}" {sw}/>'
                f'<circle cx="{f(x)}" cy="{f(top+20)}" r="9" fill="{PINK}"/>'
                f'<path d="M{f(x)} {f(top+30)} V{f(top+75)} M{f(x)} {f(top+75)} L{f(x-8)} {f(top+115)} M{f(x)} {f(top+75)} L{f(x+8)} {f(top+115)}" {sw}/>')
    if pose[0] == "row":
        hb = pose[1]
        top = g - hb * s
        return (f'<path d="M{f(x)} {f(top)} L{f(x+12)} {f(top+22)} L{f(x+90)} {f(g-6)}" {sw}/>'
                f'<circle cx="{f(x+16)}" cy="{f(top+12)}" r="9" fill="{PINK}"/>')
    if pose[0] == "dip":
        hb = pose[1]
        top = g - hb * s
        return (f'<circle cx="{f(x)}" cy="{f(top-38)}" r="9" fill="{PINK}"/>'
                f'<path d="M{f(x-14)} {f(top)} L{f(x)} {f(top-26)} L{f(x+14)} {f(top)} M{f(x)} {f(top-28)} V{f(top+20)} L{f(x+4)} {f(top+48)}" {sw}/>')
    return ""


# ---------- 1. hero: isometric park ----------
def hero():
    s = 25.0
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    line = lambda p1, p2, col, w: f'<line x1="{P(*p1)[0]}" y1="{P(*p1)[1]}" x2="{P(*p2)[0]}" y2="{P(*p2)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    o = [poly([(-4, -3), (17, -3), (17, 14), (-4, 14)], GRASS),
         poly([(-0.8, -0.8), (11.8, -0.8), (11.8, 8.8), (-0.8, 8.8)], "#C9C1BB"),
         poly([(11.8, 3.2), (17, 3.2), (17, 5.0), (11.8, 5.0)], "#D9D1CB"),
         poly([(0, 0), (11, 0), (11, 8), (0, 8)], RUBBER, ' stroke="#fff" stroke-width="2" stroke-linejoin="round"')]
    for k in range(5):  # painted rings on the surface
        r = 0.6 + k * 0.7
        pts = [(5.5 + r * math.cos(t / 24 * 2 * math.pi), 4 + r * 0.8 * math.sin(t / 24 * 2 * math.pi)) for t in range(24)]
        o.append('<polygon points="' + " ".join(",".join(P(x, y)) for x, y in pts) + f'" fill="none" stroke="#F3D49A" stroke-width="2" stroke-opacity=".55"/>')
    y = 3.0
    # bars of three heights along x
    for (xa, xb, h) in ((1.0, 2.6, 1.0), (2.6, 4.2, 2.0), (4.2, 5.8, 2.4)):
        o.append(line((xa, y, 0), (xa, y, h + .1), POST, 4) + line((xb, y, 0), (xb, y, h + .1), POST, 4) + line((xa, y, h), (xb, y, h), ORANGE, 3.5))
    # monkey bars
    xa, xb, h = 5.8, 8.2, 2.3
    for yy in (y - .35, y + .35):
        o.append(line((xa, yy, 0), (xa, yy, h), POST, 4) + line((xb, yy, 0), (xb, yy, h), POST, 4) + line((xa, yy, h), (xb, yy, h), POST, 3))
    for k in range(7):
        xx = xa + (xb - xa) * k / 6
        o.append(line((xx, y - .35, h), (xx, y + .35, h), ORANGE, 3))
    # dip bars
    for yy in (5.5, 6.0):
        o.append(line((2.0, yy, 0), (2.0, yy, 1.1), POST, 3.5) + line((3.4, yy, 0), (3.4, yy, 1.1), POST, 3.5) + line((2.0, yy, 1.1), (3.4, yy, 1.1), ORANGE, 3.5))
    # parallettes and bench
    o.append(poly([(6, 5.6, .3), (7, 5.6, .3), (7, 5.8, .3), (6, 5.8, .3)], ORANGE))
    o.append(poly([(8.2, 6.0, .45), (10.2, 6.0, .45), (10.2, 6.5, .45), (8.2, 6.5, .45)], "#C99A6B"))
    o.append(poly([(8.2, 6.5, .45), (10.2, 6.5, .45), (10.2, 6.5, 0), (8.2, 6.5, 0)], "#A87A4E"))
    for (lx, ly) in ((-1.0, 9.5), (12.5, -1.0)):
        a, b = P(lx, ly, 0), P(lx, ly, 5)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="3"/><rect x="{f(float(b[0])-9)}" y="{f(float(b[1])-3)}" width="18" height="6" rx="2" fill="{INK}"/>')
    for (tx, ty, r) in ((-3, 1, 1.3), (-2.5, 11, 1.5), (14.5, -1.5, 1.4), (15, 10, 1.2), (4, 12.5, 1.3)):
        a, b = P(tx, ty, 0), P(tx, ty, 2.4)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-330 -170 790 560", "Ilustracja: park do street workoutu z drążkami na trzech wysokościach, drabinką poziomą, poręczami, ławką, nawierzchnią amortyzującą i oświetleniem", "".join(o))


# ---------- 2. how the training looks ----------
def game():
    s, x0, g = 62, 40, 330
    o = [f'<rect width="760" height="380" fill="#F4EEE8"/><rect x="0" y="{g}" width="760" height="50" fill="{RUBBER}"/>',
         elevation(s, x0, g)]
    o.append(person(x0 + 2.4 * s, g, s, ("hang", 2.0)))
    o.append(person(x0 + 4.0 * s, g, s, ("hang", 2.4)))
    o.append(person(x0 + 0.2 * s, g, s, ("row", 1.0)))
    o.append(person(x0 + 6.0 * s, g, s, ("hang", 2.3)))
    o.append(person(x0 + 8.3 * s, g, s, ("dip", 1.1)))
    for (x, n) in ((0.8, 1), (2.4, 2), (4.0, 2), (6.0, 3), (8.3, 4), (9.9, 5)):
        o.append(badge(x0 + x * s, g + 26, n))
    return svg("0 0 760 380", "Jak wygląda trening: wiosłowanie na niskim drążku, podciąganie na drążkach, przejście po drabince poziomej, pompki na poręczach i ćwiczenia na niskich uchwytach", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="arw4" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzw4" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="560" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="352" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(208, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(10):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 12.8
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzw4)"/>')
    o.append(f'<line x1="0" y1="{f(80+15*s)}" x2="640" y2="{f(80+15*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="476" width="640" height="84" fill="#9D948E"/><rect x="0" y="514" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 506, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(476-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzw4)"/>')
    zx, zy = 190, 80 + 17 * s
    o.append(f'<rect x="{f(zx-12)}" y="{f(zy-12)}" width="{f(11*s+24)}" height="{f(8*s+24)}" fill="#C9C1BB"/>')
    o.append(f'<rect x="{zx}" y="{f(zy)}" width="{f(11*s)}" height="{f(8*s)}" fill="{RUBBER}" stroke="#fff" stroke-width="2"/>')
    # equipment top view: a line of posts and bars, dip bars
    yb = zy + 3 * s
    o.append(f'<line x1="{f(zx+1*s)}" y1="{f(yb)}" x2="{f(zx+8.2*s)}" y2="{f(yb)}" stroke="{ORANGE}" stroke-width="4"/>')
    for xm in (1, 2.6, 4.2, 5.8, 8.2):
        o.append(f'<circle cx="{f(zx+xm*s)}" cy="{f(yb)}" r="4.5" fill="{POST}"/>')
    o.append(f'<rect x="{f(zx+2*s)}" y="{f(zy+5.5*s)}" width="{f(1.4*s)}" height="{f(0.5*s)}" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    o.append(f'<rect x="{f(zx+11*s+18)}" y="{f(zy+2*s)}" width="10" height="{f(4*s)}" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<rect x="{f(zx+11*s+12)}" y="{f(zy+3.4*s)}" width="{f(640-zx-11*s-12)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M560 {f(zy+3.4*s)} V 470" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arw4)"/>')
    for (tx, ty, r) in ((70, 250, 22), (120, 330, 26), (520, 230, 24), (600, 330, 20), (80, 420, 18)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="470" y1="84" x2="470" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arw4)" marker-end="url(#arw4)"/>' + text(480, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="430" y1="84" x2="430" y2="{f(80+15*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#arw4)" marker-end="url(#arw4)"/>' + text(420, 80 + 12 * s, "15 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + 5.5 * s, zy - 26, 1))
    o.append(badge(600, 100, 2, PINK))
    o.append(badge(600, 80 + 15 * s, 3, "#6336F5"))
    o.append(badge(zx + 11 * s + 23, zy + 1.3 * s, 4, "#C98E6B"))
    o.append(badge(600, zy + 4.3 * s, 5, MUTED))
    o.append(badge(560, 440, 6, ORANGE))
    return svg("0 0 640 560", "Plan sytuacyjny parku do street workoutu: min. 10 m od okien i ulicy, zalecane 15 m od okien, ławki, dojście i dojazd służb", "".join(o))


# ---------- 4. larger zone ----------
def zone():
    s = 26
    o = [f'<rect width="760" height="400" fill="{GRASS}"/>',
         f'<rect x="40" y="40" width="{f(20*s)}" height="{f(12*s)}" fill="#C9C1BB"/>',
         f'<rect x="48" y="48" width="{f(11*s)}" height="{f(8*s)}" fill="{RUBBER}" stroke="#fff" stroke-width="2"/>',
         f'<rect x="{f(48+11*s+10)}" y="48" width="{f(8*s-26)}" height="{f(8*s)}" fill="{RUBBER2}" stroke="#fff" stroke-width="2"/>']
    yb = 48 + 3 * s
    o.append(f'<line x1="{f(48+1*s)}" y1="{f(yb)}" x2="{f(48+8.2*s)}" y2="{f(yb)}" stroke="{ORANGE}" stroke-width="5"/>')
    for xm in (1, 2.6, 4.2, 5.8, 8.2):
        o.append(f'<circle cx="{f(48+xm*s)}" cy="{f(yb)}" r="5" fill="{POST}"/>')
    o.append(f'<rect x="{f(48+2*s)}" y="{f(48+5.5*s)}" width="{f(1.4*s)}" height="{f(0.5*s)}" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    o.append(text(48 + 5.5 * s, 48 + 8 * s - 12, "drążki, drabinka, poręcze", 13, 800, "#fff"))
    o.append(text(48 + 11 * s + 10 + (8 * s - 26) / 2, 48 + 4 * s, "strefa do ćwiczeń", 13, 800, "#fff"))
    o.append(text(48 + 11 * s + 10 + (8 * s - 26) / 2, 48 + 4 * s + 18, "na podłożu i rozgrzewki", 13, 800, "#fff"))
    for k in range(5):
        o.append(f'<rect x="{f(70+k*95)}" y="{f(48+8*s+22)}" width="70" height="12" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(dim_h(40, 40 + 20 * s, 22, "ok. 20 m", below=False))
    o.append(dim_v(40 + 20 * s + 24, 40, 40 + 12 * s, "ok. 12 m"))
    for (tx, ty, r) in ((640, 90, 30), (700, 220, 26), (650, 340, 22)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-7}" cy="{ty-7}" r="{r*.5}" fill="#6AA672"/>')
    return svg("0 0 760 400", "Większa strefa street workoutu, ok. 20 × 12 m: zestaw drążków, strefa do ćwiczeń na podłożu i ławki", "".join(o))


# ---------- 5, 6. types (top views with safety zone) ----------
def type_view(Lm, Wm, eq_len, s, label_l, label_w):
    x0, y0 = 50, 40
    L, W = Lm * s, Wm * s
    o = [f'<rect x="{x0}" y="{y0}" width="{f(L)}" height="{f(W)}" fill="{RUBBER}" stroke="#fff" stroke-width="3"/>',
         f'<rect x="{f(x0+1.5*s)}" y="{f(y0+1.5*s)}" width="{f(L-3*s)}" height="{f(W-3*s)}" fill="none" stroke="#F3D49A" stroke-width="2" stroke-dasharray="7 6"/>']
    yb = y0 + W / 2
    o.append(f'<line x1="{f(x0+1.5*s)}" y1="{f(yb)}" x2="{f(x0+1.5*s+eq_len*s)}" y2="{f(yb)}" stroke="{ORANGE}" stroke-width="5"/>')
    for k in range(int(eq_len / 1.6) + 1):
        o.append(f'<circle cx="{f(x0+1.5*s+min(k*1.6, eq_len)*s)}" cy="{f(yb)}" r="5" fill="{POST}"/>')
    o += [dim_h(x0, x0 + L, y0 + W + 22, label_l), dim_v(x0 + L + 22, y0, y0 + W, label_w)]
    return svg(f"0 0 {f(x0+L+110)} {f(y0+W+60)}", f"Schemat strefy {label_l} × {label_w}: urządzenia i strefa bezpieczeństwa wokół nich", "".join(o))


# ---------- 7. heights (front view with dimensions) ----------
def heights():
    s, x0, g = 62, 30, 250
    o = [f'<rect x="0" y="{g}" width="760" height="30" fill="{RUBBER}"/>', elevation(s, x0, g, dims=True)]
    names = ["niski drążek", "średni drążek", "wysoki drążek", "drabinka pozioma", "poręcze", "niskie uchwyty"]
    for (kind, x, w, h), n in zip(SET, names):
        o.append(text(x0 + (x + w / 2) * s, g + 20, n, 12, 800, "#fff"))
    return svg("0 0 760 290", "Typowe wysokości urządzeń: niski drążek ok. 1 m, średni ok. 2 m, wysoki ok. 2,4 m, drabinka pozioma ok. 2,3 m, poręcze ok. 1,1 m, niskie uchwyty ok. 0,3 m", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grw8" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agw8" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grw8)"/>',
         '<rect x="20" y="272" width="860" height="28" fill="url(#agw8)"/>',
         '<rect x="20" y="256" width="860" height="16" fill="#3A3A3A"/>',
         f'<rect x="20" y="248" width="860" height="8" fill="{RUBBER}"/>']
    for px in (300, 600):
        o.append(f'<rect x="{px-40}" y="256" width="80" height="100" fill="#B8B0AA" stroke="{INK}" stroke-width="1.5"/>')
        o.append(f'<rect x="{px-6}" y="70" width="12" height="250" fill="{POST}"/>')
    o.append(f'<line x1="300" y1="80" x2="600" y2="80" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<path d="M 150 248 C 150 170, 750 170, 750 248" fill="none" stroke="#F3D49A" stroke-width="2" stroke-dasharray="7 6"/>')
    o.append(text(450, 160, "strefa upadku", 12, 800, MUTED))
    for (x, y, n) in ((450, 60, 1), (318, 140, 2), (230, 330, 3), (700, 240, 4), (760, 266, 5), (820, 290, 6), (840, 345, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój przez zestaw do street workoutu: słupy w fundamentach, drążek, nawierzchnia amortyzująca w strefie upadku, podbudowa", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="cone4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%130+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="150" y="258" width="600" height="6" fill="{RUBBER}"/>')
    for (px, dirn) in ((130, 1), (770, -1)):
        o.append(f'<polygon points="{px+dirn*14},64 {450-dirn*80},258 {450+dirn*260},258" fill="url(#cone4)"/>')
        o.append(f'<rect x="{px-3}" y="60" width="6" height="200" fill="#8C7A88"/><rect x="{px-14 if dirn>0 else px-6}" y="56" width="20" height="9" rx="2" fill="#FFE57A"/>')
    o.append(elevation(32, 290, 258))
    o.append(f'<rect x="{f(450-40)}" y="150" width="80" height="22" rx="11" fill="{LIME}"/>' + text(450, 165, "ok. 50 lx", 12, 800))
    o.append(text(130, 50, "4–6 m", 13, 800, "#fff") + text(770, 50, "4–6 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie parku do street workoutu: dwa słupy 4–6 m po przeciwnych stronach, ok. 50 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Mały zestaw drążków z poręczami i strefą bezpieczeństwa zajmuje ok. 6 × 5 m, razem z otoczeniem ok. 60 m². Park z drabinką, kilkoma drążkami i miejscem do ćwiczeń na podłożu to ok. 11 × 8 m, czyli ok. 120 m²."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Trening jest cichy, ale park bywa miejscem spotkań, często z muzyką. Zalecamy min. 15 m od okien mieszkań."),
    ("Jaka nawierzchnia jest potrzebna?", "Pod drążkami i drabinką, z których można spaść, nawierzchnia musi amortyzować upadek. Rodzaj i grubość dobiera się według PN-EN 1177 do wysokości swobodnego upadku podanej przez producenta urządzeń: najczęściej EPDM wylewany na warstwie SBR albo płyty gumowe."),
    ("Czym street workout różni się od siłowni plenerowej?", "Siłownia plenerowa ma urządzenia z ruchomymi elementami, np. orbitrek czy wioślarz. Park do street workoutu ma stałe drążki, poręcze i drabinki, na których ćwiczy się z ciężarem własnego ciała. Oba typy można połączyć w jednej strefie."),
    ("Czy urządzenia trzeba betonować?", "Tak. Słupy osadza się w fundamentach betonowych według instrukcji producenta, tak żeby konstrukcja przenosiła obciążenia dynamiczne, np. przy wymachach i zeskokach."),
    ("Czy jest norma dla takiego parku?", "Tak. Stacjonarne urządzenia do ćwiczeń na zewnątrz opisuje PN-EN 16630: wymagania bezpieczeństwa, wolną przestrzeń i strefę upadku. Nawierzchnię amortyzującą dobiera się według PN-EN 1177, a przeglądy prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7."),
]

PROF = [("Kto trenuje", None, "Młodzież, dorośli, seniorzy", "Każdy ćwiczy na swoim poziomie: od wiszenia na drążku po figury siłowe. Także grupy i kluby."),
        ("Próg wejścia", 1, "Bardzo niski", "Nie trzeba sprzętu ani partnera. Wystarczą wygodne buty i chęć."),
        ("Infrastruktura", 3, "Konstrukcja, nawierzchnia", "Stalowe drążki i poręcze w fundamentach oraz nawierzchnia amortyzująca upadek."),
        ("Sezon", None, "Cały rok", "Trening przy suchej pogodzie, także zimą. Mokre i zimne drążki są śliskie."),
        ("Hałas", 1, "Niski", "Ćwiczenia są ciche. Słychać rozmowy, czasem muzykę z głośnika."),
        ("Utrzymanie", 2, "Niskie", "Przeglądy połączeń i fundamentów, kontrola nawierzchni pod urządzeniami, odnawianie powłok."),
        ("Krajobraz", 3, "Obiekt widoczny", "Konstrukcje mają do ok. 2,5–3 m wysokości. Warto je świadomie wpisać w otoczenie."),
        ("Przyroda", None, "Nawierzchnia przepuszczalna", "Nawierzchnia z granulatu gumowego może przepuszczać wodę. Wokół łatwo zostawić trawnik i drzewa."),
        ("Wartość społeczna", 5, "Wysoka", "Darmowy trening dla wszystkich, spotkania ekip street workoutu, pokazy i zawody, zajęcia szkolne.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Street workout i kalistenika", "item": URL}]},
    {"@type": "Article", "headline": "Street workout i kalistenika — karta sportu: urządzenia, strefa, nawierzchnia, lokalizacja",
     "description": "Karta sportu: street workout i kalistenika. Drążki, poręcze i drabinki, typowe wysokości, strefa bezpieczeństwa, nawierzchnia amortyzująca według PN-EN 1177, normy PN-EN 16630, odległości od okien, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Street workout"}, "dateModified": "2026-12-01"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Street workout i kalistenika</p>
<p class="gsp-badge"><b>04</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Street workout i kalistenika.</h1>
<div class="gsp-herogrid"><div><p class="lead">Trening z ciężarem własnego ciała na drążkach, poręczach i drabinkach pod gołym niebem. Podciąganie, pompki na poręczach, przejścia po drabince, a dla zaawansowanych figury siłowe i pokazy. Ćwiczy się samemu albo z ekipą, bez opłat i bez rezerwacji.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Trening</dt><dd>sam lub grupa<small>każdy na swoim poziomie</small></dd></div><div><dt>Drążki</dt><dd>1–2,4 m<small>typowo trzy wysokości</small></dd></div><div><dt>Bezpieczeństwo</dt><dd>PN-EN 16630<small>nawierzchnia wg PN-EN 1177</small></dd></div><div><dt>Teren</dt><dd>od 60 m²<small>z otoczeniem zestawu</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega trening.</h2><p>Kalistenika to ćwiczenia z ciężarem własnego ciała: podciąganie, pompki, przysiady, unoszenie nóg w zwisie. Street workout przeniósł ją na ulicę i do parków, z drążkami i poręczami w roli siłowni. Początkujący zaczynają od wiszenia i wiosłowania na niskim drążku, zaawansowani robią figury siłowe i układy na pokazy i zawody. Nie ma zasad gry ani wyniku: każdy trenuje we własnym tempie.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Jak wygląda trening.</b> Wiosłowanie na niskim drążku (1), podciąganie na średnim i wysokim drążku (2), przejście po drabince poziomej (3), pompki na poręczach (4) i ćwiczenia na niskich uchwytach (5).</figcaption></figure><p class="gsp-tip">Spotyka się dwa formaty. <b>Zestaw podstawowy</b> to kilka drążków na różnych wysokościach i poręcze, ok. 6 × 5 m ze strefą bezpieczeństwa. <b>Park street workoutu</b> ma też drabinkę poziomą, drabinki pionowe, ławkę skośną i miejsce do ćwiczeń na podłożu, ok. 11 × 8 m. Różni się od siłowni plenerowej: tu nie ma ruchomych elementów.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest park, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie go zbudować.</h2><p>Park do ćwiczeń jest cichy i nie potrzebuje dużo miejsca, ale dobrze, żeby był widoczny i łatwo dostępny.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Strefa stoi poza pasami 10 m od okien i ulicy, a najlepiej 15 m od okien mieszkań. Obok są ławki, a prowadzi do niej utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Park ok. 11 × 8 m: drążki, drabinka, poręcze, nawierzchnia amortyzująca", "Strefa bez obiektu: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 15 m od okien mieszkań", "Ławka i miejsce na rzeczy", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["osiedla, także w mniejszych przestrzeniach między budynkami", "tereny przy szkołach: lekcje WF i zajęcia pozalekcyjne", "parki, z wyjątkiem parków historycznych, przy alejkach do biegania", "bulwary i ścieżki biegowe: rozgrzewka i ćwiczenia po biegu", "strefy sportu razem z boiskiem, pumptrackiem albo skateparkiem", "przestrzenie pod estakadami i mostami, gdzie dach chroni przed deszczem"])}</div><div><h3>Lepiej unikać</h3>{ul(["parki historyczne, polany parkowe i osie widokowe", "miejsca ukryte i nieoświetlone: park powinien być widoczny z alejek", "miejsca pod koronami drzew: spadające gałęzie i liście na nawierzchni", "bezpośrednie sąsiedztwo placu zabaw dla małych dzieci bez wyraźnego rozdzielenia stref"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują urządzenia, strefę bezpieczeństwa i najbliższe otoczenie.</p></div>
<dl class="gsp-area"><div><dt>Zestaw podstawowy</dt><dd>60 m²<small>ok. 6 × 5 m ze strefą bezpieczeństwa</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:22%"></i></div></div><div><dt>Park street workoutu</dt><dd>120 m²<small>ok. 11 × 8 m z otoczeniem</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:44%"></i></div></div><div><dt>Strefa z miejscem na zawody</dt><dd>270 m²<small>ok. 20 × 12 m z ławkami</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Przykładowa większa strefa, ok. 20 × 12 m.</b> Obok zestawu urządzeń jest miejsce do ćwiczeń na podłożu i rozgrzewki, a wzdłuż ławki dla czekających i widzów pokazów.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski albo z niewielkim spadkiem odwadniającym", "strefa bezpieczeństwa wokół urządzeń wolna od przeszkód: drzew, ławek, krawężników", "drzewa na tyle daleko, żeby korzenie nie niszczyły fundamentów i nawierzchni", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 15 m od okien mieszkań", "strefa bezpieczeństwa według instrukcji producenta, zwykle ok. 1,5–2 m wokół urządzeń", "częściowy cień obok, ale nie nad urządzeniami", "tablica z opisem ćwiczeń i zasadami korzystania"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Konstrukcje mają do ok. 2,5–3 m wysokości. Prosta forma i kolor spójny z małą architekturą pomagają wpisać je w miejsce.", "Jeśli park leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do parku musi dojechać pogotowie i inne służby.", "Park przy trasie biegowej albo boisku przyciąga więcej osób i jest bezpieczniejszy, bo jest widoczny."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Nawierzchnia z granulatu gumowego może przepuszczać wodę, jeśli leży na przepuszczalnej podbudowie. Na gruntach słabo przepuszczalnych potrzebny jest spadek albo drenaż. Fundamenty słupów wymagają nośnego gruntu: przed projektem warto go ocenić. W strefie upadku nie może stać woda ani lód.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry urządzeń.</h2><p>Wysokości poniżej są typowe. Dokładne wymiary, wolną przestrzeń i strefę upadku podaje producent zgodnie z PN-EN 16630.</p></div>
<div class="gsp-types"><article><figure>{type_view(6, 5, 3.2, 40, "6 m", "5 m")}</figure><div class="tx"><p class="k">Typ I</p><h3>Zestaw podstawowy</h3><p class="sub">osiedle, szkoła, skwer</p><dl><div><dt>Strefa z bezpieczeństwem</dt><dd>ok. 6 × 5 m</dd></div><div><dt>Teren z otoczeniem</dt><dd>ok. 60 m²</dd></div><div><dt>Urządzenia</dt><dd>2–3 drążki, poręcze</dd></div><div><dt>Wysokości drążków</dt><dd>ok. 1,0 / 2,0 / 2,4 m</dd></div><div><dt>Źródło</dt><dd>typowe zestawy, zalecenie Gamefields</dd></div></dl></div></article><article><figure>{type_view(11, 8, 7.2, 22, "11 m", "8 m")}</figure><div class="tx"><p class="k">Typ II</p><h3>Park street workoutu</h3><p class="sub">park, bulwar, ośrodek sportu</p><dl><div><dt>Strefa z bezpieczeństwem</dt><dd>ok. 11 × 8 m</dd></div><div><dt>Teren z otoczeniem</dt><dd>ok. 120 m²</dd></div><div><dt>Urządzenia</dt><dd>drążki, drabinka pozioma, poręcze, drabinki, ławka skośna</dd></div><div><dt>Drabinka pozioma</dt><dd>ok. 2,3 m</dd></div><div><dt>Źródło</dt><dd>typowe zestawy, zalecenie Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{heights()}<figcaption><b>Typowe wysokości.</b> Niski drążek ok. 1 m do wiosłowania, średni ok. 2 m i wysoki ok. 2,4 m do podciągania, drabinka pozioma ok. 2,3 m, poręcze ok. 1,1 m z rozstawem ok. 0,5 m, niskie uchwyty ok. 0,3 m. Drążki mają zwykle ok. 3–4 cm średnicy, żeby wygodnie je chwycić.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Stacjonarne urządzenia do ćwiczeń na zewnątrz opisuje PN-EN 16630: wymagania bezpieczeństwa, metody badań, wolną przestrzeń i strefę upadku. Nawierzchnię w strefie upadku dobiera się według PN-EN 1177 (nawierzchnie amortyzujące upadek, krytyczna wysokość upadku). Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak go wykonać.</h2><p>Sztywna konstrukcja w fundamentach i nawierzchnia, która chroni przy upadku.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez zestaw.</b> Słupy stoją w fundamentach betonowych, a pod drążkiem i wokół niego leży nawierzchnia amortyzująca, dobrana do wysokości upadku.</figcaption>{leg(["Drążek stalowy, ok. 3–4 cm średnicy, na stałe połączony ze słupami", "Słup stalowy ocynkowany, malowany proszkowo", "Fundament betonowy według instrukcji producenta, wierzch pod nawierzchnią", "Nawierzchnia amortyzująca w strefie upadku według PN-EN 1177", "Warstwa EPDM na warstwie SBR albo płyty gumowe", "Podbudowa: asfaltobeton albo kruszywo, zależnie od systemu nawierzchni", "Grunt rodzimy zagęszczony"])}</figure>
<div class="gsp-txt"><div><h3>Konstrukcja</h3>{ul(["Słupy i drążki ze stali ocynkowanej albo nierdzewnej, połączenia skręcane lub spawane.", "Fundamenty betonowe według obliczeń producenta: konstrukcja przenosi wymachy i zeskoki.", "Wierzch fundamentu pod nawierzchnią, bez wystających kotew i krawędzi.", "Drążki nie mogą się obracać w uchwytach."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV i ścieranie w miejscach chwytu.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["W strefie upadku: nawierzchnia amortyzująca dobrana według PN-EN 1177 do krytycznej wysokości upadku.", "EPDM wylewany na warstwie SBR: ciągła, bez krawędzi, można malować we wzór.", "Płyty gumowe: szybki montaż, łatwa wymiana uszkodzonego fragmentu.", "Nie beton, kostka ani asfalt w strefie upadku.", "Piasek lub kora tylko tam, gdzie można je stale wyrównywać i uzupełniać."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Nawierzchnia przepuszczalna na przepuszczalnej podbudowie albo spadek ok. 0,5–1%.", "Bez zastoisk wody w strefie upadku: woda zimą zamienia się w lód.", "Przy trudnym gruncie drenaż według opinii geotechnicznej."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka</h3>{ul(["Kolor nawierzchni może wyznaczać strefę bezpieczeństwa wokół urządzeń.", "Grafika na nawierzchni jest możliwa, np. oznaczenie miejsc do ćwiczeń na podłożu.", "Konstrukcja w kolorze spójnym z małą architekturą miejsca."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Park to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie parku.</b> Dwa słupy 4–6 m po przeciwnych stronach, oprawy skierowane na urządzenia. Do treningu wystarcza ok. 50 lx, bez oślepiania osób patrzących w górę na drążek.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 50 lx, równe na całej strefie (zalecenie Gamefields dla treningu rekreacyjnego).", "Dwa słupy 4–6 m po przeciwnych stronach albo oprawy na pobliskich latarniach.", "Sterowanie czasowe: wyłączanie o ustalonej godzinie zmniejsza uciążliwość dla sąsiadów."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki i wieszaki na rzeczy poza strefą bezpieczeństwa.", "Poidełko, kosz na śmieci i stojak rowerowy.", "Tablica z ćwiczeniami i numerem alarmowym, wolne miejsce na udzielenie pierwszej pomocy."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Zieleń wokół parku, ale bez gałęzi nad urządzeniami.", "Drzewa przy ławkach dają cień w czasie przerw.", "Trawnik wokół nawierzchni przyjmuje wodę deszczową."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields. Karta ma charakter informacyjny i nie zastępuje projektu, przepisów ani instrukcji producenta urządzeń. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 1.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o strefach sportu i nawierzchniach.</p></div><ul class="gfb-next"><li><a href="/nawierzchnie-sportowe/"><i>Oferta</i><b>Nawierzchnie sportowe</b><span>EPDM, płyty gumowe i inne systemy z cenami.</span></a></li><li><a href="/karty-sportow/pilka-uliczna-panna/"><i>Karta sportu 01</i><b>Piłka uliczna (panna)</b><span>Małe boisko z bandą, dobre obok parku.</span></a></li><li><a href="/elementy-przestrzeni/"><i>Oferta</i><b>Elementy przestrzeni</b><span>Ławki, słupy i mała architektura z grafiką.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "street-workout.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat zestawu do street workoutu: drążki na trzech wysokościach, drabinka i poręcze",
           f'<rect x="0" y="214" width="422" height="26" fill="{RUBBER}"/>' + elevation(36, 20, 214)
           + text(211, 30, "drążki 1–2,4 m", 15, 800))
(HERE / "street-workout-tile.svg").write_text(TILE, encoding="utf-8")
print("street-workout.html", len(PAGE))
