#!/usr/bin/env python3
"""Karta sportu 08: Tenis (2.12.2026).

Same layout as the other cards (cards_common.py). Facts: ITF rules and ITF / Tennis Australia court guidance
(court 23,77 × 10,97 m doubles, 8,23 m singles, service line 6,40 m from the net, net 0,914 m in the middle and
1,07 m at the posts, posts 0,914 m outside the doubles side line, run-off 6,40 m behind the base line and 3,66 m at
the sides = 36,57 × 18,29 m as in the Studio catalogue; club/recreation minimum 34,75 × 17,07 m; ITF preferred
40,23 × 20,11 m). Distances, lighting and the two-court zone are Gamefields recommendations and labelled as such.

Output: kort-tenisowy.html (page /karty-sportow/kort-tenisowy/, parent 5531) and kort-tenisowy-tile.svg.
"""
import html
import json
import math

from cards_common import *  # noqa: F401,F403
from cards_common import HERE, f

SLUG = "karty-sportow/kort-tenisowy"
URL = "https://www.gamefields.eu/" + SLUG + "/"
CRT, RUNC = "#3C7A6B", "#2B5249"
CL, CW, SW, SV = 23.77, 10.97, 8.23, 6.40     # length, doubles width, singles width, service line from the net
TL, TW = 36.57, 18.29


def court(x0, y0, s, total=(TL, TW), lw=2.0, net=True):
    L, W = total
    o = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(L*s)}" height="{f(W*s)}" fill="{RUNC}"/>']
    X, Y = x0 + (L - CL) / 2 * s, y0 + (W - CW) / 2 * s
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(CL*s)}" height="{f(CW*s)}" fill="{CRT}"/>')
    st = f'stroke="#fff" stroke-width="{lw}" fill="none"'
    mid = X + CL / 2 * s
    ys = Y + (CW - SW) / 2 * s
    o.append(f'<rect x="{f(X)}" y="{f(Y)}" width="{f(CL*s)}" height="{f(CW*s)}" {st}/>')
    o.append(f'<line x1="{f(X)}" y1="{f(ys)}" x2="{f(X+CL*s)}" y2="{f(ys)}" {st}/><line x1="{f(X)}" y1="{f(ys+SW*s)}" x2="{f(X+CL*s)}" y2="{f(ys+SW*s)}" {st}/>')
    for xx in (mid - SV * s, mid + SV * s):
        o.append(f'<line x1="{f(xx)}" y1="{f(ys)}" x2="{f(xx)}" y2="{f(ys+SW*s)}" {st}/>')
    o.append(f'<line x1="{f(mid-SV*s)}" y1="{f(Y+CW/2*s)}" x2="{f(mid+SV*s)}" y2="{f(Y+CW/2*s)}" {st}/>')
    for xx, d in ((X, 1), (X + CL * s, -1)):
        o.append(f'<line x1="{f(xx)}" y1="{f(Y+CW/2*s)}" x2="{f(xx+d*0.3*s)}" y2="{f(Y+CW/2*s)}" {st}/>')
    if net:
        o.append(f'<line x1="{f(mid)}" y1="{f(Y-0.914*s)}" x2="{f(mid)}" y2="{f(Y+(CW+0.914)*s)}" stroke="{INK}" stroke-width="{max(2.5, lw*1.6)}"/>')
        for yy in (Y - 0.914 * s, Y + (CW + 0.914) * s):
            o.append(f'<circle cx="{f(mid)}" cy="{f(yy)}" r="{f(max(2.5, .15*s))}" fill="{INK}"/>')
    return "".join(o)


