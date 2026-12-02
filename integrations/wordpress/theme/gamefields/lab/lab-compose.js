/* Gamefields Lab · grafiki do social media w szablonach Studia.
   Wierna kopia lib/share-media/compose.ts (Studio 3D, gf-share-core.js na stronie głównej): te same style Clean i Street,
   formaty Stories 1080×1920 i Post 1080×1350, strefy Instagrama, kolory marki i Inter. Różnice dla Laba:
   - podpis marki i adres (brand): „DESIGNED IN GAMEFIELDS LAB”, gamefields.eu/lab;
   - compose() zwraca układ (gdzie jest model i pas stopki), żeby film mógł położyć kartę elementu (card());
   - matte() wycina model z dwóch ujęć (czarne i białe tło; renderer Laba nie ma kanału alfa), feather() wygasza krawędzie zbliżeń.
   Gdy szablony Studia się zmienią, zmień je też tutaj. */
export const BRAND = {ink: '#47132D', paper: '#F4F1EE', violet: '#6336F5', lime: '#D8F24A', navy: '#1F2A6B', muted: '#6F5A66'};
export const FORMAT_SIZE = {story: [1080, 1920], post: [1080, 1350]};
export const MODEL_SLOT = {clean: {story: [952, 760], post: [952, 680]}, street: {story: [1140, 560], post: [1140, 430]}};
export const BACKGROUNDS = {
  clean: [{id: 'auto', label: 'Z projektu', color: null}, {id: 'paper', label: 'Jasne', color: BRAND.paper}, {id: 'ink', label: 'Śliwka', color: BRAND.ink}, {id: 'navy', label: 'Granat', color: BRAND.navy}, {id: 'violet', label: 'Fiolet', color: BRAND.violet}],
  street: [{id: 'auto', label: 'Wzór z projektu', color: null}, {id: 'ink', label: 'Śliwka', color: BRAND.ink}, {id: 'navy', label: 'Granat', color: BRAND.navy}]};
export const SAFE = {story: {top: 250, bottom: 340}, post: {top: 72, bottom: 72}};
export const LAB_BRAND = {line: 'DESIGNED IN GAMEFIELDS LAB', url: 'gamefields.eu/lab', cta: 'Zaprojektuj swoją przestrzeń'};
const F = 'Inter,GHInter,Arial,sans-serif';

const size = (s) => ({w: Number(s.width), h: Number(s.height)});
export function lum(h) { const c = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((v) => v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
export function mix(a, b, t) { const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)); const x = p(a), y = p(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, '0')).join(''); }
const eo = (x) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);

/** Trim a transparent shot to the model outline (alpha > 8). */
export function trim(source) {
  const {w, h} = size(source), c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d', {willReadFrequently: true}); g.drawImage(source, 0, 0);
  const d = g.getImageData(0, 0, w, h).data; let x0 = w, y0 = h, x1 = -1, y1 = -1;
  for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) if (d[(y * w + x) * 4 + 3] > 8) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  if (x1 < 0) return c; x0 = Math.max(0, x0 - 2); y0 = Math.max(0, y0 - 2); x1 = Math.min(w - 1, x1 + 2); y1 = Math.min(h - 1, y1 + 2);
  const o = document.createElement('canvas'); o.width = x1 - x0 + 1; o.height = y1 - y0 + 1; o.getContext('2d').drawImage(c, x0, y0, o.width, o.height, 0, 0, o.width, o.height); return o;
}
/** The Lab renders on an opaque key colour; this turns it into transparency (difference key with edge despill). In place. */
export function key(canvas, keyRgb = [255, 0, 255], inner = 28, outer = 120) {
  const g = canvas.getContext('2d', {willReadFrequently: true}), img = g.getImageData(0, 0, canvas.width, canvas.height), d = img.data, [kr, kg, kb] = keyRgb;
  for (let i = 0; i < d.length; i += 4) {
    const dr = d[i] - kr, dg = d[i + 1] - kg, db = d[i + 2] - kb, dist = Math.sqrt(dr * dr + dg * dg + db * db);
    if (dist >= outer) continue;
    if (dist <= inner) { d[i + 3] = 0; continue; }
    const a = (dist - inner) / (outer - inner);
    d[i] = Math.max(0, Math.min(255, (d[i] - (1 - a) * kr) / a)); d[i + 1] = Math.max(0, Math.min(255, (d[i + 1] - (1 - a) * kg) / a)); d[i + 2] = Math.max(0, Math.min(255, (d[i + 2] - (1 - a) * kb) / a)); d[i + 3] = Math.round(a * 255);
  }
  g.putImageData(img, 0, 0); return canvas;
}
/** Exact cut-out from two renders of the same frame on black and on white (difference matting): also right for nets and glass.
    alpha = 1 − (white − black), colour = black / alpha. Returns the black canvas, now transparent around the model. */
