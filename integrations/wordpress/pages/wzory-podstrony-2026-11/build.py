#!/usr/bin/env python3
"""Pattern pages (28.11.2026): one page per curated Gamefields pattern, child pages of /wzory-na-boisko/ (page 4954).

Owner (28.11.2026): a page for every pattern, showing more: how to paint it, materials, etc.
Data: plans.json from measure.mjs (Studio engine + the Studio's paint plan, 15 × 10 m reference court).
Output: <slug>.html (one wp:html block = the whole page) for the 52 presets of the four collections, and pages.json
(title, slug, parent, SEO) for the deployment brief.

Every page: hero with the court drawing, numbers (paints, litres, tape, masking), colours with share and m²,
the painting plan step by step (ground first, then light to dark; m², coats, litres, tape on new edges only),
the 1 m setting-out grid, system and materials, where it fits (sport surfaces, arenas, old concrete), price
(owner 29.11.2026: a pattern is never cheaper than one colour; painting 150 / 183 zł/m² by the Studio's
complexity rule, on acrylic Hard Court the acrylic price plus the pattern surcharge from surface-finish.json), questions with FAQPage data, the other patterns of the
collection. The plan's assumptions (0.25 l/m² per coat, 2 coats, +1 coat for light over dark, 10 % reserve,
50 m tape rolls) are the Studio's defaults and are stated on the page.
"""
import html
import json
import math
import pathlib
import subprocess
import re
import sys
import unicodedata
from urllib.parse import quote

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from gfb_common import FIN, GFB_CSS, SITE, write  # noqa: E402

D = json.loads((HERE / "plans.json").read_text(encoding="utf-8"))
ITEMS = D["items"]
H = D["court"]["h"]
PARENT = "wzory-na-boisko"
PAINT = {v["id"]: v for v in FIN["variants"]}
SPORTS = [("boisko-do-koszykowki-3x3", "Koszykówka 3×3"), ("boisko-do-pickleballa", "Pickleball"), ("boisko-do-siatkowki", "Siatkówka"),
          ("kort-tenisowy", "Tenis"), ("boisko-do-futsalu", "Futsal"), ("boisko-do-pilki-3x3", "Piłka 3×3")]
MASK = {"niska": "niskie", "średnia": "średnie", "wysoka": "wysokie"}
SUR = FIN["patternSurcharge"]["netPerM2"]
ACR = FIN["acrylic"]["variants"][0]["netPerM2"]
AREA = round(D["court"]["length"] * D["court"]["width"] * 1.1, 1)  # the Studio's rule: area +10 %, each item rounded up to 100 zł
# Pattern complexity from the Studio (pattern-library.ts patternComplexity); 3 or more = advanced, as autoPaintVariant
_js = ("import {patternComplexity} from " + json.dumps(str(HERE.parents[2] / "studio" / "canvas-editor" / "lib" / "pattern-library.ts"))
       + ";const q=JSON.parse(process.argv[1]);console.log(JSON.stringify(q.map(([f,v])=>patternComplexity(f,v))));")
CPLX = json.loads(subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", _js,
                                  json.dumps([[i["familyId"], i["variant"]] for i in ITEMS])], capture_output=True, text=True, check=True).stdout)


def up100(x):
    return math.ceil(round(x * 100) / 10000) * 100


def zl(n):
    return f"{n:,}".replace(",", " ") + " zł"


def prices(k):
    """Price lines for item k on the 15 × 10 m reference court."""
    var = "pattern-advanced" if CPLX[k] >= 3 else "pattern"
    rate, sur = PAINT[var]["netPerM2"], SUR[var]
    return {"label": PAINT[var]["name"].lower(), "rate": rate, "paint": up100(AREA * rate), "sur": sur,
            "acr": up100(AREA * ACR) + up100(AREA * sur), "plain": PAINT["plain"]["netPerM2"]}


