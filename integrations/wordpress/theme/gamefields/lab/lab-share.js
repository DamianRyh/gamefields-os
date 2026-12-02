/* Gamefields Lab · Zdjęcia, film i Galeria Lab (motyw gamefields.eu, 12.2026).
   Kadry i film powstają z tej samej sceny 3D co kreator (window.GFLab z app.js). Film: H.264 MP4 przez WebCodecs
   i zapis MP4 Studia (GFShareCore.Mp4Writer); bez WebCodecs: MediaRecorder (MP4 w Safari, WebM gdzie indziej).
   Publikacja: /wp-json/gflab/v1/works (inc/lab-gallery.php). Nic nie jest wysyłane bez kliknięcia „Opublikuj”. */
const API = '/wp-json/gflab/v1/';
const RECEIPTS = 'gf-lab-receipts';
const FORMATS = {story: {label: 'Stories 9:16', w: 1080, h: 1920}, post: {label: 'Post 4:5', w: 1080, h: 1350}, square: {label: 'Kwadrat 1:1', w: 1080, h: 1080}, wide: {label: 'Poziomo 16:9', w: 1920, h: 1080}};
const SHOTS = {view: 'Twój widok', bird: 'Z lotu ptaka', top: 'Z góry', bench: 'Z ławki', low: 'Nisko, z boku'};
const MOVES = {orbit: 'Obrót wokół', flyin: 'Przelot z góry', low: 'Spacer wokół'};
const STYLES = {clean: 'Czysty kadr', caption: 'Z opisem'};
const MAX_IMAGES = 4;
const $ = (s, r = document) => r.querySelector(s);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const ease = (x) => { x = clamp(x, 0, 1); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'})[c]);
const track = (name, extra = {}) => { try { window.dispatchEvent(new CustomEvent('gf-share', {detail: {name, source: 'lab', ...extra}})); window.parent?.postMessage({type: 'gf-lab-event', name}, location.origin); } catch { /* analytics only */ } };
const receipts = () => { try { const v = JSON.parse(localStorage.getItem(RECEIPTS) || '[]'); return Array.isArray(v) ? v : []; } catch { return []; } };
const saveReceipts = (list) => { try { localStorage.setItem(RECEIPTS, JSON.stringify(list.slice(0, 30))); return true; } catch { return false; } };

function ready() {
  if (window.GFLab) return Promise.resolve(window.GFLab);
  return new Promise((ok) => window.addEventListener('gflab-ready', () => ok(window.GFLab), {once: true}));
}

/* ---------- camera ---------- */
function fitRadius(G) {
  const {L, W, wild} = G.size;
  if (wild) { const st = G.state(), l = Number(st.plot?.length) || 50, w = Number(st.plot?.width) || 32; return .5 * Math.hypot(Math.max(l, L + 4), Math.max(w, W + 4)) * .92; }
  return .5 * Math.hypot(L + 4, W + 4) * 1.02;
}
/** A camera for an output of aspect `aspect`, posed by `kind`, `u` (0..1) animates film moves. */
function makeCamera(G, aspect, kind, move = null, u = 1) {
  const T = G.THREE, cam0 = G.camera, target = G.controls.target.clone();
  const off = cam0.position.clone().sub(target), sph = new T.Spherical().setFromVector3(off);
  const screenAspect = cam0.aspect || 1.6, vfov0 = cam0.fov * Math.PI / 180;
  // Keep the user's horizontal framing: a portrait frame needs a taller field of view.
  const hfov = 2 * Math.atan(Math.tan(vfov0 / 2) * screenAspect * (aspect < 1 ? .8 : 1));
  let vfov = aspect >= screenAspect ? vfov0 : Math.min(2 * Math.atan(Math.tan(hfov / 2) / aspect), 70 * Math.PI / 180);
  const R = fitRadius(G), fitDist = (fov) => R / Math.sin(Math.min(fov, 2 * Math.atan(Math.tan(fov / 2) * aspect)) / 2);
  let radius = sph.radius, phi = sph.phi, theta = sph.theta;
  if (kind === 'view' && aspect < screenAspect && vfov >= 70 * Math.PI / 180 - 1e-6) radius = Math.max(radius, fitDist(vfov) * .8);
  if (kind === 'bird') { vfov = 34 * Math.PI / 180; phi = 52 * Math.PI / 180; radius = fitDist(vfov) * .92; }
  if (kind === 'top') { vfov = 30 * Math.PI / 180; phi = .0001; theta = 0; radius = fitDist(vfov) * .86; }
  if (kind === 'bench') { vfov = Math.max(vfov, 50 * Math.PI / 180); phi = 80 * Math.PI / 180; radius = R * .95; }
  if (kind === 'low') { vfov = 40 * Math.PI / 180; phi = 70 * Math.PI / 180; theta += .45; radius = fitDist(vfov) * .78; }
  if (move) {
    const k = ease(u);
    if (move === 'orbit') { theta += (k - 1) * Math.PI * 2 * .9; }
    if (move === 'flyin') { const p0 = 8 * Math.PI / 180; phi = p0 + (phi - p0) * k; radius *= 1.35 - .35 * k; theta += (1 - k) * -1.6; }
    if (move === 'low') { phi = 74 * Math.PI / 180; radius = Math.max(R * 1.05, radius * .8); theta += (u - 1) * Math.PI * 1.1; }
  }
  phi = clamp(phi, .0001, G.controls.maxPolarAngle || Math.PI * .48);
  const cam = new T.PerspectiveCamera(vfov * 180 / Math.PI, aspect, .1, 800);
  cam.position.copy(new T.Vector3().setFromSpherical(new T.Spherical(radius, phi, theta)).add(target));
  if (phi < .01) cam.up.set(0, 0, -1);
  cam.lookAt(target); cam.updateProjectionMatrix();
  return cam;
}
/** Renders the scene into `out` (W×H). The live view is restored right after. */
function render(G, out, cam) {
  const r = G.renderer, T = G.THREE, pr = r.getPixelRatio(), size = r.getSize(new T.Vector2()), helpers = [];
  // Editor helpers (selected-seat ring) stay out of photos and films.
  G.scene.traverse((o) => { if (o.userData?.selectionRing && o.visible) { helpers.push(o); o.visible = false; } });
  try { r.setPixelRatio(1); r.setSize(out.width, out.height, false); r.render(G.scene, cam); out.getContext('2d').drawImage(r.domElement, 0, 0, out.width, out.height); }
  finally { helpers.forEach((o) => { o.visible = true; }); r.setPixelRatio(pr); r.setSize(size.x, size.y, false); G.requestRender(); }
}

/* ---------- graphic ---------- */
const FONT = 'Inter, "GH Inter", system-ui, -apple-system, "Segoe UI", sans-serif';
function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
function wrap(g, text, maxW) { const words = String(text).split(/\s+/), lines = []; let line = ''; for (const w of words) { const t = line ? line + ' ' + w : w; if (g.measureText(t).width > maxW && line) { lines.push(line); line = w; } else line = t; } if (line) lines.push(line); return lines.slice(0, 3); }
/** Overlay over the rendered frame: wordmark, caption band (style caption), watermark. `t` = seconds into a film (null = still). */
function overlay(g, W, H, o, t = null) {
  const S = W / 1080, story = H / W > 1.6, padX = 64 * S, safeTop = story ? 230 * S : 56 * S, safeBottom = story ? 300 * S : 56 * S;
  const fade = t === null ? 1 : clamp((t - .35) / .7, 0, 1);
  g.save(); g.textBaseline = 'alphabetic';
  // wordmark
  g.globalAlpha = .96; g.fillStyle = 'rgba(17,16,24,.62)'; g.font = `700 ${30 * S}px ${FONT}`;
  const mark = 'gamefields', mw = g.measureText(mark).width; g.font = `700 ${18 * S}px ${FONT}`; const lw = g.measureText(' LAB').width;
  roundRect(g, padX - 18 * S, safeTop - 44 * S, mw + lw + 52 * S, 60 * S, 30 * S); g.fill();
  g.fillStyle = '#fff'; g.font = `700 ${30 * S}px ${FONT}`; g.fillText(mark, padX, safeTop); g.fillStyle = '#ff6b2c'; g.fillText('.', padX + mw, safeTop);
  g.fillStyle = '#c9b8ff'; g.font = `700 ${18 * S}px ${FONT}`; g.fillText(' LAB', padX + mw + 10 * S, safeTop - 2 * S);
  if (o.style === 'caption') {
    const bandH = (story ? 560 : 470) * S * (W > H ? .78 : 1);
    const grad = g.createLinearGradient(0, H - safeBottom - bandH, 0, H);
    grad.addColorStop(0, 'rgba(12,10,20,0)'); grad.addColorStop(.45, 'rgba(12,10,20,.55)'); grad.addColorStop(1, 'rgba(12,10,20,.82)');
    g.globalAlpha = fade; g.fillStyle = grad; g.fillRect(0, H - safeBottom - bandH, W, safeBottom + bandH);
    let y = H - safeBottom - 40 * S;
    g.fillStyle = 'rgba(255,255,255,.8)'; g.font = `500 ${24 * S}px ${FONT}`; g.fillText('Zaprojektowano w Gamefields Lab · gamefields.eu/lab', padX, y);
    y -= 62 * S; const sw = 34 * S;
    (o.info.colors || []).slice(0, 6).forEach((c, i) => { g.beginPath(); g.arc(padX + sw / 2 + i * (sw + 12 * S), y - sw / 2 + 6 * S, sw / 2, 0, Math.PI * 2); g.fillStyle = c; g.fill(); g.lineWidth = 2 * S; g.strokeStyle = 'rgba(255,255,255,.7)'; g.stroke(); });
    g.fillStyle = '#fff'; g.font = `600 ${27 * S}px ${FONT}`;
    const meta = [o.info.sport, o.info.pattern && 'wzór ' + o.info.pattern, o.info.palette && 'paleta ' + o.info.palette].filter(Boolean).join(' · ');
    g.fillText(meta, padX + ((o.info.colors || []).length ? Math.min(6, o.info.colors.length) * (sw + 12 * S) + 10 * S : 0), y);
    y -= 70 * S; g.font = `800 ${Math.round((W > H ? 62 : 74) * S)}px ${FONT}`;
    const lines = wrap(g, o.caption || 'Moje miejsce do gry.', W - padX * 2).reverse();
    for (const line of lines) { g.fillText(line, padX, y); y -= (W > H ? 70 : 84) * S; }
  } else {
    g.globalAlpha = .9; g.font = `600 ${22 * S}px ${FONT}`; const tag = 'gamefields.eu/lab', tw = g.measureText(tag).width;
    g.fillStyle = 'rgba(17,16,24,.55)'; roundRect(g, W - padX - tw - 28 * S, H - safeBottom - 46 * S, tw + 28 * S, 46 * S, 23 * S); g.fill();
    g.fillStyle = '#fff'; g.fillText(tag, W - padX - tw - 14 * S, H - safeBottom - 15 * S);
  }
  g.restore();
}
function compose(G, out, o, cam, t = null) { render(G, out, cam); overlay(out.getContext('2d'), out.width, out.height, o, t); }
const toBlob = (c, type = 'image/jpeg', q = .9) => new Promise((ok, no) => c.toBlob((b) => b ? ok(b) : no(Error('Nie udało się zapisać obrazu.')), type, q));

/* ---------- film ---------- */
const filmSupported = () => typeof window.VideoEncoder === 'function' && typeof window.VideoFrame === 'function' && !!window.GFShareCore?.Mp4Writer;
async function encoderConfig(w, h) {
  for (const codec of ['avc1.640028', 'avc1.4d0028', 'avc1.42e028']) { const c = {codec, width: w, height: h, bitrate: 6_000_000, framerate: 30, avc: {format: 'avc'}}; try { if ((await VideoEncoder.isConfigSupported(c)).supported) return c; } catch { /* next profile */ } }
  return null;
}
async function filmWebCodecs(G, o, {onProgress, signal}) {
  const {w, h} = FORMATS[o.format], fps = 30, N = Math.round(o.seconds * fps), cfg = await encoderConfig(w, h);
  if (!cfg) return null;
  const writer = new window.GFShareCore.Mp4Writer(w, h, fps); let failure = null;
  const enc = new VideoEncoder({output: (chunk, meta) => writer.add(chunk, meta), error: (e) => { failure = e instanceof Error ? e : Error(String(e)); }});
  enc.configure(cfg);
  const out = document.createElement('canvas'); out.width = w; out.height = h;
  try {
    for (let i = 0; i < N; i++) {
      if (signal?.aborted) throw new DOMException('Anulowano.', 'AbortError'); if (failure) throw failure;
      compose(G, out, o, makeCamera(G, w / h, o.shot, o.move, i / (N - 1)), i / fps);
      const frame = new VideoFrame(out, {timestamp: Math.round(i * 1e6 / fps), duration: Math.round(1e6 / fps)}); enc.encode(frame, {keyFrame: i % (fps * 2) === 0}); frame.close();
      onProgress?.((i + 1) / N);
      while (enc.encodeQueueSize > 4) await new Promise((r) => setTimeout(r, 4));
      await new Promise((r) => setTimeout(r, 0));
    }
    await enc.flush(); if (failure) throw failure;
    return writer.finish();
  } finally { if (enc.state !== 'closed') enc.close(); }
}
async function filmRecorder(G, o, {onProgress, signal}) {
  const types = ['video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9', 'video/webm;codecs=vp8', 'video/webm'];
  const type = typeof MediaRecorder === 'function' ? types.find((t) => MediaRecorder.isTypeSupported?.(t)) : null;
  if (!type) throw Error('Ta przeglądarka nie nagra filmu. Zrób zdjęcie albo otwórz Lab w Chrome lub Safari.');
  const k = o.format === 'wide' ? 1 : .75, w = Math.round(FORMATS[o.format].w * k / 2) * 2, h = Math.round(FORMATS[o.format].h * k / 2) * 2;
  const out = document.createElement('canvas'); out.width = w; out.height = h;
  const stream = out.captureStream(30), rec = new MediaRecorder(stream, {mimeType: type, videoBitsPerSecond: 5_000_000}), chunks = [];
  rec.ondataavailable = (e) => e.data.size && chunks.push(e.data);
  const done = new Promise((ok) => { rec.onstop = ok; });
  compose(G, out, o, makeCamera(G, w / h, o.shot, o.move, 0), 0); rec.start(250);
  const t0 = performance.now(), ms = o.seconds * 1000;
  try {
    while (true) {
      if (signal?.aborted) throw new DOMException('Anulowano.', 'AbortError');
      const u = (performance.now() - t0) / ms; if (u >= 1) break;
      compose(G, out, o, makeCamera(G, w / h, o.shot, o.move, u), u * o.seconds); onProgress?.(u);
      await new Promise((r) => requestAnimationFrame(r));
    }
  } finally { rec.stop(); stream.getTracks().forEach((t) => t.stop()); }
  await done;
  return new Blob(chunks, {type: type.split(';')[0]});
}
async function makeFilm(G, o, opts) { return (filmSupported() && await filmWebCodecs(G, o, opts)) || filmRecorder(G, o, opts); }

/* ---------- sharing ---------- */
let HOST = window; // the window the user clicks in (the page when embedded): share needs its user activation
async function shareFile(blob, name, text, url) {
  const file = new File([blob], name, {type: blob.type}), nav = HOST.navigator;
  if (nav.canShare?.({files: [file]})) {
    try { await nav.share({files: [file], title: 'Gamefields Lab', text: url ? `${text} ${url}` : text}); track('share_native_done'); return 'Udostępniono.'; }
    catch (e) { if (e?.name === 'AbortError') return ''; }
  }
  download(blob, name); return 'Ta przeglądarka nie udostępnia plików bezpośrednio — plik został pobrany. Dodaj go w aplikacji (Instagram, TikTok, Facebook).';
}
function download(blob, name) { const d = HOST.document, a = d.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; d.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }
const fileName = (G, ext) => `gamefields-lab-${G.mode}-${new Date().toISOString().slice(0, 16).replace(/[:T]/g, '-')}.${ext}`;

/* ---------- UI ---------- */
const seg = (name, items, value) => `<div class="lm-seg" role="radiogroup" data-opt="${name}">${Object.entries(items).map(([k, v]) => `<button type="button" role="radio" data-value="${k}" aria-checked="${k === value}">${esc(typeof v === 'string' ? v : v.label)}</button>`).join('')}</div>`;

/* Embedded on a gamefields.eu page (same origin): the window opens over the whole page, not inside the iframe. */
function hostDocument() {
  try { if (window.parent !== window && window.parent.location.origin === location.origin) return window.parent.document; } catch { /* other origin */ }
  return document;
}
function ensureStyles(doc) {
  if (doc === document || doc.getElementById('lab-share-css')) return;
  const l = doc.createElement('link'); l.id = 'lab-share-css'; l.rel = 'stylesheet'; l.href = new URL('lab-share.css?v=wp1', import.meta.url).href; doc.head.append(l);
}

function build(G) {
  const doc = hostDocument(); ensureStyles(doc); HOST = doc.defaultView || window;
  const o = {format: 'story', shot: 'view', style: 'caption', move: 'orbit', seconds: 6, caption: 'Moje miejsce do gry.'};
  const tray = []; // {kind:'image'|'video', blob, url}
  let current = null, filmBlob = null, busy = null, config = null;
  const dlg = doc.createElement('dialog'); dlg.className = 'lab-media'; dlg.setAttribute('aria-labelledby', 'lm-title');
  dlg.innerHTML = `<div class="lm-shell">
   <header class="lm-head"><div><p class="lm-eyebrow">GAMEFIELDS LAB · MEDIA</p><h2 id="lm-title">Zdjęcia i film z Twojej przestrzeni</h2></div><button type="button" class="lm-x" data-close aria-label="Zamknij">✕</button></header>
   <div class="lm-body">
    <div class="lm-stage"><div class="lm-frame"><canvas class="lm-canvas" aria-label="Podgląd grafiki"></canvas><video class="lm-video" playsinline controls loop hidden></video><div class="lm-progress" hidden><div class="lm-bar"><i></i></div><p>Nagrywam film… <b>0%</b></p><button type="button" class="lm-cancel">Anuluj</button></div></div>
     <p class="lm-note">Podgląd poglądowy z modelu koncepcyjnego. Kolory na ekranie mogą różnić się od nawierzchni.</p></div>
    <div class="lm-side">
     <section><h3>1. Kadr</h3><label class="lm-l">Format</label>${seg('format', FORMATS, o.format)}<label class="lm-l">Ujęcie</label>${seg('shot', SHOTS, o.shot)}<label class="lm-l">Styl</label>${seg('style', STYLES, o.style)}
      <label class="lm-l" for="lm-caption">Podpis</label><input id="lm-caption" class="lm-input" maxlength="60" value="${esc(o.caption)}">
      <label class="lm-l">Światło</label><div class="lm-seg" data-light><button type="button" data-value="day">Dzień</button><button type="button" data-value="night">Noc</button></div></section>
     <section><h3>2. Zdjęcie</h3><div class="lm-row"><button type="button" class="lm-btn lm-primary" data-act="photo">Zrób zdjęcie</button></div>
      <div class="lm-row" data-photo-actions hidden><button type="button" class="lm-btn" data-act="photo-share">Udostępnij</button><button type="button" class="lm-btn" data-act="photo-download">Pobierz JPG</button><button type="button" class="lm-btn" data-act="photo-add">+ Do publikacji</button></div></section>
     <section><h3>3. Film</h3><label class="lm-l">Ruch kamery</label>${seg('move', MOVES, o.move)}<label class="lm-l">Długość</label>${seg('seconds', {6: '6 s', 10: '10 s'}, String(o.seconds))}
      <div class="lm-row"><button type="button" class="lm-btn lm-primary" data-act="film">Nagraj film</button></div>
      <div class="lm-row" data-film-actions hidden><button type="button" class="lm-btn" data-act="film-share">Udostępnij</button><button type="button" class="lm-btn" data-act="film-download">Pobierz</button><button type="button" class="lm-btn" data-act="film-add">+ Do publikacji</button></div>
      <p class="lm-hint">Film powstaje w Twojej przeglądarce (H.264 MP4). Na telefonie może to potrwać do minuty.</p></section>
     <section class="lm-publish"><h3>4. Galeria Lab</h3><p class="lm-hint">Pokaż swoją przestrzeń innym. Dodaj do 4 zdjęć i 1 film — inni zobaczą je w Galerii Lab i mogą otworzyć Twój projekt jako punkt wyjścia.</p>
      <div class="lm-tray" aria-live="polite"></div>
      <label class="lm-l" for="lm-nick">Pseudonim (opcjonalnie)</label><input id="lm-nick" class="lm-input" maxlength="24" placeholder="np. Ola z Mokotowa" autocomplete="nickname">
      <label class="lm-check"><input type="checkbox" id="lm-accept"><span>Publikuję te materiały w Galerii Lab na gamefields.eu i mam prawa do obrazów użytych w projekcie. <a href="/polityka-prywatnosci/" target="_blank" rel="noopener">Prywatność</a></span></label>
      <label class="lm-check"><input type="checkbox" id="lm-social"><span>Gamefields może pokazać projekt w swoich mediach społecznościowych z moim pseudonimem.</span></label>
      <button type="button" class="lm-btn lm-primary lm-wide" data-act="publish" disabled>Opublikuj w Galerii Lab</button>
      <div class="lm-mine"></div></section>
     <p class="lm-status" role="status" aria-live="polite"></p>
    </div></div></div>`;
  doc.body.append(dlg);
  const canvas = $('.lm-canvas', dlg), video = $('.lm-video', dlg), status = (t) => { $('.lm-status', dlg).textContent = t || ''; };
  const info = () => { const d = G.describe(); return {...d, sport: G.sportName}; };
  const opts = () => ({...o, info: info()});
  const syncSeg = () => { dlg.querySelectorAll('[data-opt]').forEach((s) => s.querySelectorAll('button').forEach((b) => b.setAttribute('aria-checked', String(b.dataset.value === String(o[s.dataset.opt]))))); const light = G.state().light; dlg.querySelectorAll('[data-light] button').forEach((b) => b.setAttribute('aria-checked', String(b.dataset.value === light))); };
  const setBusy = (v) => { busy = v; dlg.querySelectorAll('[data-act]').forEach((b) => { b.disabled = !!v || (b.dataset.act === 'publish' && !canPublish()); }); };
  const canPublish = () => tray.some((t) => t.kind === 'image') && $('#lm-accept', dlg).checked && !busy;
  function preview() {
    const {w, h} = FORMATS[o.format]; canvas.width = w; canvas.height = h; video.hidden = true; canvas.hidden = false;
    compose(G, canvas, opts(), makeCamera(G, w / h, o.shot));
  }
  let pend = 0; const schedulePreview = () => { cancelAnimationFrame(pend); pend = requestAnimationFrame(() => { try { preview(); } catch (e) { console.error(e); status('Podgląd jest niedostępny w tej przeglądarce.'); } }); };
  function renderTray() {
    $('.lm-tray', dlg).innerHTML = tray.length ? tray.map((t, i) => `<figure>${t.kind === 'image' ? `<img src="${t.url}" alt="Zdjęcie ${i + 1}">` : `<video src="${t.url}" muted playsinline></video><span>▶ film</span>`}<button type="button" data-remove="${i}" aria-label="Usuń z publikacji">✕</button></figure>`).join('') : '<p class="lm-empty">Zrób zdjęcie lub film i kliknij „+ Do publikacji”.</p>';
    setBusy(busy);
  }
  function renderMine() {
    const list = receipts();
    $('.lm-mine', dlg).innerHTML = list.length ? `<h4>Twoje publikacje</h4>${list.slice(0, 5).map((r) => `<p><a href="${esc(r.url)}" target="_top">${esc(r.title || 'Projekt')}</a> <button type="button" class="lm-link" data-withdraw="${esc(r.id)}">Wycofaj</button></p>`).join('')}` : '';
  }
  function addToTray(kind, blob) {
    if (kind === 'image' && tray.filter((t) => t.kind === 'image').length >= MAX_IMAGES) return status(`Możesz opublikować do ${MAX_IMAGES} zdjęć.`);
    if (kind === 'video') { const i = tray.findIndex((t) => t.kind === 'video'); if (i >= 0) { URL.revokeObjectURL(tray[i].url); tray.splice(i, 1); } }
    tray.push({kind, blob, url: URL.createObjectURL(blob)}); renderTray(); status(kind === 'image' ? 'Dodano zdjęcie do publikacji.' : 'Dodano film do publikacji.');
  }

  dlg.addEventListener('click', async (e) => {
    const t = e.target;
    if (t.closest('[data-close]') || t === dlg) { if (!busy) dlg.close(); return; }
    const segBtn = t.closest('[data-opt] button');
    if (segBtn) { const k = segBtn.parentElement.dataset.opt; o[k] = k === 'seconds' ? Number(segBtn.dataset.value) : segBtn.dataset.value; syncSeg(); if (!['move', 'seconds'].includes(k)) { current = null; $('[data-photo-actions]', dlg).hidden = true; schedulePreview(); } return; }
    const lightBtn = t.closest('[data-light] button');
    if (lightBtn) { document.querySelector(`#light button[data-value="${lightBtn.dataset.value}"]`)?.click(); setTimeout(() => { syncSeg(); schedulePreview(); }, 60); return; }
    const rm = t.closest('[data-remove]'); if (rm) { const [x] = tray.splice(Number(rm.dataset.remove), 1); URL.revokeObjectURL(x.url); renderTray(); return; }
    const wd = t.closest('[data-withdraw]'); if (wd) { withdraw(wd.dataset.withdraw); return; }
    const act = t.closest('[data-act]')?.dataset.act; if (!act || busy) return;
    try {
      if (act === 'photo') { preview(); current = await toBlob(canvas); $('[data-photo-actions]', dlg).hidden = false; status('Zdjęcie gotowe.'); track('lab_photo_generated', {format: o.format, shot: o.shot}); }
      if (act === 'photo-download' && current) { download(current, fileName(G, 'jpg')); track('lab_photo_download'); }
      if (act === 'photo-share' && current) { status(await shareFile(current, fileName(G, 'jpg'), o.caption, lastLink())); track('lab_photo_share'); }
      if (act === 'photo-add' && current) addToTray('image', current);
      if (act === 'film') await recordFilm();
      if (act === 'film-download' && filmBlob) { download(filmBlob, fileName(G, filmBlob.type.includes('webm') ? 'webm' : 'mp4')); track('lab_film_download'); }
      if (act === 'film-share' && filmBlob) { status(await shareFile(filmBlob, fileName(G, filmBlob.type.includes('webm') ? 'webm' : 'mp4'), o.caption, lastLink())); track('lab_film_share'); }
      if (act === 'film-add' && filmBlob) addToTray('video', filmBlob);
      if (act === 'publish') await publish();
    } catch (err) { if (err?.name !== 'AbortError') { console.error(err); status(err.message || 'Coś poszło nie tak. Spróbuj ponownie.'); } }
  });
  dlg.addEventListener('cancel', (e) => { if (busy) e.preventDefault(); });
  $('#lm-caption', dlg).addEventListener('input', (e) => { o.caption = e.target.value.slice(0, 60); schedulePreview(); });
  $('#lm-accept', dlg).addEventListener('change', () => setBusy(busy));
  const lastLink = () => receipts()[0]?.url || location.origin + '/gamefields-lab/';

  async function recordFilm() {
    const ctrl = new AbortController(), prog = $('.lm-progress', dlg), bar = $('.lm-bar i', prog), pct = $('b', prog);
    prog.hidden = false; setBusy('film'); $('.lm-cancel', prog).onclick = () => ctrl.abort(); track('lab_film_start', {move: o.move});
    const t0 = performance.now();
    try {
      filmBlob = await makeFilm(G, opts(), {signal: ctrl.signal, onProgress: (p) => { bar.style.width = (p * 100).toFixed(1) + '%'; pct.textContent = Math.round(p * 100) + '%'; }});
      video.src && URL.revokeObjectURL(video.src); video.src = URL.createObjectURL(filmBlob); video.hidden = false; canvas.hidden = true; video.play().catch(() => {});
      $('[data-film-actions]', dlg).hidden = false; status(`Film gotowy (${(filmBlob.size / 1048576).toFixed(1)} MB, ${Math.round((performance.now() - t0) / 1000)} s).`); track('lab_film_generated');
    } catch (e) { if (e?.name === 'AbortError') status('Nagrywanie anulowane.'); else throw e; }
    finally { prog.hidden = true; setBusy(null); }
  }
  async function getConfig() { if (!config) config = await fetch(API + 'config', {credentials: 'same-origin'}).then((r) => r.json()).catch(() => ({maxUpload: 8 * 1048576})); return config; }
  async function publish() {
    if (!canPublish()) return;
    const cfg = await getConfig(), max = cfg.maxUpload || 8 * 1048576, fd = new FormData(), st = G.state();
    const total = tray.reduce((s, t) => s + t.blob.size, 0);
    if (total > max) return status(`Materiały mają ${(total / 1048576).toFixed(1)} MB, a limit to ${(max / 1048576).toFixed(0)} MB. Usuń film albo nagraj krótszy (6 s).`);
    fd.append('state', JSON.stringify(st)); fd.append('mode', G.mode); if (G.mode === 'panna') fd.append('arena', st.panna?.model || ''); fd.append('title', o.caption || ''); fd.append('nickname', $('#lm-nick', dlg).value.trim());
    fd.append('accept', '1'); fd.append('social', $('#lm-social', dlg).checked ? '1' : '0'); fd.append('describe', JSON.stringify(G.describe()));
    tray.filter((t) => t.kind === 'image').forEach((t, i) => fd.append('image' + i, t.blob, `lab-${i}.jpg`));
    const v = tray.find((t) => t.kind === 'video'); if (v) fd.append('video', v.blob, v.blob.type.includes('webm') ? 'lab.webm' : 'lab.mp4');
    setBusy('publish'); status('Publikuję…');
    try {
      const res = await fetch(API + 'works', {method: 'POST', body: fd, credentials: 'omit'}), data = await res.json().catch(() => ({}));
      if (!res.ok) throw Error(data.message || 'Nie udało się opublikować. Spróbuj ponownie.');
      saveReceipts([{id: data.id, key: data.key, url: data.url, title: data.title, createdAt: data.createdAt}, ...receipts().filter((r) => r.id !== data.id)]);
      tray.splice(0).forEach((t) => URL.revokeObjectURL(t.url)); renderTray(); renderMine();
      status('Gotowe — Twoja przestrzeń jest w Galerii Lab.'); $('.lm-status', dlg).insertAdjacentHTML('beforeend', ` <a href="${esc(data.url)}" target="_top">Zobacz publikację →</a>`);
      track('lab_published'); window.parent?.postMessage({type: 'gf-lab-published', id: data.id}, location.origin);
    } finally { setBusy(null); }
  }
  async function withdraw(id) {
    const r = receipts().find((x) => x.id === id); if (!r || !HOST.confirm('Wycofać tę publikację z Galerii Lab? Zdjęcia i film zostaną usunięte.')) return;
    const res = await fetch(API + 'works/' + encodeURIComponent(id), {method: 'DELETE', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({key: r.key}), credentials: 'omit'});
    if (res.ok || res.status === 404) { saveReceipts(receipts().filter((x) => x.id !== id)); renderMine(); status('Publikacja wycofana.'); window.parent?.postMessage({type: 'gf-lab-published', id}, location.origin); }
    else status((await res.json().catch(() => ({}))).message || 'Nie udało się wycofać.');
  }
  return {open() { syncSeg(); renderTray(); renderMine(); status(''); dlg.showModal(); schedulePreview(); track('lab_media_open'); }};
}

const G = await ready();
let ui = null;
const open = () => { try { (ui ||= build(G)).open(); } catch (e) { console.error(e); alert('Zdjęcia i film nie działają w tej przeglądarce.'); } };
document.getElementById('lab-media-open')?.addEventListener('click', open);
document.getElementById('lab-media-quick')?.addEventListener('click', open);
if (new URLSearchParams(location.search).get('media') === '1') open();
