"""Generic sport card (karta sportu) renderer for cards 13+ (4.12.2026).

Same page layout and CSS as cards 01-12 (cards_common.STYLE). A card is a dict of texts plus simple geometry in metres;
the drawings (hero isometry, how-to-use figure, site plan, larger zone, type schemes, heights, cross-section,
lighting, catalogue tile) are generated from that geometry, so every card keeps the same drawing language.

Geometry primitives (metres; top views: x right, y down; front views: x right, y up; iso: x, y on the ground, z up):
  top:   ("rect", x, y, w, h, fill[, stroke]), ("circ", cx, cy, r, fill), ("path", [(x, y)...], width, colour),
         ("line", x1, y1, x2, y2, colour, px), ("txt", x, y, text[, size, colour]), ("tree", x, y, r)
  front: ("rect", x, w, h, fill[, y0]), ("poly", [(x, y)...], fill), ("line", x1, y1, x2, y2, colour, px),
         ("post", x, h), ("txt", x, y, text[, size, colour]), ("dim", x, h, label)   # dim = height label above x
  iso:   ("box", x, y, w, d, h, fill[, z0]), ("poly", [(x, y, z)...], fill), ("path", [(x, y)...], width, fill[, z]),
         ("bar", (x, y, z), (x, y, z), colour, px), ("post", x, y, h), ("tree", x, y, r), ("lamp", x, y),
         ("wedge", x, y, w, d, h, fill, rise)  # rise: "+x", "-x", "+y", "-y" = direction in which the top goes up
"""
import html
import json
import math

from cards_common import (STYLE, FONT, INK, MUTED, LIME, GREEN, GRASS, ORANGE, PINK, svg, text, dim_h, dim_v, badge, prof, ul, leg)
from cards_common import f

VIOLET = "#6336F5"
CONCRETE, PAVE, ASPHALT, RUBBER, WOOD, SAND, GRAVEL, STEEL = "#C9C1BB", "#D9D1CB", "#55505C", "#C8553D", "#C99A6B", "#E8D6A8", "#D6C6A4", "#2C2140"


def shade(hexc, k):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * k))) for v in (r, g, b))


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- top view
def top_prims(prims, s, ox, oy):
    o = []
    X = lambda x: ox + x * s
    Y = lambda y: oy + y * s
    for p in prims:
        k = p[0]
        if k == "rect":
            _, x, y, w, h, fill, *st = p
            stroke = f' stroke="{st[0]}" stroke-width="2"' if st else ""
            o.append(f'<rect x="{f(X(x))}" y="{f(Y(y))}" width="{f(w*s)}" height="{f(h*s)}" fill="{fill}"{stroke}/>')
        elif k == "circ":
            _, cx, cy, r, fill, *st = p
            stroke = f' stroke="{st[0]}" stroke-width="2"' if st else ""
            o.append(f'<circle cx="{f(X(cx))}" cy="{f(Y(cy))}" r="{f(r*s)}" fill="{fill}"{stroke}/>')
        elif k == "ell":
            _, cx, cy, rx, ry, fill, *st = p
            stroke = f' stroke="{st[0]}" stroke-width="{st[1] if len(st) > 1 else 2}"' if st else ""
            o.append(f'<ellipse cx="{f(X(cx))}" cy="{f(Y(cy))}" rx="{f(rx*s)}" ry="{f(ry*s)}" fill="{fill}"{stroke}/>')
        elif k == "path":
            _, pts, w, col, *rest = p
            d = "M" + " L".join(f"{f(X(x))} {f(Y(y))}" for x, y in pts) + (" Z" if rest and rest[0] == "closed" else "")
            o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w*s)}" stroke-linejoin="round" stroke-linecap="round"/>')
        elif k == "line":
            _, x1, y1, x2, y2, col, px, *dash = p
            da = f' stroke-dasharray="{dash[0]}"' if dash else ""
            o.append(f'<line x1="{f(X(x1))}" y1="{f(Y(y1))}" x2="{f(X(x2))}" y2="{f(Y(y2))}" stroke="{col}" stroke-width="{px}" stroke-linecap="round"{da}/>')
        elif k == "txt":
            _, x, y, t, *rest = p
            size = rest[0] if rest else 12
            col = rest[1] if len(rest) > 1 else INK
            o.append(text(X(x), Y(y), t, size, 800, col))
        elif k == "tree":
            _, x, y, r = p
            o.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="{f(r*s)}" fill="#4F8A5B"/><circle cx="{f(X(x)-r*s*.25)}" cy="{f(Y(y)-r*s*.25)}" r="{f(r*s*.5)}" fill="#6AA672"/>')
        elif k == "poly":
            _, pts, fill, *st = p
            stroke = f' stroke="{st[0]}" stroke-width="2"' if st else ""
            o.append('<polygon points="' + " ".join(f"{f(X(x))},{f(Y(y))}" for x, y in pts) + f'" fill="{fill}"{stroke}/>')
    return "".join(o)


