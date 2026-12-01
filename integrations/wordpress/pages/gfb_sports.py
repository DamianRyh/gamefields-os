"""The nine sport surface pages (pages/sporty-2026-11) and the "Według sportu" cards that link to them from the
service pages (Nawierzchnie, Malowanie, Renowacja), 28.11.2026. Data shared with sporty-2026-11/build.py."""
import html
import json
import pathlib

from gfb_common import UP

HERE = pathlib.Path(__file__).resolve().parent
CAT = {s["id"]: s for s in json.loads((HERE.parents[1] / "studio" / "canvas-editor" / "public" / "sport-surfaces" / "catalog.json").read_text(encoding="utf-8"))["items"]}
LOOKS = json.loads((HERE.parent / "homepage" / "sporty-2026-11" / "renders" / "looks.json").read_text(encoding="utf-8"))

# slug, H1, short name, genitive for "pod …", who, card background, intro
PAGES = {
    "basketball-3x3": ("boisko-do-koszykowki-3x3", "Boisko do koszykówki 3×3", "Koszykówka 3×3", "koszykówkę 3×3",
                       ["osiedla", "szkoły", "parki"], "Najpopularniejszy format miejskiej koszykówki: jeden kosz, pół boiska, gra 3 na 3."),
    "padel": ("kort-do-padla", "Kort do padla", "Padel", "padel",
              ["kluby", "hotele", "osiedla"], "Pole 20 × 10 m na sztucznej trawie z liniami padla. Szklaną obudowę projektuje się osobno."),
    "pickleball": ("boisko-do-pickleballa", "Boisko do pickleballa", "Pickleball", "pickleball",
                   ["osiedla", "seniorzy", "kluby"], "Mały kort, szybka nauka, gra dla każdego wieku. Mieści się tam, gdzie tenis się nie zmieści."),
    "teqball": ("boisko-do-teqballa", "Boisko do teqballa", "Teqball", "teqball",
                ["parki", "kluby", "eventy"], "Strefa gry 16 × 12 m wokół stołu: piłka nożna w nowym formacie."),
    "volleyball": ("boisko-do-siatkowki", "Boisko do siatkówki", "Siatkówka", "siatkówkę",
                   ["szkoły", "parki", "plaże miejskie"], "Pole 18 × 9 m z wolną strefą 3 m wokół: siatkówka na twardej nawierzchni."),
    "tennis": ("kort-tenisowy", "Kort tenisowy", "Tenis", "tenis",
               ["kluby", "szkoły", "gminy"], "Kort deblowy z wybiegami według zalecanego układu, na akrylu albo we wzorze Gamefields."),
    "basketball-full": ("boisko-do-koszykowki", "Boisko do koszykówki", "Koszykówka", "koszykówkę",
                        ["szkoły", "gminy", "kluby"], "Pełne boisko 28 × 15 m z liniami do koszykówki i miejscem na wybiegi."),
    "futsal": ("boisko-do-futsalu", "Boisko do futsalu", "Futsal", "futsal",
               ["szkoły", "gminy", "Orliki"], "Pole 40 × 20 m: halowa piłka nożna na zewnątrz albo modernizacja istniejącego boiska."),
    "multisport": ("boisko-wielofunkcyjne", "Boisko wielofunkcyjne", "Wielofunkcyjne", "koszykówkę i siatkówkę",
                   ["szkoły", "gminy", "osiedla"], "Koszykówka i siatkówka na jednej płycie 32 × 19 m, jak na Orliku: linie obu gier i miejsce na dwa kosze."),
    "street-football-3x3": ("boisko-do-pilki-3x3", "Boisko do piłki 3×3", "Piłka 3×3", "piłkę 3×3",
                            ["osiedla", "eventy", "marki"], "Format Gamefields 15 × 10 m do szybkiej gry 3 na 3. Areny z bandami znajdziesz w osobnej ofercie."),
}
DO = {"multisport": "do koszykówki i siatkówki", "basketball-3x3": "do koszykówki 3×3", "padel": "do padla", "pickleball": "do pickleballa", "teqball": "do teqballa", "volleyball": "do siatkówki",
      "tennis": "do tenisa", "basketball-full": "do koszykówki", "futsal": "do futsalu", "street-football-3x3": "do piłki 3×3"}
ORDER = ["multisport", "basketball-3x3", "padel", "pickleball", "teqball", "volleyball", "tennis", "basketball-full", "futsal", "street-football-3x3"]


def num(x):
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")


SPORTS_CSS = """
.gfsp{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.gfsp li{margin:0}
.gfsp a{display:grid;grid-template-rows:auto 1fr;height:100%;background:#fff;border:1px solid var(--line);text-decoration:none;color:inherit;transition:border-color .2s ease}
.gfsp a:hover{border-color:var(--violet)}
.gfsp figure{margin:0;background:#EFEAE5;aspect-ratio:16/10;overflow:hidden}
.gfsp img{display:block;width:100%;height:100%;object-fit:cover}
.gfsp .gfsp-t{display:grid;gap:4px;align-content:start;padding:16px 18px 18px}
.gfsp .gfsp-t b{font-size:19px;letter-spacing:-.02em;line-height:1.15}
.gfsp .gfsp-t span{color:var(--muted);font-size:14px;line-height:1.4}
.gfsp .gfsp-t i{font-style:normal;font-weight:800;font-size:14px;color:var(--violet);margin-top:6px}
@media (max-width:900px){.gfsp{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.gfsp{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;margin:0;padding:0 0 6px}
 .gfsp li{flex:0 0 78%;scroll-snap-align:start}}
"""


def sports_cards():
    """Nine cards: product shot (first look), name, size and finish, who it is for, link to the sport's page."""
    out = []
    for sid in ORDER:
        slug, h1, short, _, who, _ = PAGES[sid]
        c, lk = CAT[sid], LOOKS[sid][0]
        src = UP + lk.get("dir", "2026/11") + "/" + lk["file"].replace(".webp", "-768x480.webp")
        fin = "sztuczna trawa" if "trawa" in c["material"].lower() else "akryl albo wzór Gamefields"
        alt = f"{h1}: {lk['name']}"
        out.append(f'<li><a href="/{slug}/"><figure><img src="{src}" alt="{html.escape(alt)}" width="768" height="480" loading="lazy" decoding="async"></figure>'
                   f'<span class="gfsp-t"><b>{html.escape(h1)}</b><span>{num(c["length"])} × {num(c["width"])} m · {fin}</span>'
                   f'<span>{html.escape((lambda t: t[:1].upper() + t[1:])(", ".join(who)))}</span><i>Wycena i plan →</i></span></a></li>')
    return '<ul class="gfsp" role="list">' + "".join(out) + "</ul>"