# ---------- 1. hero ----------
def hero():
    s = 12.5
    c, sn = math.cos(math.pi / 6), math.sin(math.pi / 6)
    P = lambda x, y, z=0: (f((x - y) * c * s), f((x + y) * sn * s - z * s))
    poly = lambda pts, fill, extra="": '<polygon points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="{fill}"{extra}/>'
    pl = lambda pts, col, w=1.6: '<polyline points="' + " ".join(",".join(P(*p)) for p in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    line = lambda a, b, col, w: f'<line x1="{P(*a)[0]}" y1="{P(*a)[1]}" x2="{P(*b)[0]}" y2="{P(*b)[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    X0, Y0 = (TL - CL) / 2, (TW - CW) / 2
    mid = TL / 2
    ys = Y0 + (CW - SW) / 2
    o = [poly([(-6, -6), (44, -6), (44, 26), (-6, 26)], GRASS),
         poly([(-1.2, -1.2), (TL + 1.2, -1.2), (TL + 1.2, TW + 1.2), (-1.2, TW + 1.2)], "#C9C1BB"),
         poly([(TL + 1.2, 7.5), (44, 7.5), (44, 9.3), (TL + 1.2, 9.3)], "#D9D1CB"),
         poly([(0, 0), (TL, 0), (TL, TW), (0, TW)], RUNC),
         poly([(X0, Y0), (X0 + CL, Y0), (X0 + CL, Y0 + CW), (X0, Y0 + CW)], CRT),
         pl([(X0, Y0), (X0 + CL, Y0), (X0 + CL, Y0 + CW), (X0, Y0 + CW), (X0, Y0)], "#fff"),
         pl([(X0, ys), (X0 + CL, ys)], "#fff"), pl([(X0, ys + SW), (X0 + CL, ys + SW)], "#fff"),
         pl([(mid - SV, ys), (mid - SV, ys + SW)], "#fff"), pl([(mid + SV, ys), (mid + SV, ys + SW)], "#fff"),
         pl([(mid - SV, TW / 2), (mid + SV, TW / 2)], "#fff")]
    o.append(line((mid, Y0 - .914, 0), (mid, Y0 - .914, 1.07), INK, 3) + line((mid, Y0 + CW + .914, 0), (mid, Y0 + CW + .914, 1.07), INK, 3))
    o.append(poly([(mid, Y0 - .914, .2), (mid, Y0 + CW + .914, .2), (mid, Y0 + CW + .914, 1.07), (mid, TW / 2, .914), (mid, Y0 - .914, 1.07)], "#fff", f' fill-opacity=".45" stroke="{INK}" stroke-width="1"'))
    for a, b in (((0, 0), (TL, 0)), ((0, 0), (0, TW))):
        o.append(poly([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], 3.5), (a[0], a[1], 3.5)], "#2C2140", ' fill-opacity=".22"'))
    for a, b in (((TL, 0), (TL, TW)), ((0, TW), (TL, TW))):
        o.append(poly([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], 3.5), (a[0], a[1], 3.5)], "#fff", ' fill-opacity=".12" stroke="#CFC6D8" stroke-width="1"'))
        n = 8
        for k in range(n + 1):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            o.append(line((x, y, 0), (x, y, 3.5), "#8C7A88", 1.3))
    for (px, py, col) in ((X0 - 1, Y0 + 3, PINK), (X0 + CL + 1, Y0 + 7.5, "#6336F5")):
        a, b = P(px, py, 0), P(px, py, 1.7)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="5" stroke-linecap="round"/><circle cx="{b[0]}" cy="{f(float(b[1])-6)}" r="6" fill="{col}"/>')
    bx, by = P(mid + 4, 7, 2.2)
    o.append(f'<circle cx="{bx}" cy="{by}" r="4" fill="#E8F55A" stroke="{INK}" stroke-width="1.2"/>')
    for bx0 in (8, 22):
        o.append(poly([(bx0, TW + 2.2, .45), (bx0 + 3, TW + 2.2, .45), (bx0 + 3, TW + 2.7, .45), (bx0, TW + 2.7, .45)], "#C99A6B"))
    for (lx, ly) in ((-2, -2), (-2, TW + 2), (TL + 2, -2), (TL + 2, TW + 2)):
        a, b = P(lx, ly, 0), P(lx, ly, 8)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="2.6"/><rect x="{f(float(b[0])-8)}" y="{f(float(b[1])-3)}" width="16" height="5" rx="2" fill="{INK}"/>')
    for (tx, ty, r) in ((-4.5, 4, 2.4), (-4.5, 16, 2.6), (42, -3, 2.4), (42, 22, 2.2), (14, 24.5, 2.4), (28, 24.5, 2.2)):
        a, b = P(tx, ty, 0), P(tx, ty, 4.2)
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                 f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                 f'<circle cx="{b[0]}" cy="{f(float(b[1])-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                 f'<circle cx="{f(float(b[0])-r*s*.25)}" cy="{f(float(b[1])-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>')
    return svg("-300 -200 760 600", "Ilustracja: kort tenisowy 23,77 × 10,97 m z wybiegami, siatką, ogrodzeniem, ławkami i oświetleniem", "".join(o))


# ---------- 2. lines of the court ----------
def game():
    s = 17
    x0, y0 = 30, 20
    X, Y = x0 + (TL - CL) / 2 * s, y0 + (TW - CW) / 2 * s
    mid = X + CL / 2 * s
    ys = Y + (CW - SW) / 2 * s
    o = [f'<rect width="{f(TL*s+60)}" height="{f(TW*s+80)}" fill="#F4EEE8"/>', court(x0, y0, s)]
    o.append(f'<path d="M{f(X-0.5*s)} {f(ys+SW*s-1.0*s)} Q {f(mid)} {f(Y-1.5*s)} {f(mid+SV*s-1.2*s)} {f(ys+1.2*s)}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 6"/>')
    o.append(f'<circle cx="{f(mid+SV*s-1.2*s)}" cy="{f(ys+1.2*s)}" r="6" fill="#E8F55A" stroke="{INK}" stroke-width="1.5"/>')
    for (x, y, n) in ((X + 2 * s, Y - 0.5 * s - 10, 1), (X + 3 * s, ys + 0.5 * s + 4, 2), (mid + SV * s / 2, Y + CW / 2 * s - 14, 3), (mid, Y + (CW + 0.914) * s + 22, 4)):
        o.append(badge(x, y, n))
    o.append(f'<rect x="{f(x0+TL*s/2-190)}" y="{f(y0+TW*s+22)}" width="380" height="28" rx="14" fill="#fff"/>' + text(x0 + TL * s / 2, y0 + TW * s + 41, "deble: pas boczny w grze · single: linie wewnętrzne", 13, 800))
    return svg(f"0 0 {f(TL*s+60)} {f(TW*s+80)}", "Linie kortu tenisowego: kort deblowy 23,77 × 10,97 m, linie singlowe 8,23 m, pola serwisowe 6,40 m od siatki", "".join(o))