export function matte(black, white) {
  const w = black.width, h = black.height, gb = black.getContext('2d', {willReadFrequently: true}), gw = white.getContext('2d', {willReadFrequently: true});
  const B = gb.getImageData(0, 0, w, h), Wd = gw.getImageData(0, 0, w, h).data, d = B.data;
  for (let i = 0; i < d.length; i += 4) {
    const a = 255 - Math.max(0, ((Wd[i] - d[i]) + (Wd[i + 1] - d[i + 1]) + (Wd[i + 2] - d[i + 2])) / 3);
    if (a <= 2) { d[i + 3] = 0; continue; }
    if (a < 253) { const k = 255 / a; d[i] = Math.min(255, d[i] * k); d[i + 1] = Math.min(255, d[i + 1] * k); d[i + 2] = Math.min(255, d[i + 2] * k); }
    d[i + 3] = a;
  }
  gb.putImageData(B, 0, 0); return black;
}
/** Soft edges for film close-ups: the court continues outside the frame, so its cut edges fade into the poster. In place. */
export function feather(canvas, k = .12) {
  const g = canvas.getContext('2d'), {width: w, height: h} = canvas, fx = w * k, fy = h * k;
  g.save(); g.globalCompositeOperation = 'destination-in';
  const gx = g.createLinearGradient(0, 0, w, 0); gx.addColorStop(0, 'rgba(0,0,0,0)'); gx.addColorStop(fx / w, '#000'); gx.addColorStop(1 - fx / w, '#000'); gx.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gx; g.fillRect(0, 0, w, h);
  const gy = g.createLinearGradient(0, 0, 0, h); gy.addColorStop(0, 'rgba(0,0,0,0)'); gy.addColorStop(fy / h, '#000'); gy.addColorStop(1 - fy / h, '#000'); gy.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gy; g.fillRect(0, 0, w, h);
  g.restore(); return canvas;
}

