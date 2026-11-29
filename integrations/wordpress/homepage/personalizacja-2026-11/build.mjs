#!/usr/bin/env node
/* Homepage block "personalizacja": "Nie tylko nawierzchnia." (owner's masterplan 1.0, 29.11.2026, section 05).
   Usage: node build.mjs → bloki/personalizacja.html (one wp:html block, marker gf-blok: personalizacja), placed right
   after the "wzory" block. Four cards; one palette (Simultané) across all of them, to show one design language:
   - Bandy i panele (Art Panels): a real view from the existing Studio 3D (Panna Court, Wycinanka on the surface and
     on the panels, "Jak nawierzchnia"), img/gf-art-panels-panna-court.webp → media library 2026/11;
   - Tablice koszykarskie (Art Boards), Personalizacja bramek (Goal Skins), Siatki sportowe (Color Nets): drawings
     made with the Studio's pattern engine (court-art-pro.mjs), inline SVG.
   Statuses from docs/GAMEFIELDS_DEVELOPMENT_V1/04_PRODUCT_DATABASE.json; no prices (individual quote). */
import fs from 'node:fs';
import path from 'node:path';
const HERE = path.dirname(new URL(import.meta.url).pathname);
const {PRO_PALETTES, renderPro} = await import(path.resolve(HERE, '../../../studio/surface-pro-2026-11/court-art-pro.mjs'));
const DB = JSON.parse(fs.readFileSync(path.resolve(HERE, '../../../../docs/GAMEFIELDS_DEVELOPMENT_V1/04_PRODUCT_DATABASE.json'), 'utf8'));
const STATUS = Object.fromEntries(DB.products.map((p) => [p.code, DB.statuses[p.status]]));
const C = PRO_PALETTES.find((p) => p.id === 'simultane').colors; // the hero image's palette
const UP = 'https://www.gamefields.eu/wp-content/uploads/2026/11/';
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

const board = () => { const H = 350, art = renderPro('pro-p-wycinanka', 3, H, C, {uid: 'gpzb'});
  return `<svg viewBox="-40 -24 680 470" role="img" aria-label="Tablica koszykarska ze wzorem Wycinanka"><defs><clipPath id="gpzbc"><rect width="600" height="${H}" rx="26"/></clipPath></defs>
<rect x="285" y="${H}" width="30" height="120" fill="#AEB7C2"/><rect x="-8" y="-8" width="616" height="${H + 16}" rx="32" fill="#fff"/>
<g clip-path="url(#gpzbc)"><svg width="600" height="${H}" viewBox="0 0 600 ${H}">${art}</svg></g>
<rect x="225" y="${H - 175}" width="150" height="115" fill="none" stroke="#fff" stroke-width="9"/><rect x="282" y="${H - 62}" width="36" height="22" fill="#C4314B"/>
<ellipse cx="300" cy="${H - 30}" rx="72" ry="16" fill="none" stroke="#D9822B" stroke-width="8"/>
<path d="M232 ${H - 28}L258 ${H + 60}M262 ${H - 18}L276 ${H + 64}M300 ${H - 14}V${H + 66}M338 ${H - 18}L324 ${H + 64}M368 ${H - 28}L342 ${H + 60}M250 ${H + 20}Q300 ${H + 36} 350 ${H + 20}M258 ${H + 60}Q300 ${H + 72} 342 ${H + 60}" stroke="${C[2]}" stroke-width="4" fill="none"/></svg>`; };

const goal = () => { const art = renderPro('pro-p-pasiak', 1, 400, C, {uid: 'gpzg'});
  const net = []; for (let x = 60; x <= 540; x += 24) net.push(`M${x} 70V330`); for (let y = 70; y <= 330; y += 24) net.push(`M60 ${y}H540`);
  return `<svg viewBox="0 0 600 420" role="img" aria-label="Bramka w okleinie Pasiak"><defs><pattern id="gpzgp" width="600" height="400" patternUnits="userSpaceOnUse" patternTransform="scale(.5)">${art}</pattern></defs>
<path d="${net.join('')}" stroke="#C9C2BC" stroke-width="1.6" fill="none"/>
<path d="M46 360V56H554V360" fill="none" stroke="#2A1220" stroke-width="40" stroke-linejoin="round" opacity=".12" transform="translate(4 6)"/>
<path d="M46 360V56H554V360" fill="none" stroke="url(#gpzgp)" stroke-width="34" stroke-linejoin="round"/>
<rect x="20" y="358" width="560" height="8" rx="4" fill="#2E8C6E" opacity=".5"/></svg>`; };