# ---------- 3. site plan ----------
def site():
    o = ['<defs><marker id="art8" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzt8" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="640" height="600" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="420" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(242, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(12):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    s = 9.0
    o.append(f'<rect x="0" y="80" width="640" height="{f(10*s)}" fill="url(#hzt8)"/>')
    o.append(f'<line x1="0" y1="{f(80+20*s)}" x2="640" y2="{f(80+20*s)}" stroke="#6336F5" stroke-width="2.5" stroke-dasharray="9 7"/>')
    o.append(f'<rect x="0" y="540" width="640" height="60" fill="#9D948E"/><rect x="0" y="568" width="640" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, 562, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(540-10*s)}" width="640" height="{f(10*s)}" fill="url(#hzt8)"/>')
    zx, zy = 110, 80 + 21 * s
    o.append(f'<rect x="{f(zx-5)}" y="{f(zy-5)}" width="{f(TL*s+10)}" height="{f(TW*s+10)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    o.append(court(zx, zy, s, lw=1.2))
    o.append(f'<rect x="{f(zx+TL*s+12)}" y="{f(zy+8*s)}" width="{f(640-zx-TL*s-12)}" height="{f(1.8*s)}" fill="#D9D1CB"/>')
    o.append(f'<path d="M600 {f(zy+8*s)} V 532" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#art8)"/>')
    for (tx, ty, r) in ((50, 330, 22), (60, 440, 18), (560, 300, 22)):
        o.append(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{ty-6}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="500" y1="84" x2="500" y2="{f(80+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#art8)" marker-end="url(#art8)"/>' + text(510, 80 + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    o.append(f'<line x1="470" y1="84" x2="470" y2="{f(80+20*s-2)}" stroke="#6336F5" stroke-width="1.8" marker-start="url(#art8)" marker-end="url(#art8)"/>' + text(460, 80 + 15 * s, "20 m", 14, 800, "#6336F5", "end"))
    o.append(badge(zx + TL / 2 * s, zy - 22, 1))
    o.append(badge(610, 100, 2, PINK))
    o.append(badge(610, 80 + 20 * s - 14, 3, "#6336F5"))
    o.append(badge(zx - 20, zy + TW / 2 * s, 4, "#C98E6B"))
    o.append(badge(560, zy + 9 * s - 18, 5, MUTED))
    o.append(badge(600, 500, 6, ORANGE))
    return svg("0 0 640 600", "Plan sytuacyjny kortu tenisowego: min. 10 m od okien i ulicy, zalecane 20 m od okien, ogrodzenie, dojście i dojazd służb", "".join(o))


# ---------- 4. two courts ----------
def zone():
    s = 9.5
    o = [f'<rect width="760" height="440" fill="{GRASS}"/>', f'<rect x="30" y="30" width="{f(TL*s+20)}" height="{f(2*TW*s+20)}" fill="#C9C1BB"/>']
    for j in range(2):
        o.append(court(40, 40 + j * TW * s, s, lw=1.3))
    o.append(f'<rect x="40" y="40" width="{f(TL*s)}" height="{f(2*TW*s)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<line x1="40" y1="{f(40+TW*s)}" x2="{f(40+TL*s)}" y2="{f(40+TW*s)}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 5"/>')
    o.append(f'<rect x="{f(40+TL*s+30)}" y="40" width="70" height="{f(2*TW*s)}" fill="#D9D1CB"/>')
    for k in range(4):
        o.append(f'<rect x="{f(40+TL*s+52)}" y="{f(60+k*85)}" width="12" height="60" fill="#C99A6B" stroke="{INK}" stroke-width="1.2"/>')
    o.append(text(40 + TL * s + 65, 30, "ławki", 12, 800, MUTED))
    o.append(dim_h(40, 40 + TL * s, 2 * TW * s + 62, "36,6 m"))
    o.append(dim_v(40 + TL * s + 120, 40, 40 + 2 * TW * s, "ok. 36,6 m"))
    return svg("0 0 760 440", "Dwa korty tenisowe obok siebie, ok. 36,6 × 36,6 m, z pasem ławek", "".join(o))


# ---------- 5, 6. types ----------
def type_view(total, s, ll, lw_):
    L, W = total
    o = [court(50, 30, s, total=total, lw=1.4), dim_h(50, 50 + L * s, 30 + W * s + 22, ll), dim_v(50 + L * s + 22, 30, 30 + W * s, lw_)]
    return svg(f"0 0 {f(L*s+140)} {f(W*s+70)}", f"Schemat kortu tenisowego z wybiegami {ll} × {lw_}", "".join(o))


# ---------- 7. net ----------
def net():
    s, g = 48, 230
    a, b = 120, 120 + (CW + 2 * 0.914) * s
    o = [f'<rect x="0" y="{g}" width="880" height="30" fill="{RUNC}"/><rect x="{f(a+0.914*s)}" y="{g}" width="{f(CW*s)}" height="5" fill="{CRT}"/>']
    o.append(f'<rect x="{f(a-6)}" y="{f(g-1.07*s)}" width="12" height="{f(1.07*s)}" fill="{INK}"/><rect x="{f(b-6)}" y="{f(g-1.07*s)}" width="12" height="{f(1.07*s)}" fill="{INK}"/>')
    top = f"M{f(a)} {f(g-1.07*s)} Q {f((a+b)/2)} {f(g-0.758*s)} {f(b)} {f(g-1.07*s)}"
    o.append(f'<path d="{top} L {f(b)} {f(g-0.1*s)} L {f(a)} {f(g-0.1*s)} Z" fill="#E2DCD5" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<path d="{top}" fill="none" stroke="#fff" stroke-width="5"/>')
    o.append(f'<line x1="{f((a+b)/2)}" y1="{f(g-0.914*s)}" x2="{f((a+b)/2)}" y2="{g}" stroke="#fff" stroke-width="4"/>')
    o.append(dim_v(a - 20, g - 1.07 * s, g, "1,07 m", right=False))
    o.append(dim_v((a + b) / 2 + 20, g - 0.914 * s, g, "0,914 m"))
    o.append(dim_h(a, b, 120, "12,80 m między słupkami (słupki 0,914 m za liniami deblowymi)", below=False))
    o.append(dim_h(a + 0.914 * s, a + (0.914 + CW) * s, g + 44, "10,97 m kort deblowy"))
    return svg("0 0 880 320", "Siatka tenisowa: 0,914 m pośrodku, 1,07 m przy słupkach, słupki 0,914 m za liniami deblowymi", "".join(o))


# ---------- 8. cross-section ----------
def section():
    o = ['<defs><pattern id="grt9" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agt9" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern></defs>',
         '<rect x="0" y="300" width="900" height="80" fill="url(#grt9)"/>',
         '<rect x="20" y="272" width="860" height="28" fill="url(#agt9)"/>',
         '<rect x="20" y="258" width="860" height="14" fill="#55504D"/>',
         f'<rect x="20" y="254" width="860" height="4" fill="{CRT}"/>']
    o.append('<rect x="400" y="258" width="60" height="90" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="424" y="258" width="12" height="60" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="425" y="140" width="10" height="170" fill="{INK}"/>')
    o.append(f'<rect x="435" y="146" width="200" height="98" fill="#E2DCD5" stroke="{INK}" stroke-width="1.2"/><line x1="435" y1="146" x2="635" y2="146" stroke="#fff" stroke-width="4"/>')
    o.append('<rect x="750" y="258" width="60" height="100" fill="#B8B0AA" stroke="#47132D" stroke-width="1.5"/>')
    o.append(f'<rect x="774" y="20" width="10" height="290" fill="{INK}"/><rect x="784" y="28" width="12" height="226" fill="#2C2140" fill-opacity=".35"/>')
    o.append(f'<line x1="120" y1="242" x2="220" y2="242" stroke="{MUTED}" stroke-width="1.5"/>' + text(170, 234, "spadek 0,5–1%", 12, 800, MUTED))
    for (x, y, n) in ((430, 120, 1), (460, 330, 2), (830, 110, 3), (830, 330, 4), (300, 246, 5), (300, 266, 6), (300, 288, 7)):
        o.append(badge(x, y, n))
    return svg("0 0 900 380", "Przekrój: słupek siatki w tulei, ogrodzenie z siatką i osłoną przeciwwiatrową, nawierzchnia akrylowa na asfaltobetonie i podbudowie", "".join(o))


# ---------- 9. lighting ----------
def light():
    o = ['<defs><linearGradient id="cone8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%110+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="60" y="258" width="780" height="6" fill="{CRT}"/>')
    for px in (60, 320, 580, 840):
        dirn = 1 if px < 450 else -1
        o.append(f'<polygon points="{px},44 {px+dirn*30},258 {px+dirn*260},258" fill="url(#cone8)" opacity=".8"/>')
        o.append(f'<rect x="{px-3}" y="40" width="6" height="220" fill="#8C7A88"/><rect x="{px-10}" y="36" width="20" height="9" rx="2" fill="#FFE57A"/>')
    o.append(f'<rect x="447" y="{f(258-1.07*30)}" width="6" height="{f(1.07*30)}" fill="{INK}"/>')
    o.append(f'<rect x="{f(450-50)}" y="200" width="100" height="22" rx="11" fill="{LIME}"/>' + text(450, 215, "ok. 200 lx", 12, 800))
    o.append(text(60, 28, "8–10 m", 13, 800, "#fff"))
    return svg("0 0 900 300", "Oświetlenie kortu tenisowego: cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków, ok. 200 lx", "".join(o))


FAQ = [
    ("Ile miejsca potrzeba?", "Kort deblowy ma 23,77 × 10,97 m. Z wybiegami rekreacyjnie potrzeba min. ok. 34,8 × 17,1 m (ok. 600 m²), a według zaleceń ITF dla zawodów 36,6 × 18,3 m (ok. 670 m²). Do tego dochodzą dojście i ławki."),
    ("Jak daleko od bloków?", "Przepisy wymagają min. 10 m od okien pomieszczeń na pobyt ludzi, od granicy ulicy i od miejsc na odpady. Uderzenia piłki i głosy graczy słychać, ale ciszej niż przy koszykówce czy pickleballu. Zalecamy min. 20 m od okien mieszkań."),
    ("Jaka nawierzchnia jest najlepsza?", "Na obiektach publicznych najczęściej nawierzchnia akrylowa na asfaltobetonie albo betonie: działa przy każdej pogodzie i wymaga mało pracy. Kort ziemny (mączka ceglana) jest miękki dla stawów, ale potrzebuje codziennej pielęgnacji. Sztuczna trawa z piaskiem jest kompromisem."),
    ("Czy na korcie można grać w inne gry?", "Tak. Na korcie tenisowym dorysowuje się linie pickleballa albo mini tenisa dla dzieci innym kolorem. Na powierzchni jednego kortu mieszczą się cztery boiska do pickleballa."),
    ("Jak ustawić kort?", "Dłuższą osią z północy na południe, z niewielkim odchyleniem, żeby niskie słońce rano i wieczorem nie świeciło graczom w oczy."),
    ("Czy jest norma dla kortu?", "Wymiary kortu i siatki opisują przepisy ITF. Wyposażenie do tenisa opisuje PN-EN 1510, nawierzchnie syntetyczne PN-EN 14877, a oświetlenie obiektów sportowych PN-EN 12193. Przeglądy prowadzi się według PN-EN 1176-7."),
]

PROF = [("Kto gra", None, "Dzieci, młodzież, dorośli, seniorzy", "Single i deble, lekcje, kluby i gra rekreacyjna. Tenis gra się przez całe życie."),
        ("Próg wejścia", 3, "Średni", "Potrzebne są rakieta i piłki, a na początek kilka lekcji. Mini tenis ułatwia start dzieciom."),
        ("Infrastruktura", 4, "Nawierzchnia, siatka, ogrodzenie", "Duża równa nawierzchnia, siatka na słupkach i ogrodzenie 3–4 m."),
        ("Sezon", None, "Wiosna–jesień", "Gra przy suchej pogodzie. Kort akrylowy szybko schnie, ziemny wymaga przygotowania po zimie."),
        ("Hałas", 3, "Umiarkowany", "Uderzenia piłki i głosy graczy. Ciszej niż przy koszykówce i pickleballu."),
        ("Utrzymanie", 2, "Niskie przy akrylu", "Akryl: czyszczenie i odnawianie co kilka lat. Mączka: codzienne polewanie i wyrównywanie."),
        ("Krajobraz", 3, "Obiekt widoczny", "Płaski kort, ale ogrodzenie 3–4 m i słupy oświetlenia są widoczne z daleka."),
        ("Przyroda", None, "Nawierzchnia utwardzona", "Ok. 600–670 m² nawierzchni na kort. Wodę deszczową trzeba odprowadzić."),
        ("Wartość społeczna", 4, "Wysoka", "Szkółki dla dzieci, ligi amatorskie, gra seniorów, lekcje WF i turnieje lokalne.")]

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
        {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
        {"@type": "ListItem", "position": 3, "name": "Kort tenisowy", "item": URL}]},
    {"@type": "Article", "headline": "Tenis — karta sportu: kort, wymiary, siatka, lokalizacja",
     "description": "Karta sportu: tenis. Kort 23,77 × 10,97 m, siatka 0,914 / 1,07 m, nawierzchnia z wybiegami od 34,75 × 17,07 m, potrzebny teren, orientacja, odległości od okien, nawierzchnie, oświetlenie i utrzymanie.",
     "inLanguage": "pl-PL", "mainEntityOfPage": URL, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
     "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": "Tenis"}, "dateModified": "2026-12-02"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

BODY = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / Tenis</p>
<p class="gsp-badge"><b>08</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">Tenis.</h1>
<div class="gsp-herogrid"><div><p class="lead">Gra rakietowa przez siatkę, jeden na jednego albo dwóch na dwóch. Tenis gra się przez całe życie: od mini tenisa dla dzieci po ligi seniorów. Publiczny kort z twardą nawierzchnią służy szkole, klubowi i mieszkańcom, a po dorysowaniu linii także graczom pickleballa.</p></div>
<figure class="gsp-herofig">{hero()}</figure></div>
<dl class="gfb-nums"><div><dt>Gra</dt><dd>1 na 1<small>albo 2 na 2 (deble)</small></dd></div><div><dt>Kort</dt><dd>23,77 × 10,97 m<small>single: 8,23 m szerokości</small></dd></div><div><dt>Siatka</dt><dd>0,914 m<small>pośrodku, 1,07 m przy słupkach</small></dd></div><div><dt>Teren</dt><dd>od 600 m²<small>z wybiegami, bez dojścia</small></dd></div></dl>
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">Na czym polega gra.</h2><p>Gracze odbijają piłkę rakietą nad siatką tak, żeby rywal nie zdołał jej odegrać. Piłka może odbić się po każdej stronie najwyżej raz. Serwuje się po skosie, do pola serwisowego rywala. W singlu gra się między wewnętrznymi liniami bocznymi, w deblu na całej szerokości kortu. Punkty liczy się w gemach (15, 30, 40, gem), gemy w setach, a mecz trwa do dwóch albo trzech wygranych setów.</p></div>
<figure class="gsp-fig">{game()}<figcaption><b>Linie kortu.</b> Linia końcowa (1), wewnętrzne linie boczne singla (2), pola serwisowe 6,40 m od siatki z linią środkową (3) i siatka na słupkach (4). Serwis leci po skosie do pola serwisowego rywala.</figcaption></figure><p class="gsp-tip">Spotyka się trzy wielkości. <b>Kort rekreacyjny</b> z wybiegami ma min. ok. 34,8 × 17,1 m. <b>Kort według zaleceń ITF</b> dla zawodów ma 36,6 × 18,3 m, a <b>preferowany przez ITF</b> 40,2 × 20,1 m. Na korcie można dorysować linie mini tenisa albo pickleballa innym kolorem.</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>Dla kogo jest kort, ile wymaga i co daje okolicy. Paski pokazują poziom w skali 1–5.</p></div>
{prof(PROF)}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">Gdzie go zbudować.</h2><p>Kort zajmuje dużo miejsca, ale jest stosunkowo cichy. Dobrze sprawdza się przy szkołach, w parkach i ośrodkach sportu.</p></div>
<figure class="gsp-fig">{site()}<figcaption><b>Plan sytuacyjny, przykład.</b> Kort stoi poza pasami 10 m od okien i ulicy, a najlepiej 20 m od okien mieszkań. Dłuższa oś biegnie z północy na południe. Prowadzi do niego utwardzone dojście, którym dojadą też służby.</figcaption>{leg(["Kort z wybiegami 36,6 × 18,3 m, ogrodzenie 3–4 m", "Strefa bez kortu: min. 10 m od okien, ulicy i miejsc na odpady", "Zalecana granica: 20 m od okien mieszkań", "Ławki przy wejściu na kort", "Utwardzone dojście, min. 1,8 m szerokości", "Dojazd pogotowia i służb"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(["tereny przy szkołach: lekcje WF, szkółki i zajęcia pozalekcyjne", "ośrodki sportu i kluby tenisowe", "parki, z wyjątkiem parków historycznych", "osiedla z dużą przestrzenią wspólną, z dala od okien", "strefy sportu razem z boiskiem wielofunkcyjnym albo boiskami do pickleballa", "miejsce po starym korcie albo placu asfaltowym: można je odnowić"])}</div><div><h3>Lepiej unikać</h3>{ul(["miejsca tuż pod oknami mieszkań, szpitali i domów opieki", "parki historyczne, polany parkowe i osie widokowe", "miejsca pod koronami drzew: liście i owoce robią nawierzchnię śliską", "miejsca otwarte na silny wiatr bez osłon"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>Powierzchnie obejmują kort z wybiegami. Do tego dochodzą dojście, ławki i zieleń.</p></div>
<dl class="gsp-area"><div><dt>Kort rekreacyjny</dt><dd>600 m²<small>min. ok. 34,8 × 17,1 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:44%"></i></div></div><div><dt>Kort według ITF</dt><dd>670 m²<small>36,6 × 18,3 m, jak w Studiu</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:50%"></i></div></div><div><dt>Dwa korty</dt><dd>1340 m²<small>ok. 36,6 × 36,6 m</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:100%"></i></div></div></dl>
<figure class="gsp-fig">{zone()}<figcaption><b>Dwa korty obok siebie, ok. 36,6 × 36,6 m.</b> Korty mają wspólny wybieg między sobą, a przy wejściu pas z ławkami. Między kortami warto postawić siatkę rozdzielającą.</figcaption></figure>
<div class="gsp-txt">
<div><h3>Cechy terenu</h3>{ul(["teren płaski, tylko ze spadkiem odwadniającym", "dłuższa oś kortu z północy na południe, żeby niskie słońce nie świeciło graczom w oczy", "drzewa na tyle daleko, żeby korzenie nie podnosiły nawierzchni", "min. 10 m od granicy ulicy, okien pomieszczeń na pobyt ludzi i miejsc na odpady (przepisy techniczno-budowlane)"])}</div>
<div><h3>Zalecamy</h3>{ul(["min. 20 m od okien mieszkań", "wybiegi min. 6,40 m za liniami końcowymi i 3,66 m z boków (ITF)", "ogrodzenie 3–4 m, z osłoną przeciwwiatrową na krótszych bokach", "przy kilku kortach siatki rozdzielające i wspólny pas ławek"])}</div>
<div><h3>Powiązanie z otoczeniem</h3>{ul(["Kort jest płaski, ale ogrodzenie i oświetlenie są widoczne. Warto dobrać ich kolor do otoczenia.", "Jeśli kort leży z dala od chodników, potrzebne jest utwardzone dojście o szerokości min. 1,8 m.", "Do kortu musi dojechać pogotowie i inne służby.", "Przy szkole kort może być dostępny dla mieszkańców po lekcjach: wtedy warto zaplanować osobne wejście i system rezerwacji."], "gsp-list dot")}</div>
<div><h3>Grunt i woda</h3><p>Kort akrylowy nie przepuszcza wody, więc woda musi spłynąć: wystarcza spadek ok. 0,5–1% w jednym kierunku, w poprzek albo wzdłuż kortu. Kort ziemny przepuszcza wodę i potrzebuje drenażu pod spodem. Asfaltobeton i beton potrzebują nośnej podbudowy, a przed projektem trzeba ocenić grunt.</p></div>
</div></div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">Parametry kortu.</h2><p>Wymiary kortu i siatki według przepisów ITF. Wielkość wybiegów zależy od poziomu gry.</p></div>
<div class="gsp-types"><article><figure>{type_view((34.75, 17.07), 11, "34,75 m", "17,07 m")}</figure><div class="tx"><p class="k">Typ I</p><h3>Kort rekreacyjny</h3><p class="sub">szkoła, park, osiedle</p><dl><div><dt>Kort deblowy</dt><dd>23,77 × 10,97 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>min. 34,75 × 17,07 m</dd></div><div><dt>Wybiegi</dt><dd>5,49 m za liniami, 3,05 m z boków</dd></div><div><dt>Ogrodzenie</dt><dd>3–4 m</dd></div><div><dt>Źródło</dt><dd>ITF, Tennis Australia</dd></div></dl></div></article><article><figure>{type_view((TL, TW), 10.45, "36,57 m", "18,29 m")}</figure><div class="tx"><p class="k">Typ II</p><h3>Kort według zaleceń ITF</h3><p class="sub">kluby, ośrodki sportu, turnieje</p><dl><div><dt>Kort deblowy</dt><dd>23,77 × 10,97 m</dd></div><div><dt>Nawierzchnia z wybiegami</dt><dd>36,57 × 18,29 m</dd></div><div><dt>Wybiegi</dt><dd>6,40 m za liniami, 3,66 m z boków</dd></div><div><dt>Preferowany przez ITF</dt><dd>40,23 × 20,11 m</dd></div><div><dt>Źródło</dt><dd>ITF, Studio Gamefields</dd></div></dl></div></article></div>
<figure class="gsp-fig" style="margin-top:12px">{net()}<figcaption><b>Siatka.</b> Wysokość 0,914 m pośrodku, przytrzymywana taśmą środkową, i 1,07 m przy słupkach. Słupki stoją 0,914 m za liniami deblowymi. Pola serwisowe kończą się 6,40 m od siatki.</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>Wymiary kortu, linii i siatki opisują przepisy ITF (Międzynarodowej Federacji Tenisowej). Wyposażenie do tenisa, m.in. słupki i siatki, opisuje PN-EN 1510. Nawierzchnie syntetyczne opisuje PN-EN 14877, a oświetlenie obiektów sportowych PN-EN 12193. Przeglądy i konserwację prowadzi się podobnie jak dla placów zabaw, według PN-EN 1176-7.</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">Jak go wykonać.</h2><p>Równa nawierzchnia, stabilna siatka i ogrodzenie, które zatrzyma piłkę i wiatr.</p></div>
<figure class="gsp-fig">{section()}<figcaption><b>Przekrój przez słupek siatki i ogrodzenie.</b> Słupek stoi w tulei w fundamencie. Ogrodzenie ma siatkę i osłonę przeciwwiatrową.</figcaption>{leg(["Siatka na słupkach, 1,07 m przy słupkach, taśma środkowa", "Fundament z tuleją na słupek", "Ogrodzenie 3–4 m z siatki, osłona przeciwwiatrowa", "Fundament słupka ogrodzenia", "Nawierzchnia akrylowa z liniami", "Warstwa nośna: asfaltobeton albo beton", "Podbudowa z kruszywa na zagęszczonym gruncie"])}</figure>
<div class="gsp-txt"><div><h3>Siatka i ogrodzenie</h3>{ul(["Słupki w tulejach z mechanizmem naciągu siatki i taśmą środkową.", "Ogrodzenie 3–4 m z siatki na słupach stalowych, z furtką.", "Osłona przeciwwiatrowa na krótszych bokach: piłka mniej zbacza, a tło jest spokojniejsze dla oczu.", "Przy kilku kortach siatki rozdzielające między nimi."], "gsp-list dot")}</div><div><h3>Ochrona stali</h3>{ul(["Stal nierdzewna albo zabezpieczenie: śrutowanie i ocynk lub malowanie proszkowe na podkładzie cynkowym.", "Powłoki odporne na UV.", "Farby i impregnaty bez substancji toksycznych."], "gsp-list dot")}</div><div><h3>Nawierzchnia</h3>{ul(["Akryl na asfaltobetonie albo betonie: działa przy każdej pogodzie, mało pracy przy utrzymaniu.", "Akryl z warstwą amortyzującą: bardziej miękki dla stawów.", "Mączka ceglana: miękka i tradycyjna, ale wymaga codziennej pielęgnacji i przygotowania po zimie.", "Sztuczna trawa z piaskiem: kompromis, potrzebne szczotkowanie i uzupełnianie piasku."], "gsp-list dot")}</div><div><h3>Odwodnienie</h3>{ul(["Kort twardy: spadek ok. 0,5–1% w jednym kierunku, bez zastoisk wody.", "Kort ziemny: przepuszczalne warstwy i drenaż pod spodem.", "Odwodnienie liniowe przy krawędzi albo spływ na trawnik."], "gsp-list dot")}</div><div class="wide"><h3>Kolorystyka i linie</h3>{ul(["Kort i wybiegi w dwóch kolorach, np. niebieski i zielony albo dwa odcienie zieleni.", "Linie białe, 2,5–5 cm, linia końcowa do 10 cm.", "Linie pickleballa albo mini tenisa w innym kolorze niż tenisowe.", "Grafika na wybiegach jest możliwa, pole gry lepiej zostawić spokojne."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>Kort to także miejsce dookoła: oświetlenie, ławki i rośliny.</p></div>
<figure class="gsp-fig dark">{light()}<figcaption><b>Oświetlenie kortu.</b> Słupy 8–10 m wzdłuż dłuższych boków, oprawy skierowane na kort. Mała, szybka piłka wymaga dużo światła: ok. 200 lx do gry rekreacyjnej.</figcaption></figure>
<div class="gsp-txt"><div><h3>Oświetlenie</h3>{ul(["Natężenie ok. 200 lx, równomierność ok. 0,6 (gra rekreacyjna, PN-EN 12193). Na zawody więcej.", "Cztery do sześciu słupów 8–10 m wzdłuż dłuższych boków, poza wybiegami.", "Oprawy bez oślepiania graczy patrzących w górę przy serwisie i sąsiadów."], "gsp-list dot")}</div><div><h3>Miejsce odpoczynku</h3>{ul(["Ławki przy siatce albo przy wejściu na kort, poza wybiegami.", "Poidełko, kosze na śmieci, stojaki rowerowe, tablica z rezerwacjami.", "Zadaszenie albo cień przy ławkach."], "gsp-list dot")}</div><div class="wide"><h3>Zieleń</h3>{ul(["Pas drzew i krzewów wokół kortu osłania przed wiatrem.", "Bez drzew nad nawierzchnią i tuż przy ogrodzeniu: liście zatykają odwodnienie.", "Trawnik albo ogród deszczowy przy krawędzi może przyjmować wodę spływającą z kortu."], "gsp-list dot")}</div></div></div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)}</div>
<p class="gsp-src">Opracowanie: Gamefields na podstawie przepisów i wytycznych ITF. Karta ma charakter informacyjny i nie zastępuje projektu ani przepisów. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: 2.12.2026.</p></div></section>
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>Więcej o kortach i grach rakietowych.</p></div><ul class="gfb-next"><li><a href="/kort-tenisowy/"><i>Oferta</i><b>Kort tenisowy</b><span>36,6 × 18,3 m: wygląd, nawierzchnia i wycena.</span></a></li><li><a href="/karty-sportow/pickleball/"><i>Karta sportu 07</i><b>Pickleball</b><span>Cztery boiska na powierzchni jednego kortu.</span></a></li><li><a href="/karty-sportow/boisko-wielofunkcyjne/"><i>Karta sportu 06</i><b>Boisko wielofunkcyjne</b><span>Koszykówka i siatkówka na jednej nawierzchni.</span></a></li></ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li></ul></div></section>
</div>"""

PAGE = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n"
        + BODY + "\n<!-- /wp:html -->")
assert "&&" not in PAGE
(HERE / "kort-tenisowy.html").write_text(PAGE, encoding="utf-8")

TILE = svg("0 0 422 252", "Schemat kortu tenisowego: 23,77 × 10,97 m, z wybiegami 36,6 × 18,3 m",
           f'<rect x="41" y="56" width="{f(TL*6.6+10)}" height="{f(TW*6.6+10)}" fill="none" stroke="{INK}" stroke-width="9" rx="6"/>' + court(46, 61, 6.6, lw=1.3)
           + f'<g stroke="{MUTED}" stroke-width="1.5"><line x1="46" y1="38" x2="{f(46+TL*6.6)}" y2="38"/><line x1="46" y1="32" x2="46" y2="44"/><line x1="{f(46+TL*6.6)}" y1="32" x2="{f(46+TL*6.6)}" y2="44"/></g>'
           + text(46 + TL * 6.6 / 2, 28, "36,6 × 18,3 m", 15, 800))
(HERE / "kort-tenisowy-tile.svg").write_text(TILE, encoding="utf-8")
print("kort-tenisowy.html", len(PAGE))