def slugify(name):
    s = unicodedata.normalize("NFKD", name.replace("ł", "l").replace("Ł", "L")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


for it in ITEMS:
    it["slug"] = slugify(it["name"])
slugs = [it["slug"] for it in ITEMS]
assert len(set(slugs)) == len(slugs), [s for s in slugs if slugs.count(s) > 1]


def num(x):
    return f"{x:,.1f}".rstrip("0").rstrip(".").replace(",", " ").replace(".", ",")


def court(it, extra=""):
    return (f'<svg viewBox="0 0 600 {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Wzór {html.escape(it["name"])} na boisku 15 × 10 m">'
            f'{it["art"]}{it["lines"]}{extra}</svg>')


def studio(it):
    return f"/studio/?pattern={it['familyId']}&amp;variant={it['variant']}&amp;palette={it['paletteId']}"


EXTRA = """
.gwp-hero figure{margin:0;padding:clamp(14px,2vw,26px);border-radius:22px;background:#E9E4DE}
.gwp-hero figure svg{display:block;width:100%;height:auto;border-radius:4px;box-shadow:0 24px 40px -18px rgba(28,9,18,.45)}
.gwp-cols{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}
.gwp-cols li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;align-items:center;padding:12px;background:#fff;border:1px solid var(--line)}
.gwp-cols i{width:44px;height:44px;border-radius:8px;box-shadow:inset 0 0 0 1px rgba(28,9,18,.12)}
.gwp-cols b{display:block;font-size:15px}.gwp-cols span{font-size:13px;color:var(--muted)}
.gwp-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.gwp-steps li{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line)}
.gwp-steps svg{display:block;width:100%;height:auto}
.gwp-steps .tx{display:grid;gap:6px;padding:14px 16px 16px}
.gwp-steps .h{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px}
.gwp-steps .h i{width:22px;height:22px;border-radius:6px;flex:none;box-shadow:inset 0 0 0 1px rgba(28,9,18,.15)}
.gwp-steps dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 12px;margin:0}
.gwp-steps dt{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.gwp-steps dd{margin:0;font-weight:800;font-size:15px}
.gwp-steps small{color:var(--muted);font-size:13px}
.gwp-sum{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:12px}
.gwp-sum div{padding:16px 18px;background:var(--ink);color:var(--paper)}
.gwp-sum dt{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:rgba(244,241,238,.75)}
.gwp-sum dd{margin:4px 0 0;font-size:26px;font-weight:800;letter-spacing:-.03em}
.gwp-grid{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:12px;align-items:start}
.gwp-grid figure{margin:0;padding:clamp(12px,1.6vw,20px);background:#fff;border:1px solid var(--line)}
.gwp-grid svg{display:block;width:100%;height:auto}
.gwp-grid .tx{padding:clamp(18px,2vw,28px);background:#fff;border:1px solid var(--line)}
.gwp-grid .tx ol{margin:10px 0 0;padding-left:20px;display:grid;gap:6px;color:#5A4652}
.gwp-others{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.gwp-others a{display:grid;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);transition:border-color .2s ease,transform .25s ease}
.gwp-others a:hover{border-color:var(--violet);transform:translateY(-3px)}
.gwp-others svg{display:block;width:100%;height:auto}
.gwp-others b{padding:10px 12px 12px;font-size:16px}
@media (max-width:900px){.gwp-grid{grid-template-columns:minmax(0,1fr)}.gwp-sum{grid-template-columns:repeat(2,minmax(0,1fr))}.gwp-others{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""


def page(it):
    pr = prices(ITEMS.index(it))
    p, fam = it["plan"], it["family"]
    t, L = p["totals"], p["layers"]
    a = p["assumptions"]
    name = it["name"]
    slug = it["slug"]
    url = f"{SITE}{PARENT}/{slug}/"
    mask = fam.get("masking")
    desc = fam.get("description", "")
    insp = fam.get("inspiration", "")
    colours = "".join(f'<li><i style="background:{l["colour"]}"></i><span><b>{l["colour"]}</b>{"tło · " if l["role"] == "tło" else ""}{num(l["share"])}% pola · {num(l["visibleM2"])} m²</span></li>' for l in L)
    steps = "".join(
        f'<li><svg viewBox="0 0 600 {H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{it["steps"][k]}</svg><div class="tx">'
        f'<p class="h" style="margin:0"><i style="background:{l["colour"]}"></i>Krok {l["step"]}: {"tło, całe pole" if l["role"] == "tło" else "warstwa " + l["colour"]}</p>'
        f'<dl><div><dt>Powierzchnia</dt><dd>{num(l["m2"])} m²</dd></div><div><dt>Warstwy</dt><dd>{l["coats"]}{" (+1 krycie)" if l["extraCoat"] else ""}</dd></div>'
        f'<div><dt>Farba</dt><dd>{num(l["litres"])} l</dd></div><div><dt>Taśma</dt><dd>{l["tape"]} m</dd></div></dl>'
        + ('<small>Jasna farba na ciemnym tle: jedna warstwa więcej, żeby kryła.</small>' if l["extraCoat"] else "")
        + "</div></li>" for k, l in enumerate(L))
    others = [o for o in ITEMS if o["collection"] == it["collection"] and o is not it][:8]
    other_cards = "".join(f'<li><a href="/{PARENT}/{o["slug"]}/">{court(o)}<b>{html.escape(o["name"])}</b></a></li>' for o in others)
    sports = "".join(f'<li><a href="/{s}/">{n}</a></li>' for s, n in SPORTS)
    faq = [
        (f"Ile farby potrzeba na wzór {name}?", f"Na boisko 15 × 10 m (150 m²) około {num(t['litres'])} l farby w {t['paints']} kolorach: tło na całym polu, potem kolejne kolory od jasnych do ciemnych. "
         f"Liczę {a['coats']} warstwy po {str(a['litresPerM2']).replace('.', ',')} l/m², jasny kolor na ciemnym tle dostaje jedną warstwę więcej, do tego {int(a['reserve'] * 100)}% zapasu. Dokładne zużycie potwierdza karta techniczna wybranej farby."),
        ("Ile taśmy malarskiej trzeba?", f"Około {t['tape']} m, czyli {t['tapeRolls']} rolki po {a['tapeRoll']} m. Taśmę kładzie się tylko na nowych krawędziach: każda granica kolorów jest oklejana raz, przy kolorze, który idzie później."),
        ("Czy mogę zmienić kolory?", "Tak. W Studio 3D wybierasz inną paletę albo własne kolory, a plan malowania liczy się od nowa dla Twojego wzoru i wymiarów boiska."),
        ("Czy da się go namalować na starym betonie?", "Tak, jeśli beton jest stabilny. Najpierw mycie, szlifowanie, naprawa rys i ubytków oraz grunt, potem tło i kolejne kolory. Zakres napraw wyceniam po zdjęciach placu."),
        ("Ile kosztuje ten wzór?", f"Na boisku 15 × 10 m ({num(AREA)} m² z zapasem 10%): malowanie farbą sportową od {zl(pr['paint'])} netto ({pr['label']}, {pr['rate']} zł/m²), "
         f"na nawierzchni akrylowej Hard Court od {zl(pr['acr'])} netto (akryl {ACR} zł/m² + {pr['sur']} zł/m² za wzór). Wzór zawsze kosztuje więcej niż jeden kolor (od {pr['plain']} zł/m²). "
         "Do wzoru dostajesz plan malowania dla wykonawcy; naprawy podłoża wyceniam po zdjęciach placu."),
    ]
    body = f"""
<section class="gfb-hero gwp-hero"><div class="w top">
  <div>
    <p class="gfb-crumbs"><a href="/{PARENT}/">Wzory na boisko</a> / {html.escape(it["collectionName"])} / {html.escape(name)}</p>
    <p class="k">Wzór nawierzchni · {html.escape(it["eyebrow"])}</p>
    <h1 class="d">{html.escape(name)}.</h1>
    <p class="lead">{html.escape(it["note"])}</p>
    <div class="gfa-btns"><a class="gfa-btn" href="{studio(it)}">Otwórz w Studio 3D ↗</a><a class="gfa-btn alt" href="/kontakt/?produkt={quote('Wzór ' + name + ' (' + it['paletteName'] + ')')}">Zapytaj o ten wzór →</a></div>
  </div>
  <figure>{court(it)}</figure>
</div>
<div class="w"><dl class="gfb-nums">
  <div><dt>Farby</dt><dd>{t["paints"]} kolorów<small>paleta {html.escape(it["paletteName"])}</small></dd></div>
  <div><dt>Farba łącznie</dt><dd>{num(t["litres"])} l<small>na boisko 15 × 10 m</small></dd></div>
  <div><dt>Taśma</dt><dd>{t["tape"]} m<small>{t["tapeRolls"]} rolki po {a["tapeRoll"]} m</small></dd></div>
  <div><dt>Maskowanie</dt><dd>{MASK.get(mask, "—") if mask else num(t["maskingPerM2"]) + " m/m²"}<small>{num(t["maskingPerM2"])} m taśmy na m²</small></dd></div>
</dl></div></section>

<nav class="gfb-jump" aria-label="Na tej stronie"><div class="w"><ul><li><a href="#kolory">Kolory</a></li><li><a href="#plan">Plan malowania</a></li><li><a href="#siatka">Wytyczenie</a></li><li><a href="#system">System i materiały</a></li><li><a href="#gdzie">Gdzie pasuje</a></li><li><a href="#pytania">Pytania</a></li></ul></div></nav>

<section class="gfa-sec" id="kolory"><div class="w">
  <div class="gfa-head"><h2 class="d">O wzorze.</h2><p>{html.escape(desc)}{(" Inspiracja: " + html.escape(insp) + ".") if insp else ""} Dla: {html.escape(it["useCase"])}.</p></div>
  <ul class="gwp-cols" role="list">{colours}</ul>
  <p class="gfb-note">Linie gry w kolorze {it["lineColor"]}, dobranym do kontrastu z tłem. Udziały i metry kwadratowe zmierzone na wzorze dla boiska 15 × 10 m.</p>
</div></section>

<section class="gfa-sec" id="plan"><div class="w">
  <div class="gfa-head"><h2 class="d">Plan malowania krok po kroku.</h2><p>Najpierw tło na całym polu, potem kolory od jasnych do ciemnych: ciemny kryje jasny. Taśma tylko na nowych krawędziach. Dane dla boiska 15 × 10 m; Studio przelicza je dla Twoich wymiarów.</p></div>
  <ol class="gwp-steps" role="list">{steps}</ol>
  <dl class="gwp-sum"><div><dt>Farby</dt><dd>{t["paints"]}</dd></div><div><dt>Farba razem</dt><dd>{num(t["litres"])} l</dd></div><div><dt>Taśma razem</dt><dd>{t["tape"]} m</dd></div><div><dt>Rolki taśmy</dt><dd>{t["tapeRolls"]} × {a["tapeRoll"]} m</dd></div></dl>
  <p class="gfb-note">Założenia: {str(a["litresPerM2"]).replace(".", ",")} l/m² na warstwę, {a["coats"]} warstwy (jasny kolor na ciemnym tle +1), {int(a["reserve"] * 100)}% zapasu. Typowe dla akrylowej farby sportowej na zagruntowanym podłożu; potwierdzam je z kartą techniczną wybranej farby.</p>
</div></section>

<section class="gfa-sec" id="siatka"><div class="w">
  <div class="gfa-head"><h2 class="d">Wytyczenie w terenie.</h2><p>Wzór przenosi się na plac po siatce co 1 m: cieńsze linie co metr, mocniejsze co 5 m, numery na krawędziach.</p></div>
  <div class="gwp-grid"><figure>{court(it, D["grid"])}</figure>
    <div class="tx"><p class="k">Jak przenieść wzór</p><ol>
      <li>Wyznacz narożniki pola i sprawdź przekątne.</li>
      <li>Rozciągnij sznurek co 1 m w obu kierunkach (co 5 m oznacz mocniej).</li>
      <li>Kredą przenieś krawędzie kolorów z kratki planu na kratkę na placu.</li>
      <li>Oklej krawędzie koloru, który maluje się w danym kroku, i maluj według kolejności z planu.</li>
      <li>Na końcu linie gry w kolorze {it["lineColor"]}.</li></ol></div></div>
</div></section>

<section class="gfa-sec" id="system"><div class="w">
  <div class="gfa-head"><h2 class="d">System i materiały.</h2><p>Wzór maluje się na stabilnym betonie albo na nowej płycie. Każdy wzór Gamefields jest sprawdzony do malowania: min. 20 cm pasa, czytelne linie gry.</p></div>
  <div class="gfb-incl">
    <div><p class="k">Podłoże i przygotowanie</p><ul><li>Płyta betonowa 12 cm z podbudową albo istniejący, stabilny plac</li><li>Mycie, szlifowanie, naprawa rys i ubytków</li><li>Grunt do betonu</li><li>Suchy beton i dodatnia temperatura: zwykle od wiosny do jesieni</li></ul></div>
    <div><p class="k">Farby i warstwy</p><ul><li>{html.escape(PAINT["plain"]["name"])}: {html.escape(FIN["descriptions"]["plain"])}</li><li>{html.escape(PAINT["plain-granulate"]["name"])}: {html.escape(FIN["descriptions"]["plain-granulate"])}</li><li>Wzór: kolejne kolory według planu, {a["coats"]} warstwy każdego</li></ul></div>
    <div><p class="k">Narzędzia</p><ul><li>Taśma malarska: {t["tape"]} m ({t["tapeRolls"]} rolki)</li><li>Sznurek i kreda do siatki co 1 m</li><li>Wałki i pędzle do krawędzi</li></ul></div>
    <div><p class="k">Dostajesz</p><ul><li>Plan malowania: kolejność, kolory, m², litry, taśma</li><li>Rysunki każdego kroku i siatkę do wytyczenia</li><li>Karty techniczne farb do oferty i wniosku</li><li>12 miesięcy gwarancji przy realizacji Gamefields</li></ul></div>
  </div>
</div></section>

<section class="gfa-sec" id="gdzie"><div class="w">
  <div class="gfa-head"><h2 class="d">Gdzie pasuje.</h2><p>Ten sam wzór na arenie do panny, boisku 3 na 3, korcie albo starym placu. W Studio 3D zobaczysz go na wybranym boisku.</p></div>
  <ul class="gfa-links">{sports}<li><a href="/boiska-street-football/">Areny do panny</a></li><li><a href="/renowacja-boisk/">Stary beton</a></li></ul>
  <div class="gfb-incl" style="margin-top:16px"><div><p class="k">Cena</p><ul><li>Farba sportowa: {pr["rate"]} zł/m² ({pr["label"]}), boisko 15 × 10 m od {zl(pr["paint"])} netto</li><li>Akryl Hard Court: {ACR} + {pr["sur"]} zł/m² za wzór, od {zl(pr["acr"])} netto</li><li>Jeden kolor dla porównania: od {pr["plain"]} zł/m²</li><li>Plan malowania w cenie</li></ul></div>
  <div><p class="k">Następny krok</p><ul><li><a href="{studio(it)}">Otwórz wzór {html.escape(name)} w Studio 3D</a> i zmień kolory</li><li><a href="/kontakt/?produkt={quote('Wzór ' + name)}">Wyślij zdjęcia placu</a></li></ul></div></div>
</div></section>

<section class="gfa-sec" id="pytania"><div class="w">
  <div class="gfa-head"><h2 class="d">Pytania.</h2><p>O malowaniu wzoru {html.escape(name)}.</p></div>
  <div class="gfa-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(x)}</p></details>" for q, x in faq)}</div>