const nets = () => { const out = [], cols = [C[2], C[3], C[1], C[0]];
  for (let i = 0; i < 4; i++) { const cx = 90 + i * 140, c = cols[i], p = [];
    for (let k = -3; k <= 3; k++) { p.push(`M${cx + k * 14} 120Q${cx + k * 9} 220 ${cx + k * 8} 300`); }
    for (let y = 150; y <= 290; y += 28) p.push(`M${cx - 44 + (y - 120) * .12} ${y}Q${cx} ${y + 10} ${cx + 44 - (y - 120) * .12} ${y}`);
    out.push(`<ellipse cx="${cx}" cy="112" rx="56" ry="13" fill="none" stroke="#2A1220" stroke-width="7"/><path d="${p.join('')}" stroke="${c}" stroke-width="6" fill="none" stroke-linecap="round"/>`); }
  return `<svg viewBox="0 0 600 420" role="img" aria-label="Siatki do koszy w kolorach palety">${out.join('')}</svg>`; };

const cards = [
  {code: 'GF-AP', name: 'Art Panels', title: 'Bandy i panele', sub: 'Ten sam wzór na nawierzchni i na bandach areny. Już w Studio 3D.', img: `<img src="${UP}gf-art-panels-panna-court.webp" alt="Panna Court w Studio 3D: wzór Wycinanka na nawierzchni i na bandach" width="1400" height="688" loading="lazy" decoding="async">`, wide: true},
  {code: 'GF-AB', name: 'Art Boards', title: 'Tablice koszykarskie', sub: 'Grafika tablicy z tej samej biblioteki wzorów.', svg: board()},
  {code: 'GF-GS', name: 'Goal Skins', title: 'Personalizacja bramek', sub: 'Okleina ramy bramki we wzorze boiska.', svg: goal()},
  {code: 'GF-CN', name: 'Color Nets', title: 'Siatki sportowe', sub: 'Kolory siatek z palety wybranego wzoru.', svg: nets()},
];
const CSS = `.gpz{background:#F4F1EE;color:#47132D;padding:clamp(56px,7vw,112px) 0;font-family:GHInter,Inter,Arial,sans-serif}
.gpz *{box-sizing:border-box}
.gpz .gpz-in{max-width:1440px;margin:0 auto;padding:0 clamp(16px,3.4vw,48px)}
.gpz .gpz-head{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(20px,3vw,48px);align-items:end;margin-bottom:clamp(26px,3vw,44px)}
.gpz .gpz-k{margin:0 0 14px;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#6336F5}
.gpz .gpz-head h2{margin:0;font-size:clamp(48px,6.4vw,104px);font-weight:800;letter-spacing:-.06em;line-height:.88;color:#47132D}
.gpz .gpz-lead{margin:0;font-size:clamp(16px,1.3vw,19px);line-height:1.5;color:#6F5A66}
.gpz .gpz-lead b{color:#47132D}
.gpz .gpz-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.4vw,20px);margin:0;padding:0;list-style:none}
.gpz .gpz-grid li{margin:0;display:grid;grid-template-rows:minmax(0,1fr) auto;background:#fff;border:1px solid #D9CFD4;border-radius:22px;overflow:hidden}
.gpz .gpz-grid li.wide{grid-column:1/-1;grid-template-columns:minmax(0,3fr) minmax(0,2fr);grid-template-rows:auto}
.gpz .gpz-grid figure{margin:0;display:grid;place-items:center;background:#EFEAE5;padding:clamp(14px,2vw,26px);min-height:220px}
.gpz .gpz-grid li.wide figure{padding:0;background:#fff}
.gpz .gpz-grid figure svg{width:100%;height:auto;max-height:260px;display:block}
.gpz .gpz-grid figure img{width:100%;height:auto;display:block}
.gpz .gpz-t{display:grid;gap:6px;align-content:start;padding:clamp(16px,1.8vw,24px)}
.gpz .gpz-grid li.wide .gpz-t{align-content:center;padding:clamp(20px,3vw,44px)}
.gpz .gpz-t small{font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#6336F5}
.gpz .gpz-t b{font-size:clamp(22px,2vw,30px);font-weight:800;letter-spacing:-.03em;line-height:1.05}
.gpz .gpz-grid li.wide .gpz-t b{font-size:clamp(28px,3vw,48px)}
.gpz .gpz-t span{color:#6F5A66;font-size:15px;line-height:1.45}
.gpz .gpz-t i{justify-self:start;margin-top:4px;padding:4px 10px;border-radius:999px;background:#F4F1EE;border:1px solid #D9CFD4;font-style:normal;font-size:12px;font-weight:700}
.gpz .gpz-foot{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between;margin-top:clamp(18px,2vw,28px)}
.gpz .gpz-foot p{margin:0;font-size:14px;color:#6F5A66;max-width:60ch}
.gpz .gpz-btns{display:flex;flex-wrap:wrap;gap:10px}
.gpz .gpz-btn{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:999px;background:#6336F5;color:#fff;font-weight:800;font-size:16px;text-decoration:none}
.gpz .gpz-btn.alt{background:#fff;color:#47132D;border:1px solid #D9CFD4}
@media (max-width:900px){.gpz .gpz-head{grid-template-columns:minmax(0,1fr)}.gpz .gpz-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.gpz .gpz-grid li.wide{grid-template-columns:minmax(0,1fr)}}
@media (max-width:560px){.gpz .gpz-grid{grid-template-columns:minmax(0,1fr)}}`;
const card = (c) => `<li class="${c.wide ? 'wide' : ''}"><figure>${c.img || c.svg}</figure><div class="gpz-t"><small>${c.name} · ${c.code}</small><b>${c.title}</b><span>${c.sub}</span><i>${STATUS[c.code]}</i></div></li>`;
const html = `<!-- wp:html -->
<!-- gf-blok: personalizacja -->
<!-- PERSONALIZACJA: "Nie tylko nawierzchnia." (masterplan 1.0, 29.11.2026), built by homepage/personalizacja-2026-11/build.mjs -->
<style>${CSS}</style>
<section class="gpz" id="personalizacja" aria-labelledby="gpz-h"><div class="gpz-in">
<div class="gpz-head"><div><p class="gpz-k">Gamefields / Personalizacja</p><h2 id="gpz-h">Nie tylko nawierzchnia.</h2></div>
<p class="gpz-lead">Projektujemy każdy detal przestrzeni sportowej. <b>Jeden wzór, jedna paleta</b>: od nawierzchni po bandy, bramki, siatki i tablice. Dopasuj wyposażenie do charakteru swojego boiska.</p></div>
<ul class="gpz-grid" role="list">${cards.map(card).join('')}</ul>
<div class="gpz-foot"><p>Projektujemy grafikę wyposażenia. Wykonanie po próbie technologicznej; personalizację wyceniamy indywidualnie.</p>
<div class="gpz-btns"><a class="gpz-btn" href="/kontakt/?produkt=${encodeURIComponent('Personalizacja wyposażenia (bandy, bramki, siatki, tablice)')}">Zobacz możliwości personalizacji →</a><a class="gpz-btn alt" href="/studio/?arena=p1">Wzór na bandach w Studio 3D ↗</a></div></div>
</div></section>
<!-- /wp:html -->
`;
if (html.includes('&&')) throw Error('double ampersand would break in WordPress');
fs.mkdirSync(path.join(HERE, 'bloki'), {recursive: true});
fs.writeFileSync(path.join(HERE, 'bloki', 'personalizacja.html'), html);
console.log('personalizacja.html', html.length, 'bytes');