/** Studio templates. o: {format, style, background, facts, images:{hero,low,surface}, anim, brand}. Returns the layout. */
export function compose(canvas, o) {
  const [W, H] = FORMAT_SIZE[o.format]; if (canvas.width !== W) canvas.width = W; if (canvas.height !== H) canvas.height = H;
  const ctx = canvas.getContext('2d'), S = SAFE[o.format], story = o.format === 'story', f = o.facts, anim = o.anim ?? null, B = o.brand || LAB_BRAND; let order = 0;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.clearRect(0, 0, W, H);
  const font = (w, s) => `${w} ${s}px ${F}`;
  const reveal = (fn, dy = 40) => { if (anim == null) return fn(); const e = eo((anim - (.2 + order++ * .12)) / .55); ctx.save(); ctx.globalAlpha *= e; ctx.translate(0, (1 - e) * dy); fn(); ctx.restore(); };
  const text0 = (t, x, y, {w = 700, s = 40, c = BRAND.ink, ls = 0, al = 'left'} = {}) => { ctx.font = font(w, s); ctx.fillStyle = c; ctx.textAlign = al; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = ls + 'px'; ctx.fillText(t, x, y); ctx.letterSpacing = '0px'; };
  const text = (t, x, y, opt = {}) => reveal(() => text0(t, x, y, opt));
  const fit = (t, maxW, w, s) => { ctx.font = font(w, s); while (ctx.measureText(t).width > maxW && s > 20) { s -= 2; ctx.font = font(w, s); } return s; };
  const draw = (im, cx, cy, maxW, maxH) => { const {w: iw, h: ih} = size(im), k = Math.min(maxW / iw, maxH / ih), w = iw * k, h = ih * k; ctx.drawImage(im, cx - w / 2, cy - h / 2, w, h); return {w, h, x: cx - w / 2, y: cy - h / 2}; };
  const rrect = (x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const dots = (x, y, r, cols, stroke) => cols.forEach((c, i) => { ctx.beginPath(); ctx.arc(x + i * (r * 2 + 12) + r, y, r, 0, Math.PI * 2); ctx.fillStyle = c; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = stroke; ctx.stroke(); });
  const dotsW = (n, r) => n * (r * 2 + 12) - 12;
  const bgChoice = BACKGROUNDS[o.style].find((b) => b.id === o.background) || BACKGROUNDS[o.style][0];
  const pal = f.palette, light = pal[0], mid = pal[1] || mix(pal[0], BRAND.ink, .2), accent = pal[pal.length - 1];
  const facts = [f.field, f.pattern].filter(Boolean).join(' · ');

  if (o.style === 'clean') {
    const bg = bgChoice.color || mix(lum(light) > .5 ? mix(light, BRAND.paper, .5) : BRAND.paper, f.panel, .14), dk = lum(bg) < .3, fg = dk ? BRAND.paper : BRAND.ink, mu = dk ? 'rgba(244,241,238,.72)' : BRAND.muted, acc = dk ? BRAND.lime : BRAND.violet, M = 64, top = S.top + 30, bot = H - S.bottom - 24;
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
    text('gamefields.', M, top + 44, {w: 800, s: 52, c: fg, ls: -2});
    text(B.line, W - M, top + 40, {w: 800, s: 20, c: acc, ls: 2.4, al: 'right'});
    const [sw, sh] = MODEL_SLOT.clean[o.format], cy = story ? top + 520 : top + 410;
    const g = ctx.createRadialGradient(W / 2, cy + 60, 40, W / 2, cy + 60, W * .55); g.addColorStop(0, dk ? 'rgba(255,255,255,.10)' : mix(bg, '#ffffff', .65) + 'cc'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, cy + 60 - W * .56, W, W * 1.12);
    const r = draw(o.images.hero, W / 2, cy, sw, sh);
    let y = story ? bot - 290 : bot - 260;
    if (f.caption) text(f.caption.toUpperCase(), M, y - 70, {w: 800, s: 22, c: acc, ls: 2.4});
    text(f.name, M, y + (story ? 40 : 20), {w: 800, s: fit(f.name, W - 2 * M, 800, story ? 112 : 92), c: fg, ls: -4});
    y += story ? 100 : 74; text(facts, M, y, {w: 500, s: 30, c: mu});
    reveal(() => dots(W - M - dotsW(pal.length, 18), y - 10, 18, pal, dk ? 'rgba(255,255,255,.4)' : 'rgba(71,19,45,.25)'), 0);
    text(B.cta, M, bot - 44, {w: 700, s: 32, c: fg});
    text(B.url, M, bot, {w: 600, s: 28, c: acc});
    return {W, H, style: 'clean', dark: dk, M, slot: {x: W / 2 - sw / 2, y: cy - sh / 2, w: sw, h: sh}, model: r, cardBottom: cy + sh / 2 - 34};
  }

  // street
  const color = bgChoice.color, dark = !!color, fg = dark ? BRAND.paper : BRAND.ink, M = 56, top = S.top + 20;
  ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(-.24);
  if (!color && o.images.surface) { const {w: iw, h: ih} = size(o.images.surface), k = Math.hypot(W, H) / Math.min(iw, ih) * 1.05; ctx.drawImage(o.images.surface, -iw * k / 2, -ih * k / 2, iw * k, ih * k); }
  else { const cols = color ? [color, mix(color, '#ffffff', .07), mix(color, accent, .55)] : [light, mid, accent], sq = 170, n = Math.ceil(Math.hypot(W, H) / sq / 2) + 1;
    for (let y = -n; y < n; y++) for (let x = -n; x < n; x++) { const odd = (x + y) & 1; ctx.fillStyle = odd ? ((x * 7 + y * 3) % 5 === 0 ? cols[2] : cols[1]) : cols[0]; ctx.fillRect(x * sq, y * sq, sq + 1, sq + 1); } }
  ctx.restore();
  reveal(() => { ctx.font = font(800, 40); const cw = ctx.measureText('gamefields.').width + 68; ctx.fillStyle = BRAND.ink; rrect(M, top, cw, 74, 37); ctx.fill(); text0('gamefields.', M + 34, top + 50, {w: 800, s: 40, c: BRAND.paper, ls: -1.5}); });
  const words = f.name.toUpperCase().split(' '); let hs = story ? 210 : 170; hs = Math.min(hs, ...words.map((w) => fit(w, W - 2 * M, 900, hs))); let hy = top + 90 + hs * .92;
  for (const w of words) { const yy = hy; reveal(() => { ctx.font = font(900, hs); ctx.letterSpacing = '-8px'; ctx.lineWidth = 14; ctx.lineJoin = 'round'; ctx.strokeStyle = dark ? BRAND.ink : BRAND.paper; ctx.strokeText(w, M, yy); ctx.fillStyle = fg; ctx.fillText(w, M, yy); ctx.letterSpacing = '0px'; }, 70); hy += hs * .86; }
  const bandTop = H - S.bottom - (story ? 190 : 170), [mw, mh] = MODEL_SLOT.street[o.format], {w: lw, h: lh} = size(o.images.low), k = Math.min(mw / lw, mh / lh), cy = bandTop - 40 - lh * k / 2;
  ctx.save(); ctx.shadowColor = 'rgba(28,9,18,.45)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 30; const r = draw(o.images.low, W / 2, cy, mw, mh); ctx.restore();
  if (f.caption) { const cap = f.caption.toUpperCase(), pop = anim == null ? 1 : ((x) => x <= 0 ? 0 : 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2))(Math.min(1, (anim - 1.1) / .45));
    if (pop > 0) { ctx.save(); ctx.translate(W - M - 20, Math.max(hy - hs * .86 + 60, cy - r.h / 2 - 10)); ctx.rotate(-.07 + (1 - pop) * .3); ctx.scale(pop, pop); ctx.font = font(900, 44); const tw = ctx.measureText(cap).width + 56; ctx.fillStyle = BRAND.lime; rrect(-tw, -40, tw, 80, 10); ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = BRAND.ink; ctx.stroke(); text0(cap, -tw / 2, 14, {w: 900, s: 44, c: BRAND.ink, al: 'center', ls: -1}); ctx.restore(); } }
  ctx.fillStyle = BRAND.ink; ctx.fillRect(0, bandTop, W, H - bandTop);
  text(B.line, M, bandTop + 62, {w: 900, s: 30, c: BRAND.lime, ls: 2});
  text(facts, M, bandTop + 108, {w: 500, s: 26, c: 'rgba(244,241,238,.8)'});
  text(B.url, M, bandTop + 150, {w: 700, s: 28, c: BRAND.paper});
  return {W, H, style: 'street', dark, M, slot: {x: W / 2 - mw / 2, y: cy - mh / 2, w: mw, h: mh}, model: r, bandTop, cardBottom: bandTop - 24};
}