</div></section>

<section class="gfa-sec"><div class="w">
  <div class="gfa-head"><h2 class="d">{html.escape(it["collectionName"])}.</h2><p>Inne wzory z tej kolekcji.</p></div>
  <ul class="gwp-others" role="list">{other_cards}</ul>
  <ul class="gfa-links"><li><a href="/{PARENT}/">← Wszystkie wzory na boisko</a></li></ul>
</div></section>

<section class="gfa-cta"><div class="w">
  <h2 class="d">{html.escape(name)}<br>na Twoim placu.</h2>
  <div class="gfa-btns"><a class="gfa-btn" href="{studio(it)}">Otwórz w Studio 3D ↗</a><a class="gfa-btn alt" href="/kontakt/?produkt={quote('Wzór ' + name)}">Wyślij zdjęcia placu →</a></div>
</div></section>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWork", "name": f"Wzór nawierzchni {name}", "genre": it["collectionName"], "url": url, "description": it["note"],
         "creator": {"@type": "Organization", "name": "Gamefields", "url": SITE}},
        {"@type": "HowTo", "name": f"Jak namalować wzór {name} na boisku 15 × 10 m",
         "supply": [{"@type": "HowToSupply", "name": f"Farba sportowa {l['colour']}, {num(l['litres'])} l"} for l in L] + [{"@type": "HowToSupply", "name": f"Taśma malarska, {t['tape']} m"}],
         "step": [{"@type": "HowToStep", "position": l["step"], "name": f"Krok {l['step']}: {'tło' if l['role'] == 'tło' else 'kolor ' + l['colour']}",
                   "text": f"{num(l['m2'])} m², {l['coats']} warstwy, {num(l['litres'])} l farby, {l['tape']} m taśmy."} for l in L]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Gamefields", "item": SITE},
                                                        {"@type": "ListItem", "position": 2, "name": "Wzory na boisko", "item": SITE + PARENT + "/"},
                                                        {"@type": "ListItem", "position": 3, "name": name, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]}]}
    write(HERE, slug, GFB_CSS + EXTRA, ld, body)
    return {"slug": slug, "title": f"Wzór {name}", "collection": it["collectionName"],
            "seo_title": f"Wzór na boisko {name} – plan malowania | Gamefields",
            "seo_desc": f"Wzór nawierzchni {name} ({it['collectionName']}): {t['paints']} kolorów, ok. {num(t['litres'])} l farby i {t['tape']} m taśmy na boisko 15 × 10 m. Plan malowania krok po kroku i projekt w Studio 3D."}


if __name__ == "__main__":
    out = [page(it) for it in ITEMS]
    (HERE / "pages.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "preview.html").unlink(missing_ok=True)
    print(len(out), "pages")