def top_fig(W, H, prims, label, dims=None, px=None, maxw=660, maxh=420, bg=GRASS, pad=None):
    """Top view of a W × H m area. dims = (label_w, label_h) draws dimension lines."""
    s = px or min(maxw / W, maxh / H)
    x0, y0 = 40, 40 if dims else 20
    w, h = W * s, H * s
    o = [f'<rect x="0" y="0" width="{f(x0*2+w+(80 if dims else 0))}" height="{f(y0+h+(60 if dims else 20))}" fill="{bg}"/>' if bg else "",
         top_prims(prims, s, x0, y0)]
    if dims:
        o.append(dim_h(x0, x0 + w, y0 + h + 22, dims[0]))
        o.append(dim_v(x0 + w + 22, y0, y0 + h, dims[1]))
    return svg(f"0 0 {f(x0*2+w+(80 if dims else 0))} {f(y0+h+(60 if dims else 20))}", label, "".join(o))


# ---------------------------------------------------------------- front view
def front_prims(prims, s, x0, g, dims=False):
    o = []
    X = lambda x: x0 + x * s
    Y = lambda y: g - y * s
    for p in prims:
        k = p[0]
        if k == "rect":
            _, x, w, h, fill, *rest = p
            y0 = rest[0] if rest else 0
            o.append(f'<rect x="{f(X(x))}" y="{f(Y(y0+h))}" width="{f(w*s)}" height="{f(h*s)}" fill="{fill}"/>')
        elif k == "poly":
            _, pts, fill = p
            o.append('<polygon points="' + " ".join(f"{f(X(x))},{f(Y(y))}" for x, y in pts) + f'" fill="{fill}"/>')
        elif k == "line":
            _, x1, y1, x2, y2, col, px = p
            o.append(f'<line x1="{f(X(x1))}" y1="{f(Y(y1))}" x2="{f(X(x2))}" y2="{f(Y(y2))}" stroke="{col}" stroke-width="{px}" stroke-linecap="round"/>')
        elif k == "post":
            _, x, h = p
            o.append(f'<rect x="{f(X(x)-4)}" y="{f(Y(h))}" width="8" height="{f(h*s)}" fill="{STEEL}"/>')
        elif k == "circ":
            _, x, y, r, fill = p
            o.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="{f(max(r*s, 3))}" fill="{fill}"/>')
        elif k == "path":
            _, pts, col, px = p
            o.append('<path d="M' + " L".join(f"{f(X(x))} {f(Y(y))}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="{px}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif k == "person":
            _, x, *rest = p
            base = rest[0] if rest else 0
            hh = 1.75 * s
            gx, gy = X(x), Y(base)
            sw = f'stroke="{PINK}" stroke-width="5" stroke-linecap="round" fill="none"'
            o.append(f'<circle cx="{f(gx)}" cy="{f(gy-hh+8)}" r="{f(max(5, .11*s))}" fill="{PINK}"/>'
                     f'<path d="M{f(gx)} {f(gy-hh+.22*s)} V{f(gy-.48*hh)} M{f(gx)} {f(gy-.48*hh)} L{f(gx-.18*s)} {f(gy)} M{f(gx)} {f(gy-.48*hh)} L{f(gx+.18*s)} {f(gy)} M{f(gx-.3*s)} {f(gy-.62*hh)} L{f(gx)} {f(gy-.78*hh)} L{f(gx+.3*s)} {f(gy-.62*hh)}" {sw}/>')
        elif k == "txt":
            _, x, y, t, *rest = p
            size = rest[0] if rest else 12
            col = rest[1] if len(rest) > 1 else INK
            o.append(text(X(x), Y(y), t, size, 800, col))
        elif k == "dim" and dims:
            _, x, h, lab = p
            o.append(text(X(x), Y(h) - 10, lab, 14, 800))
    return "".join(o)


def front_fig(W, H, prims, label, ground=CONCRETE, sky="#F4EEE8", badges=(), vw=760, dims=False, names=()):
    s = min((vw - 60) / W, 250 / H)
    x0 = (vw - W * s) / 2
    g = 40 + H * s + (14 if dims else 0)
    hgt = g + 44
    o = [f'<rect width="{vw}" height="{f(hgt)}" fill="{sky}"/>' if sky else "",
         f'<rect x="0" y="{f(g)}" width="{vw}" height="44" fill="{ground}"/>', front_prims(prims, s, x0, g, dims)]
    for x, n in names:
        o.append(text(x0 + x * s, g + 20, n, 12, 800, "#fff"))
    for x, n in badges:
        o.append(badge(x0 + x * s, g + 24, n))
    return svg(f"0 0 {vw} {f(hgt)}", label, "".join(o))


# ---------------------------------------------------------------- isometric hero
C30, S30 = math.cos(math.pi / 6), math.sin(math.pi / 6)


def iso_fig(card):
    W, D = card["iso_area"]           # zone (m)
    prims = card["iso"]
    margin = 3.5
    gx0, gy0, gx1, gy1 = -margin, -margin, W + margin + 2.5, D + margin
    span = (gx1 - gx0) + (gy1 - gy0)
    s = 760 / (span * C30)
    P = lambda x, y, z=0: ((x - y) * C30 * s, (x + y) * S30 * s - z * s)
    pts = lambda L: " ".join(f"{f(a)},{f(b)}" for a, b in (P(*q) for q in L))
    o = [f'<polygon points="{pts([(gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1)])}" fill="{GRASS}"/>',
         f'<polygon points="{pts([(-0.8, -0.8), (W+.8, -0.8), (W+.8, D+.8), (-0.8, D+.8)])}" fill="{card.get("iso_edge", CONCRETE)}"/>',
         f'<polygon points="{pts([(W+.8, D*.42), (gx1, D*.42), (gx1, D*.42+1.8), (W+.8, D*.42+1.8)])}" fill="{PAVE}"/>']
    items = []  # (depth, svg)

    def box(x, y, w, d, h, fill, z0=0):
        top = [(x, y, z0 + h), (x + w, y, z0 + h), (x + w, y + d, z0 + h), (x, y + d, z0 + h)]
        sy = [(x, y + d, z0), (x + w, y + d, z0), (x + w, y + d, z0 + h), (x, y + d, z0 + h)]
        sx = [(x + w, y, z0), (x + w, y + d, z0), (x + w, y + d, z0 + h), (x + w, y, z0 + h)]
        return (f'<polygon points="{pts(sy)}" fill="{shade(fill, .78)}"/><polygon points="{pts(sx)}" fill="{shade(fill, .9)}"/>'
                f'<polygon points="{pts(top)}" fill="{fill}" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>')

    def wedge(x, y, w, d, h, fill, rise):
        hz = {"+x": lambda X, Y: h * (X - x) / w, "-x": lambda X, Y: h * (x + w - X) / w,
              "+y": lambda X, Y: h * (Y - y) / d, "-y": lambda X, Y: h * (y + d - Y) / d}[rise]
        c = [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]
        top = [(X, Y, hz(X, Y)) for X, Y in c]
        sy = [(x, y + d, 0), (x + w, y + d, 0), (x + w, y + d, hz(x + w, y + d)), (x, y + d, hz(x, y + d))]
        sx = [(x + w, y, 0), (x + w, y + d, 0), (x + w, y + d, hz(x + w, y + d)), (x + w, y, hz(x + w, y))]
        return (f'<polygon points="{pts(sy)}" fill="{shade(fill, .78)}"/><polygon points="{pts(sx)}" fill="{shade(fill, .9)}"/>'
                f'<polygon points="{pts(top)}" fill="{fill}" stroke="#fff" stroke-opacity=".4" stroke-width="1"/>')

    for p in prims:
        k = p[0]
        if k == "ground":   # flat polygon on the ground, drawn first
            _, L, fill, *st = p
            stroke = f' stroke="{st[0]}" stroke-width="{st[1] if len(st) > 1 else 2}"' if st else ""
            o.append(f'<polygon points="{pts([(a, b, 0) for a, b in L])}" fill="{fill}"{stroke} stroke-linejoin="round"/>')
        elif k == "gpath":  # ribbon on the ground, drawn first
            _, L, w, col, *rest = p
            z = rest[0] if rest else 0
            d = "M" + " L".join(f"{f(a)} {f(b)}" for a, b in (P(x, y, z) for x, y in L))
            o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w*s*.9)}" stroke-linejoin="round" stroke-linecap="round"/>')
        elif k == "box":
            _, x, y, w, d, h, fill, *z = p
            items.append((x + w + y + d, box(x, y, w, d, h, fill, z[0] if z else 0)))
        elif k == "wedge":
            _, x, y, w, d, h, fill, rise = p
            items.append((x + w + y + d, wedge(x, y, w, d, h, fill, rise)))
        elif k == "poly":
            _, L, fill = p
            items.append((max(a + b for a, b, c in L), f'<polygon points="{pts(L)}" fill="{fill}" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>'))
        elif k == "bar":
            _, a, b, col, px = p
            A, B = P(*a), P(*b)
            items.append((max(a[0] + a[1], b[0] + b[1]) + .01, f'<line x1="{f(A[0])}" y1="{f(A[1])}" x2="{f(B[0])}" y2="{f(B[1])}" stroke="{col}" stroke-width="{px}" stroke-linecap="round"/>'))
        elif k == "post":
            _, x, y, h = p
            A, B = P(x, y, 0), P(x, y, h)
            items.append((x + y, f'<line x1="{f(A[0])}" y1="{f(A[1])}" x2="{f(B[0])}" y2="{f(B[1])}" stroke="{STEEL}" stroke-width="4" stroke-linecap="round"/>'))
        elif k == "ball":
            _, x, y, z, r, col = p
            A = P(x, y, z)
            items.append((x + y, f'<circle cx="{f(A[0])}" cy="{f(A[1])}" r="{f(r*s)}" fill="{col}"/>'))
        elif k == "person":
            _, x, y, *rest = p
            col = rest[0] if rest else PINK
            A, B = P(x, y, 0), P(x, y, 1.7)
            items.append((x + y + .2, f'<line x1="{f(A[0])}" y1="{f(A[1])}" x2="{f(B[0])}" y2="{f(B[1]+8)}" stroke="{col}" stroke-width="{f(max(4, .32*s))}" stroke-linecap="round"/>'
                          f'<circle cx="{f(B[0])}" cy="{f(B[1])}" r="{f(max(4, .2*s))}" fill="{col}"/>'))
    # surroundings: trees, lamps, bench
    for (tx, ty, r) in card.get("iso_trees", [(-2.4, D * .2, 1.3), (-2.2, D + 1.8, 1.5), (W + 2.6, -2.0, 1.4), (W + 3.2, D + 1.2, 1.2), (W * .45, D + 2.6, 1.3)]):
        a, b = P(tx, ty, 0), P(tx, ty, 2.4)
        items.append((tx + ty, f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#6B4B3A" stroke-width="3.6" stroke-linecap="round"/>'
                      f'<ellipse cx="{f(a[0])}" cy="{f(a[1])}" rx="{f(r*s*.9)}" ry="{f(r*s*.45)}" fill="#000" fill-opacity=".12"/>'
                      f'<circle cx="{f(b[0])}" cy="{f(b[1]-r*s*.55)}" r="{f(r*s*.75)}" fill="#4F8A5B"/>'
                      f'<circle cx="{f(b[0]-r*s*.25)}" cy="{f(b[1]-r*s*.75)}" r="{f(r*s*.45)}" fill="#6AA672"/>'))
    for (lx, ly) in ((-1.4, D + 1.0), (W + 1.4, -1.4)):
        a, b = P(lx, ly, 0), P(lx, ly, 5)
        items.append((lx + ly, f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{INK}" stroke-width="3"/><rect x="{f(b[0]-9)}" y="{f(b[1]-3)}" width="18" height="6" rx="2" fill="{INK}"/>'))
    items.append((W + 1.5 + D * .42, box(W + 1.2, D * .42 - 1.3, 2.0, .5, .45, WOOD)))
    o += [sv for _, sv in sorted(items, key=lambda t: t[0])]
    # viewBox from ground corners
    xs = [P(x, y)[0] for x, y in ((gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1))]
    ys = [P(x, y)[1] for x, y in ((gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1))]
    top = min(ys) - card.get("iso_headroom", 5.5) * s
    return svg(f"{f(min(xs))} {f(top)} {f(max(xs)-min(xs))} {f(max(ys)-top)}", card["iso_label"], "".join(o))


# ---------------------------------------------------------------- site plan
def site_fig(card):
    zw, zd = card["site_zone"]            # zone width × depth (m)
    R = card["rec_dist"]                  # recommended distance from windows (m)
    zone = card["site_top"]               # prims relative to the zone origin
    total = 3 + max(R, 10) + 2 + zd + 3 + 10 + 4       # building band … street
    s = min(470 / total, 600 / (zw + 16))
    Wd = 640
    by = 16 + 64                          # windows line
    H = by + (max(R, 10) + 2 + zd + 3 + 10) * s + 64
    o = ['<defs><marker id="arwN" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6F5A66"/></marker>'
         '<pattern id="hzwN" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#F6D9E3"/><line x1="0" y1="0" x2="0" y2="8" stroke="#E7A9BF" stroke-width="3"/></pattern></defs>',
         f'<rect width="{Wd}" height="{f(H)}" fill="{GRASS}"/>',
         f'<rect x="32" y="16" width="352" height="64" fill="#E7DED6" stroke="{INK}" stroke-width="2"/>' + text(208, 54, "BUDYNEK MIESZKALNY", 13, 800)]
    for k in range(10):
        o.append(f'<rect x="{f(48+k*33.6)}" y="76.8" width="17.6" height="6.4" fill="#8DD3F0" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<rect x="0" y="{by}" width="{Wd}" height="{f(10*s)}" fill="url(#hzwN)"/>')
    ry = by + R * s
    if R > 10:
        o.append(f'<line x1="0" y1="{f(ry)}" x2="{Wd}" y2="{f(ry)}" stroke="{VIOLET}" stroke-width="2.5" stroke-dasharray="9 7"/>')
    zy = by + max(R, 10) * s + 2 * s
    zx = max(150, (Wd - zw * s) / 2 - 40)
    sty = zy + zd * s + 3 * s + 10 * s    # street top
    o.append(f'<rect x="0" y="{f(sty)}" width="{Wd}" height="{f(H-sty)}" fill="#9D948E"/><rect x="0" y="{f(sty+38)}" width="{Wd}" height="4" fill="#fff" fill-opacity=".7"/>' + text(30, sty + 30, "ULICA", 13, 800, "#fff", "start"))
    o.append(f'<rect x="0" y="{f(sty-10*s)}" width="{Wd}" height="{f(10*s)}" fill="url(#hzwN)"/>')
    o.append(f'<rect x="{f(zx-8)}" y="{f(zy-8)}" width="{f(zw*s+16)}" height="{f(zd*s+16)}" fill="{CONCRETE}"/>')
    o.append(top_prims(zone, s, zx, zy))
    bx = zx + zw * s + 18
    o.append(f'<rect x="{f(bx)}" y="{f(zy+zd*s*.25)}" width="10" height="{f(max(30, zd*s*.4))}" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>')
    py = zy + zd * s * .5
    o.append(f'<rect x="{f(bx+14)}" y="{f(py-.9*s)}" width="{f(Wd-bx-14)}" height="{f(1.8*s)}" fill="{PAVE}"/>')
    o.append(f'<path d="M{Wd-80} {f(py)} V {f(sty-6)}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#arwN)"/>')
    for (tx, ty, r) in ((60, zy + 10, 20), (90, zy + zd * s * .7, 24), (Wd - 40, zy - 6, 18), (Wd - 30, sty - 30, 16)):
        o.append(f'<circle cx="{tx}" cy="{f(ty)}" r="{r}" fill="#4F8A5B"/><circle cx="{tx-6}" cy="{f(ty-6)}" r="{r*.5}" fill="#6AA672"/>')
    o.append(f'<line x1="470" y1="{by+4}" x2="470" y2="{f(by+10*s-2)}" stroke="{MUTED}" stroke-width="1.8" marker-start="url(#arwN)" marker-end="url(#arwN)"/>' + text(480, by + 5 * s + 5, "10 m", 14, 800, anchor="start"))
    if R > 10:
        o.append(f'<line x1="430" y1="{by+4}" x2="430" y2="{f(ry-2)}" stroke="{VIOLET}" stroke-width="1.8" marker-start="url(#arwN)" marker-end="url(#arwN)"/>' + text(420, by + R * s * .6, f"{R} m", 14, 800, VIOLET, "end"))
    o.append(badge(zx + zw * s / 2, zy - 22, 1))
    o.append(badge(600, by + 20, 2, PINK))
    if R > 10:
        o.append(badge(600, ry, 3, VIOLET))
    o.append(badge(bx + 5, zy + zd * s * .25 - 14, 4, "#C98E6B"))
    o.append(badge(Wd - 44, py, 5, MUTED))
    o.append(badge(Wd - 80, sty - 30, 6, ORANGE))
    return svg(f"0 0 {Wd} {f(H)}", card["site_label"], "".join(o))


# ---------------------------------------------------------------- cross-section
def section_fig(card):
    sec = card["section"]
    layers = sec["layers"]            # [(name, px, fill)] top -> bottom
    o = ['<defs><pattern id="grwN" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#D9C2A5"/><circle cx="3" cy="3" r="1.2" fill="#B89A78"/><circle cx="8" cy="7" r="1" fill="#B89A78"/></pattern>'
         '<pattern id="agwN" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#CFC6C0"/><circle cx="3" cy="4" r="2" fill="#B5AAA3"/><circle cx="9" cy="9" r="1.6" fill="#A99E97"/></pattern>'
         '<pattern id="sdwN" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#E8D6A8"/><circle cx="2" cy="2" r="1" fill="#CDB27A"/><circle cx="6" cy="6" r=".9" fill="#CDB27A"/></pattern></defs>']
    top = sec.get("top", 250)
    y = top
    pos = []
    for name, px, fill in layers:
        o.append(f'<rect x="20" y="{y}" width="860" height="{px}" fill="{fill}"/>')
        pos.append((y + px / 2, name))
        y += px
    o.append(f'<rect x="0" y="{y}" width="900" height="{max(40, 380-y)}" fill="url(#grwN)"/>')
    o.append(sec["obj"])
    n0 = len(sec["obj_badges"])
    for k, (x, yy) in enumerate(sec["obj_badges"]):
        o.append(badge(x, yy, k + 1))
    for k, (yy, name) in enumerate(pos):
        o.append(badge(860 - (k % 2) * 30, yy, n0 + k + 1))
    o.append(badge(860, min(y + 22, 368), n0 + len(pos) + 1))
    return svg("0 0 900 380", card["section_label"], "".join(o))


# ---------------------------------------------------------------- lighting
def light_fig(card):
    o = ['<defs><linearGradient id="coneN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE57A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE57A" stop-opacity=".1"/></linearGradient></defs>',
         '<rect width="900" height="300" fill="#1F1530"/>']
    for k in range(40):
        o.append(f'<circle cx="{(k*89)%900}" cy="{(k*47)%130+8}" r="1.2" fill="#fff" fill-opacity=".6"/>')
    o.append(f'<rect x="0" y="262" width="900" height="38" fill="#2C2140"/><rect x="150" y="258" width="600" height="6" fill="{card.get("light_ground", RUBBER)}"/>')
    hp = card.get("light_h", "4–6 m")
    for (px, dirn) in ((130, 1), (770, -1)):
        o.append(f'<polygon points="{px+dirn*14},64 {450-dirn*80},258 {450+dirn*260},258" fill="url(#coneN)"/>')
        o.append(f'<rect x="{px-3}" y="60" width="6" height="200" fill="#8C7A88"/><rect x="{px-14 if dirn>0 else px-6}" y="56" width="20" height="9" rx="2" fill="#FFE57A"/>')
    W, H = card["front_size"]
    s = min(540 / W, 150 / H)
    o.append(front_prims(card["front"], s, 450 - W * s / 2, 258))
    o.append(f'<rect x="{f(450-48)}" y="120" width="96" height="22" rx="11" fill="{LIME}"/>' + text(450, 135, card["lux"], 12, 800))
    o.append(text(130, 50, hp, 13, 800, "#fff") + text(770, 50, hp, 13, 800, "#fff"))
    return svg("0 0 900 300", card["light_label"], "".join(o))


# ---------------------------------------------------------------- page
def nums(items):
    return '<dl class="gfb-nums">' + "".join(f"<div><dt>{a}</dt><dd>{b}<small>{c}</small></dd></div>" for a, b, c in items) + "</dl>"


def area(items):
    mx = max(v for _, v, _ in items)
    return '<dl class="gsp-area">' + "".join(
        f'<div><dt>{a}</dt><dd>{v} m²<small>{c}</small></dd><div class="gsp-bar" aria-hidden="true"><i style="width:{max(8, round(v/mx*100))}%"></i></div></div>'
        for a, v, c in items) + "</dl>"


def txt_blocks(blocks):
    out = []
    for b in blocks:
        h3, body = b[0], b[1]
        cls = ' class="wide"' if len(b) > 2 and b[2] == "wide" else ""
        if isinstance(body, str):
            out.append(f"<div{cls}><h3>{h3}</h3><p>{body}</p></div>")
        else:
            out.append(f"<div{cls}><h3>{h3}</h3>{ul(body, 'gsp-list dot')}</div>")
    return '<div class="gsp-txt">' + "".join(out) + "</div>"


def type_card(t):
    rows = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["rows"])
    fig = top_fig(t["W"], t["H"], t["prims"], t["label"], dims=t["dims"], maxw=t.get("maxw", 400), maxh=t.get("maxh", 260), bg=None)
    return f'<article><figure>{fig}</figure><div class="tx"><p class="k">{t["k"]}</p><h3>{t["h3"]}</h3><p class="sub">{t["sub"]}</p><dl>{rows}</dl></div></article>'


CTA_MARK = 'data-gz-cta'


def zdobadz_cta(slug, name):
    """Blok Trybu Ambasadora Młodych pod każdą kartą sportu: link do generatora z wybranym sportem."""
    return (f'<section class="gfa-cta" {CTA_MARK}><div class="w"><div style="max-width:46rem">'
            f'<p style="margin:0 0 10px;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase">Tryb Ambasadora Młodych · {esc(name)}</p>'
            '<h2 class="d">Chcesz to miejsce przy swojej szkole lub osiedlu?</h2>'
            '<p style="margin:16px 0 0;font-size:17px">Wpisz nazwę szkoły albo osiedla. Generator przygotuje kartę A4 dla dyrekcji z tą kartą sportu, plakat z listą podpisów i gotową wiadomość do samorządu, Rady Rodziców albo zarządu spółdzielni.</p></div>'
            f'<div class="gfa-btns"><a class="gfa-btn" href="/zdobadz-boisko/?sport={slug}">Przygotuj paczkę →</a></div></div></section>')


def page(c):
    url = "https://www.gamefields.eu/karty-sportow/" + c["slug"] + "/"
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in c["faq"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gamefields", "item": "https://www.gamefields.eu/"},
            {"@type": "ListItem", "position": 2, "name": "Karty sportów", "item": "https://www.gamefields.eu/karty-sportow/"},
            {"@type": "ListItem", "position": 3, "name": c["name"], "item": url}]},
        {"@type": "Article", "headline": c["name"] + " — karta sportu: " + c["ld_topics"], "description": c["ld_desc"],
         "inLanguage": "pl-PL", "mainEntityOfPage": url, "author": {"@type": "Organization", "name": "Gamefields", "url": "https://www.gamefields.eu/"},
         "publisher": {"@type": "Organization", "name": "Gamefields"}, "about": {"@type": "Thing", "name": c["about"]}, "dateModified": c["date_iso"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}]}
    g = c["game"]
    if g["view"] == "front":
        game_svg = front_fig(g["W"], g["H"], g["prims"], g["label"], ground=g.get("ground", CONCRETE), badges=g.get("badges", ()))
    else:
        game_svg = top_fig(g["W"], g["H"], g["prims"], g["label"], maxw=700, maxh=340, bg=g.get("bg", GRASS))
    z = c["zone"]
    zone_svg = top_fig(z["W"], z["H"], z["prims"], z["label"], dims=z["dims"], maxw=620, maxh=300)
    hgt = c["heights"]
    heights_svg = front_fig(hgt["W"], hgt["H"], hgt["prims"], hgt["label"], ground=hgt.get("ground", CONCRETE), sky=None, dims=True, names=hgt.get("names", ()))
    nxt = "".join(f'<li><a href="{h}"><i>{i}</i><b>{b}</b><span>{s}</span></a></li>' for h, i, b, s in c["next"])
    body = f"""<div class="gfa gfb gsp">
<section class="gfb-hero"><div class="w">
<p class="gfb-crumbs"><a href="/karty-sportow/">Karty sportów</a> / {c["name"]}</p>
<p class="gsp-badge"><b>{c["n"]:02d}</b>Karta sportu · informacje dla wszystkich</p>
<h1 class="d">{c["h1"]}</h1>
<div class="gsp-herogrid"><div><p class="lead">{c["lead"]}</p></div>
<figure class="gsp-herofig">{iso_fig(c)}</figure></div>
{nums(c["nums"])}
<div class="gsp-tools"><button type="button" onclick="window.print()">Drukuj / zapisz kartę jako PDF</button><a href="/karty-sportow/">Wszystkie karty sportów</a></div>
</div></section>
<nav class="gfb-jump" aria-label="Spis treści karty"><div class="w"><ul>
<li><a href="#opis">Opis</a></li><li><a href="#profil">W skrócie</a></li><li><a href="#gdzie">Gdzie</a></li><li><a href="#teren">Teren</a></li><li><a href="#parametry">Parametry</a></li><li><a href="#wykonanie">Wykonanie</a></li><li><a href="#otoczenie">Otoczenie</a></li><li><a href="#pytania">Pytania</a></li>
</ul></div></nav>
<section class="gfa-sec" id="opis"><div class="w"><div class="gfa-head"><h2 class="d">{c["opis_h"]}</h2><p>{c["opis"]}</p></div>
<figure class="gsp-fig">{game_svg}<figcaption>{c["game_cap"]}</figcaption></figure><p class="gsp-tip">{c["tip"]}</p></div></section>
<section class="gfa-sec" id="profil"><div class="w"><div class="gfa-head"><h2 class="d">W skrócie.</h2><p>{c["prof_intro"]}</p></div>
{prof(c["prof"])}</div></section>
<section class="gfa-sec" id="gdzie"><div class="w"><div class="gfa-head"><h2 class="d">{c["gdzie_h"]}</h2><p>{c["gdzie"]}</p></div>
<figure class="gsp-fig">{site_fig(c)}<figcaption>{c["site_cap"]}</figcaption>{leg(c["site_leg"], True)}</figure>
<div class="gsp-two"><div><h3>Dobre miejsca</h3>{ul(c["dobre"])}</div><div><h3>Lepiej unikać</h3>{ul(c["unikac"], "gsp-list no")}</div></div></div></section>
<section class="gfa-sec" id="teren"><div class="w"><div class="gfa-head"><h2 class="d">Ile miejsca i jaki teren.</h2><p>{c["teren"]}</p></div>
{area(c["area"])}
<figure class="gsp-fig">{zone_svg}<figcaption>{c["zone_cap"]}</figcaption></figure>
{txt_blocks([("Cechy terenu", c["cechy"]), ("Zalecamy", c["zalecamy"]), ("Powiązanie z otoczeniem", c["powiazanie"]), ("Grunt i woda", c["grunt"])])}
</div></section>
<section class="gfa-sec" id="parametry"><div class="w"><div class="gfa-head"><h2 class="d">{c["param_h"]}</h2><p>{c["param"]}</p></div>
<div class="gsp-types">{"".join(type_card(t) for t in c["types"])}</div>
<figure class="gsp-fig" style="margin-top:12px">{heights_svg}<figcaption>{c["heights_cap"]}</figcaption></figure>
<div class="gsp-txt" style="margin-top:12px"><div class="wide"><h3>Normy</h3><p>{c["normy"]}</p></div></div></div></section>
<section class="gfa-sec" id="wykonanie"><div class="w"><div class="gfa-head"><h2 class="d">{c["wyk_h"]}</h2><p>{c["wyk"]}</p></div>
<figure class="gsp-fig">{section_fig(c)}<figcaption>{c["section_cap"]}</figcaption>{leg(c["section_leg"])}</figure>
{txt_blocks(c["wyk_blocks"])}</div></section>
<section class="gfa-sec" id="otoczenie"><div class="w"><div class="gfa-head"><h2 class="d">Światło, odpoczynek, zieleń.</h2><p>{c["ot"]}</p></div>
<figure class="gsp-fig dark">{light_fig(c)}<figcaption>{c["light_cap"]}</figcaption></figure>
{txt_blocks([("Oświetlenie", c["oswietlenie"]), ("Miejsce odpoczynku", c["odpoczynek"]), ("Zieleń", c["zielen"], "wide")])}</div></section>
<section class="gfa-sec" id="pytania"><div class="w"><div class="gfa-head"><h2 class="d">Pytania.</h2><p>Krótkie odpowiedzi na to, o co pytają mieszkańcy, szkoły i urzędy.</p></div>
<div class="gfa-faq">{faq_html}</div>
<p class="gsp-src">Opracowanie: Gamefields. Karta ma charakter informacyjny i nie zastępuje projektu, przepisów ani instrukcji producenta. Wymiary i odległości trzeba sprawdzić dla konkretnego miejsca. Aktualizacja: {c["date"]}.</p></div></section>
{zdobadz_cta(c["slug"], c["name"])}
<section class="gfa-sec gsp-noprint"><div class="w"><div class="gfa-head"><h2 class="d">Czytaj dalej.</h2><p>{c.get("next_intro", "Więcej o strefach sportu i rekreacji.")}</p></div><ul class="gfb-next">{nxt}</ul>
<ul class="gfa-links"><li><a href="/karty-sportow/">← Wszystkie karty sportów</a></li><li><a href="/zdobadz-boisko/">Zdobądź miejsce do sportu dla szkoły lub osiedla</a></li></ul></div></section>
</div>"""
    out = ("<!-- wp:html -->\n" + STYLE + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>\n" + body + "\n<!-- /wp:html -->")
    assert "&&" not in out
    return out


def tile(c):
    t = c["tile"]
    if t["view"] == "front":
        return front_fig(t["W"], t["H"], t["prims"], t["label"], ground=t.get("ground", CONCRETE), sky="#EFEAE5", vw=422)
    return top_fig(t["W"], t["H"], t["prims"], t["label"], maxw=342, maxh=180, bg="#EFEAE5")