/** Film tour card in the brand: ink card, lime counter, paper name, one or two short lines of facts. alpha 0..1 slides it in. */
export function card(canvas, layout, c) {
  const a = Math.min(1, Math.max(0, c.alpha)); if (a <= .001) return;
  const ctx = canvas.getContext('2d'), M = layout.M, maxW = layout.W - 2 * M, e = eo(a), font = (w, s) => `${w} ${s}px ${F}`;
  ctx.save(); ctx.globalAlpha = a;
  const wrap = (t, mw) => { const out = []; let line = ''; for (const w of String(t || '').split(/\s+/)) { const n = line ? line + ' ' + w : w; if (ctx.measureText(n).width > mw && line) { out.push(line); line = w; } else line = n; } if (line) out.push(line); return out.slice(0, 2); };
  ctx.font = font(500, 30); const lines = wrap(c.info, maxW - 72);
  ctx.font = font(900, 58); ctx.letterSpacing = '-2px'; const lw = ctx.measureText(c.label).width; ctx.letterSpacing = '0px';
  ctx.font = font(500, 30); const iw = Math.max(0, ...lines.map((l) => ctx.measureText(l).width));
  const w = Math.min(maxW, Math.max(lw, iw, 260) + 72), h = 44 + 30 + 62 + lines.length * 40 + 24, x = M, y = layout.cardBottom - h + (1 - e) * 30;
  ctx.shadowColor = 'rgba(28,9,18,.35)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 16;
  ctx.fillStyle = layout.style === 'street' ? BRAND.lime : BRAND.ink; ctx.beginPath(); ctx.roundRect(x, y, w, h, 22); ctx.fill(); ctx.shadowColor = 'transparent';
  const fg = layout.style === 'street' ? BRAND.ink : BRAND.paper, mu = layout.style === 'street' ? 'rgba(71,19,45,.78)' : 'rgba(244,241,238,.78)', acc = layout.style === 'street' ? BRAND.violet : BRAND.lime;
  let ty = y + 44 + 14;
  ctx.font = font(800, 22); ctx.letterSpacing = '2.4px'; ctx.fillStyle = acc; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText(`${String(c.index).padStart(2, '0')} / ${String(c.count).padStart(2, '0')}`, x + 36, ty); ctx.letterSpacing = '0px';
  ty += 62; ctx.font = font(900, 58); ctx.letterSpacing = '-2px'; ctx.fillStyle = fg; ctx.fillText(c.label, x + 36, ty); ctx.letterSpacing = '0px';
  ctx.font = font(500, 30); ctx.fillStyle = mu; for (const l of lines) { ty += 40; ctx.fillText(l, x + 36, ty); }
  ctx.restore();
}
