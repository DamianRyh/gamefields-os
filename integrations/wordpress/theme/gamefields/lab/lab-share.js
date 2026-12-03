/* Gamefields Lab · Udostępnij swoją przestrzeń (motyw gamefields.eu, 12.2026).
   To samo co „Udostępnij swoje boisko” w Studiu i na stronie głównej: szablony Clean i Street (lab-compose.js = kopia
   share-media Studia), formaty Stories i Post, tło, podpis, Udostępnij / Pobierz / Kopiuj link, to samo okno (gfhs).
   Model wycięty z tła jak w Studiu. Film: „Przegląd elementów” (zbliżenia najważniejszych elementów z krótką kartą)
   albo „Obrót” jak w Studiu; H.264 MP4 przez WebCodecs (Mp4Writer z gf-share-core.js), bez WebCodecs MediaRecorder.
   Galeria Lab: /wp-json/gflab/v1/works (inc/lab-gallery.php). Nic nie jest wysyłane bez kliknięcia „Opublikuj”. */
import {compose, card, trim, matte, feather, lum, BRAND, BACKGROUNDS, FORMAT_SIZE, MODEL_SLOT} from './lab-compose.js?v=wp3';

const API = '/wp-json/gflab/v1/';
const RECEIPTS = 'gf-lab-receipts';
const MAX_IMAGES = 4, FPS = 30, ORBIT_SECONDS = 6;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const ease = (x) => { x = clamp(x, 0, 1); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const deg = (d) => d * Math.PI / 180;
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'})[c]);
const receipts = () => { try { const v = JSON.parse(localStorage.getItem(RECEIPTS) || '[]'); return Array.isArray(v) ? v : []; } catch { return []; } };
const saveReceipts = (list) => { try { localStorage.setItem(RECEIPTS, JSON.stringify(list.slice(0, 30))); return true; } catch { return false; } };
const phone = () => matchMedia('(pointer:coarse)').matches;
function ready() { return window.GFLab ? Promise.resolve(window.GFLab) : new Promise((ok) => window.addEventListener('gflab-ready', () => ok(window.GFLab), {once: true})); }

/* Embedded on a gamefields.eu page (same origin): the window opens over the whole page and uses its fonts. */
let HOST = window;
function hostWindow() { try { if (window.parent !== window && window.parent.location.origin === location.origin) return window.parent; } catch { /* other origin */ } return window; }
const canvasEl = () => HOST.document.createElement('canvas');
function emit(name, detail = {}) { try { const d = {name, source: 'lab', ...detail}; window.dispatchEvent(new CustomEvent('gf-share', {detail: d})); if (HOST !== window) HOST.dispatchEvent(new HOST.CustomEvent('gf-share', {detail: d})); } catch { /* analytics only */ } }

/* ---------- camera ---------- */
function fitRadius(G) {
  const {L, W, wild} = G.size;
  if (wild) { const st = G.state(), l = Number(st.plot?.length) || 50, w = Number(st.plot?.width) || 32; return .5 * Math.hypot(Math.max(l, L + 4), Math.max(w, W + 4)) * .92; }
  return .5 * Math.hypot(L + 4, W + 4) * 1.02;
}
/** Camera for a frame of aspect `aspect`: kind view (the user's view, whole space in frame) or low (street level); u = orbit for films. */
function makeCamera(G, aspect, kind, u = null, tight = false) {
  const T = G.THREE, cam0 = G.camera, target = G.controls.target.clone();
  const sph = new T.Spherical().setFromVector3(cam0.position.clone().sub(target));
  // Stills are trimmed to the model, so they frame the whole space. Films fill the template's slot: closer, edges fade out.
  const vfov = deg(aspect < 1 ? 44 : 30), hfov = 2 * Math.atan(Math.tan(vfov / 2) * aspect), R = fitRadius(G), fit = tight ? Math.min(hfov, vfov * (kind === 'low' ? 1.8 : 1.3)) : Math.min(vfov, hfov);
  let phi = clamp(sph.phi, deg(28), deg(62)), theta = sph.theta, radius = R / Math.sin(fit / 2) * .96;
  if (kind === 'low') { phi = deg(72); theta += .35; radius *= .92; }
  if (u !== null) { const k = ease(u / .86), m = 1 - Math.pow(1 - clamp(u / .86, 0, 1), 3); theta += deg(200) * (k - 1); phi = deg(40) + (phi - deg(40)) * k; radius *= 1.16 - .16 * m; }
  const cam = new T.PerspectiveCamera(vfov * 180 / Math.PI, aspect, .1, 800);
  cam.position.copy(new T.Vector3().setFromSpherical(new T.Spherical(radius, clamp(phi, .01, G.controls.maxPolarAngle || deg(86)), theta)).add(target));
  cam.lookAt(target); cam.updateProjectionMatrix();
  return cam;
}
const poseOf = (cam, target) => ({pos: cam.position.toArray(), target: target.toArray(), fov: cam.fov});
function poseCamera(G, aspect, p) { const cam = new G.THREE.PerspectiveCamera(p.fov, aspect, .1, 800); cam.position.set(...p.pos); cam.lookAt(new G.THREE.Vector3(...p.target)); cam.updateProjectionMatrix(); return cam; }

/* ---------- shots: the Lab scene cut out like the Studio's model (render on black and on white, then matte) ---------- */
function shoot(G, w, h, cam) {
  const r = G.renderer, T = G.THREE, sc = G.scene, pr = r.getPixelRatio(), sizeV = r.getSize(new T.Vector2()), bg = sc.background, fog = sc.fog, plot = G.plot(), plotVisible = plot?.visible, helpers = [];
  sc.traverse((o) => { if (o.userData?.selectionRing && o.visible) { helpers.push(o); o.visible = false; } });
  const black = canvasEl(), white = canvasEl(); black.width = white.width = w; black.height = white.height = h;
  try {
    sc.fog = null; if (plot) plot.visible = false;
    r.setPixelRatio(1); r.setSize(w, h, false);
    sc.background = new T.Color(0, 0, 0); r.render(sc, cam); black.getContext('2d', {willReadFrequently: true}).drawImage(r.domElement, 0, 0, w, h);
    sc.background = new T.Color(1, 1, 1); r.render(sc, cam); white.getContext('2d', {willReadFrequently: true}).drawImage(r.domElement, 0, 0, w, h);
  } finally {
    sc.background = bg; sc.fog = fog; if (plot) plot.visible = plotVisible; helpers.forEach((o) => { o.visible = true; });
    r.setPixelRatio(pr); r.setSize(sizeV.x, sizeV.y, false); G.requestRender();
  }
  return matte(black, white);
}

/* ---------- film plan ----------
   orbit: the Studio's move (crane down, dolly in, eased 200° orbit) over the whole space.
   tour: wide shot, then close-ups of the key elements (GFLab.elements()) with a short card each, then back to the space. */
const TOUR = {intro: 1.6, move: 1.25, hold: 1.8, outroMove: 1.3, outro: 1.4, max: 5};
function elementPose(G, el, aspect) {
  const T = G.THREE, b = new T.Box3(new T.Vector3(...el.box.min), new T.Vector3(...el.box.max)), c = b.getCenter(new T.Vector3()), size = b.getSize(new T.Vector3());
  const vfov = deg(aspect < 1 ? 44 : 30), hfov = 2 * Math.atan(Math.tan(vfov / 2) * aspect), fit = aspect < 1 ? .6 * hfov + .4 * vfov : Math.min(vfov, hfov);
  const view = G.camera.position.clone().sub(G.controls.target).setY(0); if (view.lengthSq() < 1e-6) view.set(0, 0, 1); view.normalize();
  let target = c.clone(), dir, elev, r = Math.max(.5 * Math.hypot(size.x, size.y, size.z), 1.4);
  if (el.look === 'aerial') { dir = view; elev = deg(50); target.y = 0; r = .5 * Math.hypot(size.x, size.z) * .72; }
  else if (el.look === 'fence') { target.set(0, 1.1, b.max.z); dir = new T.Vector3(.35, 0, 1).normalize(); elev = deg(20); }
  else if (el.look === 'front') { dir = new T.Vector3(-c.x, 0, -c.z); if (dir.lengthSq() < 1) dir = view.clone(); dir.normalize().lerp(view, .25).normalize(); elev = deg(16); r *= 1.05; }
  else { dir = new T.Vector3(c.x, 0, c.z); if (dir.lengthSq() < 1) dir = view.clone(); dir.normalize().lerp(view, .35).normalize(); elev = deg(26); }
  if (el.look !== 'aerial') r = Math.min(r, el.look === 'fence' ? 3.6 : 4.6);
  const dist = Math.max(r / Math.sin(fit / 2), 3.2);
  const pos = target.clone().add(new T.Vector3(dir.x * Math.cos(elev), Math.sin(elev), dir.z * Math.cos(elev)).multiplyScalar(dist)); pos.y = Math.max(pos.y, .9);
  return {pos: pos.toArray(), target: target.toArray(), fov: vfov * 180 / Math.PI};
}
function lerpPose(G, a, b, k) {
  const T = G.THREE, pa = new T.Vector3(...a.pos), pb = new T.Vector3(...b.pos), e = ease(k), pos = pa.clone().lerp(pb, e);
  pos.y += Math.sin(Math.PI * e) * pa.distanceTo(pb) * .18;
  return {pos: pos.toArray(), target: new T.Vector3(...a.target).lerp(new T.Vector3(...b.target), e).toArray(), fov: a.fov + (b.fov - a.fov) * e};
}
function drift(G, p, h, amount = 7) {
  const T = G.THREE, t = new T.Vector3(...p.target), off = new T.Vector3(...p.pos).sub(t);
  off.applyAxisAngle(new T.Vector3(0, 1, 0), deg(h * amount)).multiplyScalar(1 - .06 * h);
  return {...p, pos: t.add(off).toArray()};
}
function tourElements(G) { return (G.elements?.() || []).slice(0, TOUR.max); }
function tourSeconds(n) { return TOUR.intro + n * (TOUR.move + TOUR.hold) + TOUR.outroMove + TOUR.outro; }
function filmPlan(G, st, aspect) {
  const kind = st.style === 'street' ? 'low' : 'view';
  if (st.move !== 'tour') return {seconds: ORBIT_SECONDS, at: (t) => ({cam: makeCamera(G, aspect, kind, clamp(t / ORBIT_SECONDS, 0, 1), true), card: null, soft: true})};
  const els = tourElements(G), n = els.length, wide = poseOf(makeCamera(G, aspect, kind, null, true), G.controls.target);
  const poses = els.map((el) => elementPose(G, el, aspect)), segs = []; let t = 0;
  const push = (k, dur, from, to, i) => { segs.push({kind: k, t0: t, t1: t + dur, from, to, i}); t += dur; };
  push('intro', TOUR.intro, wide, wide); let prev = drift(G, wide, 1, 5);
  poses.forEach((p, i) => { push('move', TOUR.move, prev, p, i); push('hold', TOUR.hold, p, p, i); prev = drift(G, p, 1); });
  push('move', TOUR.outroMove, prev, wide, -1); push('outro', TOUR.outro, wide, wide);
  const cardOf = (i, alpha) => ({...els[i], index: i + 1, count: n, alpha});
  return {seconds: t, at(time) {
    const s = segs.find((q) => time < q.t1) || segs[segs.length - 1], h = clamp((time - s.t0) / (s.t1 - s.t0), 0, 1), before = segs[segs.indexOf(s) - 1];
    let pose, c = null, soft = true;
    if (s.kind === 'intro') pose = drift(G, wide, h, 5);
    else if (s.kind === 'outro') pose = drift(G, wide, h * .5, 5);
    else if (s.kind === 'hold') { pose = drift(G, s.from, h); c = cardOf(s.i, h * TOUR.hold / .35); }
    else { pose = lerpPose(G, s.from, s.to, h); if (before?.kind === 'hold') c = cardOf(before.i, 1 - h / .3); }
    return {cam: poseCamera(G, aspect, pose), card: c, soft};
  }};
}

/* ---------- film encoding ---------- */
const filmSupported = () => typeof HOST.VideoEncoder === 'function' && typeof HOST.VideoFrame === 'function' && !!window.GFShareCore?.Mp4Writer;
async function encoderConfig(w, h) {
  for (const codec of ['avc1.640028', 'avc1.4d0028', 'avc1.42e028']) { const c = {codec, width: w, height: h, bitrate: 8_000_000, framerate: FPS, avc: {format: 'avc'}}; try { if ((await HOST.VideoEncoder.isConfigSupported(c)).supported) return c; } catch { /* next profile */ } }
  return null;
}
const slotAspect = (st) => MODEL_SLOT[st.style][st.format][0] / MODEL_SLOT[st.style][st.format][1];
/** One frame of the film: the 3D frame at the template's model slot, the template, and the element card. */
function filmFrame(G, st, f, plan, t, out, surface) {
  const [sw, sh] = MODEL_SLOT[st.style][st.format], q = phone() ? 1.15 : 1.4, fr = plan.at(t);
  let shot = shoot(G, Math.round(sw * q), Math.round(sh * q), fr.cam); if (fr.soft) shot = feather(shot);
  const layout = compose(out, {format: st.format, style: st.style, background: st.bg, facts: f, images: {hero: shot, low: shot, surface}, anim: t});
  if (fr.card) card(out, layout, fr.card);
}
async function filmWebCodecs(G, st, f, {onProgress, signal}) {
  const [W, H] = FORMAT_SIZE[st.format], cfg = await encoderConfig(W, H); if (!cfg) return null;
  const plan = filmPlan(G, st, slotAspect(st)), N = Math.round(plan.seconds * FPS), surface = G.surface();
  const writer = new window.GFShareCore.Mp4Writer(W, H, FPS); let failure = null;
  const enc = new HOST.VideoEncoder({output: (chunk, meta) => writer.add(chunk, meta), error: (e) => { failure = e instanceof Error ? e : Error(String(e)); }});
  enc.configure(cfg);
  const out = canvasEl();
  try {
    for (let i = 0; i < N; i++) {
      if (signal?.aborted) throw new DOMException('Anulowano.', 'AbortError'); if (failure) throw failure;
      filmFrame(G, st, f, plan, i / FPS, out, surface);
      const frame = new HOST.VideoFrame(out, {timestamp: Math.round(i * 1e6 / FPS), duration: Math.round(1e6 / FPS)}); enc.encode(frame, {keyFrame: i % (FPS * 2) === 0}); frame.close();
      onProgress?.((i + 1) / N);
      while (enc.encodeQueueSize > 4) await new Promise((r) => setTimeout(r, 4));
      await new Promise((r) => setTimeout(r, 0));
    }
    await enc.flush(); if (failure) throw failure;
    return {blob: writer.finish(), seconds: plan.seconds};
  } finally { if (enc.state !== 'closed') enc.close(); }
}
async function filmRecorder(G, st, f, {onProgress, signal}) {
  const types = ['video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9', 'video/webm;codecs=vp8', 'video/webm'];
  const MR = HOST.MediaRecorder, type = typeof MR === 'function' ? types.find((t) => MR.isTypeSupported?.(t)) : null;
  if (!type) throw Error('Ta przeglądarka nie nagra filmu. Pobierz grafikę PNG albo otwórz Lab w Chrome lub Safari.');
  const plan = filmPlan(G, st, slotAspect(st)), surface = G.surface(), out = canvasEl();
  filmFrame(G, st, f, plan, 0, out, surface);
  const stream = out.captureStream(FPS), rec = new MR(stream, {mimeType: type, videoBitsPerSecond: 6_000_000}), chunks = [];
  rec.ondataavailable = (e) => e.data.size && chunks.push(e.data);
  const done = new Promise((ok) => { rec.onstop = ok; }); rec.start(250);
  const t0 = performance.now(), ms = plan.seconds * 1000;
  try {
    while (true) {
      if (signal?.aborted) throw new DOMException('Anulowano.', 'AbortError');
      const u = (performance.now() - t0) / ms; if (u >= 1) break;
      filmFrame(G, st, f, plan, u * plan.seconds, out, surface); onProgress?.(u);
      await new Promise((r) => requestAnimationFrame(r));
    }
  } finally { rec.stop(); stream.getTracks().forEach((t) => t.stop()); }
  await done;
  return {blob: new Blob(chunks, {type: type.split(';')[0]}), seconds: plan.seconds};
}
async function makeFilm(G, st, f, opts) { return (filmSupported() && await filmWebCodecs(G, st, f, opts)) || filmRecorder(G, st, f, opts); }

/* ---------- the window: same look as the Studio / homepage share window (gfhs) ---------- */
const CSS = '.gfhs{border:0;padding:0;max-width:min(980px,calc(100vw - 24px));width:100%;max-height:calc(100dvh - 24px);border-radius:18px;background:#F4F1EE;color:#47132D;font-family:GHInter,Inter,Arial,sans-serif;box-shadow:0 30px 80px rgba(0,0,0,.35)}' +
  '.gfhs::backdrop{background:rgba(20,10,30,.62)}' +
  '.gfhs-in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:22px;padding:22px;max-height:calc(100dvh - 24px);overflow:auto;box-sizing:border-box}' +
  '.gfhs-stage{background:#1F2A6B;border-radius:14px;padding:16px;display:grid;place-items:center;align-self:start;position:sticky;top:0}' +
  '.gfhs-frame{position:relative;width:100%;max-width:300px;border-radius:10px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.35);background:#fff;line-height:0}' +
  '.gfhs-frame canvas,.gfhs-frame video{display:block;width:100%;height:auto}.gfhs-frame [hidden]{display:none}' +
  '.gfhs-wait{position:absolute;inset:0;display:grid;place-items:center;margin:0;padding:16px;text-align:center;font-size:14px;line-height:1.4;color:#6F5A66;background:#F4F1EE}' +
  '.gfhs-bar{position:absolute;left:10px;right:10px;bottom:10px;display:flex;gap:8px;align-items:center;padding:8px;border-radius:999px;background:rgba(28,9,18,.82);line-height:1}' +
  '.gfhs-bar i{display:block;height:6px;border-radius:6px;background:#D8F24A;flex:none;max-width:calc(100% - 80px)}' +
  '.gfhs-bar button{margin-left:auto;min-height:30px;padding:0 12px;border-radius:999px;border:1px solid rgba(255,255,255,.5);background:transparent;color:#fff;font-weight:700;font-size:12px;cursor:pointer}' +
  '.gfhs-c{display:grid;gap:14px;align-content:start;min-width:0}.gfhs-h{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}' +
  '.gfhs-h h2{margin:0;font-size:24px;font-weight:800;letter-spacing:-.03em;line-height:1.1}.gfhs-h p{margin:4px 0 0;color:#6F5A66;font-size:14px}' +
  '.gfhs-x{width:40px;height:40px;flex:none;border-radius:50%;border:1px solid #D9CFD4;background:#fff;color:#47132D;font-size:20px;cursor:pointer}' +
  '.gfhs fieldset{border:0;margin:0;padding:0;min-width:0}.gfhs legend,.gfhs-l{display:block;margin:0 0 6px;font-size:12px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:#6F5A66}' +
  '.gfhs-seg{display:grid;grid-template-columns:repeat(var(--n,2),minmax(0,1fr));gap:4px;padding:4px;background:#E9E3DE;border-radius:12px}' +
  '.gfhs-seg label{position:relative;display:grid;place-items:center;min-height:44px;border-radius:9px;cursor:pointer;font-weight:700;font-size:14px;text-align:center;line-height:1.15;padding:4px}' +
  '.gfhs-seg small{display:block;font-weight:500;font-size:11px;color:#6F5A66}.gfhs-seg input{position:absolute;opacity:0;pointer-events:none}' +
  '.gfhs-seg label:has(input:checked){background:#fff;box-shadow:0 1px 3px rgba(28,9,18,.18)}.gfhs-seg label:has(input:focus-visible){outline:2px solid #6336F5}' +
  '.gfhs-seg label.off{opacity:.5;cursor:not-allowed}' +
  '.gfhs-sw{display:flex;flex-wrap:wrap;gap:8px}.gfhs-sw label{position:relative;cursor:pointer}.gfhs-sw input{position:absolute;opacity:0}' +
  '.gfhs-sw span{display:block;width:38px;height:38px;border-radius:50%;border:1px solid rgba(0,0,0,.15);box-shadow:inset 0 0 0 3px #fff}' +
  '.gfhs-sw label:has(input:checked) span{outline:2.5px solid #6336F5;outline-offset:2px}.gfhs-sw label:has(input:focus-visible) span{outline:2.5px dashed #6336F5;outline-offset:2px}' +
  '.gfhs input[type=text]{width:100%;box-sizing:border-box;min-height:44px;padding:0 12px;border:1.5px solid #D9CFD4;border-radius:10px;background:#fff;color:#47132D;font:inherit;font-size:16px}' +
  '.gfhs-a{display:grid;gap:8px}.gfhs-a>div{display:grid;grid-template-columns:1fr 1fr;gap:8px}' +
  '.gfhs-b{min-height:48px;border-radius:999px;border:1.5px solid #D9CFD4;background:#fff;color:#47132D;font:700 15px GHInter,Inter,Arial,sans-serif;cursor:pointer;padding:0 16px}' +
  '.gfhs-b:hover{border-color:#6336F5}.gfhs-b:disabled{opacity:.5;cursor:not-allowed}.gfhs-b.p{background:#47132D;border-color:#47132D;color:#fff}' +
  '.gfhs-s{margin:0;min-height:18px;font-size:13px;line-height:1.45;color:#6F5A66}.gfhs-st{font-size:14px;font-weight:700;color:#6336F5}' +
  /* Lab: tour note and Galeria Lab */
  '.gfhs-note{margin:6px 0 0;font-size:12.5px;line-height:1.45;color:#6F5A66}' +
  '.gfhs-g{display:grid;gap:10px;margin-top:4px;padding:16px;border-radius:14px;background:#fff;border:1px solid #E4DBDF}' +
  '.gfhs-g h3{margin:0;font-size:17px;font-weight:800;letter-spacing:-.02em}.gfhs-g p{margin:0;font-size:13px;line-height:1.45;color:#6F5A66}' +
  '.gfhs-tray{display:flex;flex-wrap:wrap;gap:8px}.gfhs-tray:empty{display:none}.gfhs-tray figure{position:relative;margin:0;width:64px;height:96px;border-radius:8px;overflow:hidden;background:#1F2A6B}' +
  '.gfhs-tray img,.gfhs-tray video{width:100%;height:100%;object-fit:cover;display:block}.gfhs-tray span{position:absolute;left:4px;bottom:4px;font-size:10px;font-weight:700;color:#fff;background:rgba(28,9,18,.7);border-radius:6px;padding:1px 5px}' +
  '.gfhs-tray button{position:absolute;top:3px;right:3px;width:22px;height:22px;border-radius:50%;border:0;background:rgba(28,9,18,.75);color:#fff;font-size:12px;cursor:pointer;line-height:1}' +
  '.gfhs-chk{display:flex;gap:8px;align-items:flex-start;font-size:13px;line-height:1.45}.gfhs-chk input{margin-top:3px;flex:none;accent-color:#6336F5}.gfhs-chk a,.gfhs-mine a{color:#6336F5;font-weight:700}' +
  '.gfhs-mine p{margin:2px 0;font-size:13px}.gfhs-link{border:0;background:none;padding:0;color:#B0204E;text-decoration:underline;cursor:pointer;font:inherit;font-size:12.5px}' +
  '@media (max-width:720px){.gfhs{max-width:100vw;max-height:100dvh;height:100dvh;border-radius:0;margin:0}.gfhs-in{grid-template-columns:minmax(0,1fr);gap:14px;padding:14px;max-height:100dvh}.gfhs-frame{max-width:190px}.gfhs-stage{padding:12px;position:static}}';

const seg = (name, items, cur) => `<div class="gfhs-seg" style="--n:${items.length}">${items.map((it) => `<label class="${it[3] ? 'off' : ''}"><input type="radio" name="gfhs-${name}" value="${it[0]}"${it[0] === cur ? ' checked' : ''}${it[3] ? ' disabled' : ''}>${it[1]}${it[2] ? `<small>${it[2]}</small>` : ''}</label>`).join('')}</div>`;

function build(G) {
  HOST = hostWindow(); const doc = HOST.document;
  if (!doc.getElementById('gflab-share-css')) { const s = doc.createElement('style'); s.id = 'gflab-share-css'; s.textContent = CSS; doc.head.append(s); }
  const st = {format: 'story', style: 'clean', bg: 'auto', output: 'image', move: 'tour', caption: 'Moje boisko.'};
  let shots = null, shotsKey = '', film = null, busy = false, abort = null;
  const tray = []; // {kind:'image'|'video', blob, url}
  const dlg = doc.createElement('dialog'); dlg.className = 'gfhs'; dlg.setAttribute('aria-labelledby', 'gfhs-lab-t');
  dlg.innerHTML = '<div class="gfhs-in"><div class="gfhs-stage"><div class="gfhs-frame"><canvas width="1080" height="1920" aria-label="Podgląd grafiki"></canvas><video muted loop playsinline aria-label="Podgląd filmu" hidden></video><p class="gfhs-wait" data-wait>Przygotowuję ujęcia z modelu 3D…</p><div class="gfhs-bar" data-bar hidden role="progressbar" aria-label="Nagrywanie filmu"><i></i><button type="button" data-abort>Anuluj</button></div></div></div>' +
    '<div class="gfhs-c"><div class="gfhs-h"><div><h2 id="gfhs-lab-t">Udostępnij swoją przestrzeń</h2><p data-sub></p></div><button type="button" class="gfhs-x" data-close aria-label="Zamknij">×</button></div>' +
    '<form data-c onsubmit="return false"></form>' +
    '<div class="gfhs-a"><button type="button" class="gfhs-b p" data-share>Udostępnij</button><div><button type="button" class="gfhs-b" data-dl>Pobierz PNG</button><button type="button" class="gfhs-b" data-copy>Kopiuj link</button></div>' +
    '<p class="gfhs-s" role="status" aria-live="polite" data-status></p></div>' +
    '<section class="gfhs-g" aria-labelledby="gfhs-lab-g"><h3 id="gfhs-lab-g">Galeria Lab</h3><p>Pokaż swoją przestrzeń innym na gamefields.eu. Dodaj do 4 grafik i 1 film — każdy może otworzyć Twój projekt jako punkt wyjścia.</p>' +
    '<button type="button" class="gfhs-b" data-add>+ Dodaj tę grafikę do publikacji</button><div class="gfhs-tray" data-tray></div>' +
    '<div><label class="gfhs-l" for="gfhs-lab-nick">Pseudonim (opcjonalnie)</label><input id="gfhs-lab-nick" type="text" maxlength="24" placeholder="np. Ola z Mokotowa" autocomplete="nickname"></div>' +
    '<label class="gfhs-chk"><input type="checkbox" data-accept><span>Publikuję te materiały w Galerii Lab na gamefields.eu i mam prawa do obrazów użytych w projekcie. <a href="/polityka-prywatnosci/" target="_blank" rel="noopener">Prywatność</a></span></label>' +
    '<label class="gfhs-chk"><input type="checkbox" data-social><span>Gamefields może pokazać projekt w swoich mediach społecznościowych z moim pseudonimem.</span></label>' +
    '<button type="button" class="gfhs-b p" data-publish disabled>Opublikuj w Galerii Lab</button><p class="gfhs-note" data-publish-help role="status" aria-live="polite"></p><div class="gfhs-mine" data-mine></div></section></div></div>';
  doc.body.append(dlg);
  const $ = (s) => dlg.querySelector(s), cv = $('canvas'), video = $('video'), statusEl = $('[data-status]'), progressEl = $('[data-bar]');
  const setStatus = (t) => { statusEl.textContent = t || ''; };
  const plain = (d) => d.pattern === 'jednolita';
  const sub = () => { const d = G.describe(); return [G.sportName, plain(d) ? 'nawierzchnia jednolita' : 'wzór ' + d.pattern, !plain(d) && d.palette && 'paleta ' + d.palette].filter(Boolean).join(' · '); };
  const stateKey = () => JSON.stringify([G.state(), G.camera.position.toArray().map((v) => v.toFixed(1))]);
  function facts() {
    const d = G.describe(), src = plain(d) ? [d.base, BRAND.paper] : (d.colors || []), cols = [...new Set(src.filter(Boolean).map((c) => c.toUpperCase()))].slice(0, 5).sort((a, b) => lum(b) - lum(a));
    return {name: G.sportName, field: G.field, footprint: null, pattern: plain(d) ? 'nawierzchnia jednolita' : `wzór ${d.pattern}${d.palette ? ', paleta ' + d.palette : ''}`,
      palette: cols.length ? cols : [BRAND.paper, BRAND.ink], frame: BRAND.ink, panel: (d.base || cols[1] || BRAND.paper).toUpperCase(), caption: st.caption.trim(), price: null};
  }
  function takeShots() {
    if (shots && shotsKey === stateKey()) return shots;
    const q = phone() ? 1.3 : 1.6, [cw, ch] = MODEL_SLOT.clean.story, [sw, sh] = MODEL_SLOT.street.story;
    shots = {hero: trim(shoot(G, Math.round(cw * q), Math.round(ch * q), makeCamera(G, cw / ch, 'view'))), low: trim(shoot(G, Math.round(sw * q), Math.round(sh * q), makeCamera(G, sw / sh, 'low'))), surface: G.surface()};
    shotsKey = stateKey(); emit('share_image_generated'); return shots;
  }
  const filmKey = () => [stateKey(), st.format, st.style, st.bg, st.caption, st.move].join('|');
  const hasFilm = () => !!(film && film.key === filmKey());
  function swatches() {
    const f = facts(), list = BACKGROUNDS[st.style];
    if (!list.some((b) => b.id === st.bg)) st.bg = list[0].id;
    return list.map((b) => { const style = b.color ? 'background:' + b.color : 'background:conic-gradient(' + f.palette.map((c, i, a) => `${c} ${i / a.length * 100}% ${(i + 1) / a.length * 100}%`).join(',') + ')', label = b.color ? b.label : 'Z kolorów projektu';
      return `<label title="${label}"><input type="radio" name="gfhs-bg" value="${b.id}" aria-label="${label}"${b.id === st.bg ? ' checked' : ''}><span style="${style}"></span></label>`; }).join('');
  }
  function controls() {
    const els = tourElements(G), secs = Math.round(tourSeconds(els.length));
    $('[data-c]').innerHTML =
      '<fieldset><legend>Format</legend>' + seg('format', [['story', 'Stories', '1080 × 1920'], ['post', 'Post', '1080 × 1350']], st.format) + '</fieldset>' +
      '<fieldset><legend>Styl</legend>' + seg('style', [['clean', 'Clean'], ['street', 'Street']], st.style) + '</fieldset>' +
      '<fieldset><legend>Rodzaj</legend>' + seg('output', [['image', 'Grafika', 'PNG'], ['film', 'Film', 'MP4']], st.output) + '</fieldset>' +
      (st.output === 'film' ? '<fieldset><legend>Film</legend>' + seg('move', [['tour', 'Przegląd elementów', `zbliżenia z opisem · ok. ${secs} s`], ['orbit', 'Obrót', `jak w Studio · ${ORBIT_SECONDS} s`]], st.move) +
        (st.move === 'tour' && els.length ? `<p class="gfhs-note">Kamera pokaże z bliska: ${esc(els.map((e) => e.label).join(', '))}.</p>` : '') + '</fieldset>' : '') +
      '<fieldset><legend>Tło</legend><div class="gfhs-sw">' + swatches() + '</div></fieldset>' +
      `<div><label class="gfhs-l" for="gfhs-lab-cap">Podpis (opcjonalnie)</label><input id="gfhs-lab-cap" type="text" maxlength="28" value="${esc(st.caption)}" placeholder="np. Moje boisko."></div>`;
    $('[data-share]').textContent = st.output === 'film' ? (hasFilm() ? 'Udostępnij film' : 'Nagraj i udostępnij') : 'Udostępnij';
    $('[data-dl]').textContent = st.output === 'film' ? (hasFilm() ? 'Pobierz MP4' : 'Nagraj i pobierz') : 'Pobierz PNG';
    $('[data-add]').textContent = st.output === 'film' ? '+ Dodaj film do publikacji' : '+ Dodaj tę grafikę do publikacji';
    updatePublish();
  }
  function render() {
    if (!shots) return;
    compose(cv, {format: st.format, style: st.style, background: st.bg, facts: facts(), images: shots});
    const showFilm = st.output === 'film' && hasFilm();
    cv.hidden = showFilm; video.hidden = !showFilm;
    if (showFilm) { if (video.src !== film.url) video.src = film.url; video.play().catch(() => {}); } else video.pause();
  }
  const name = (ext) => `gamefields-lab-${G.mode}-${st.format}.${ext}`;
  const setBar = (p) => { progressEl.querySelector('i').style.width = (p * 100) + '%'; };
  function lock(on) { dlg.querySelectorAll('[data-share],[data-dl],[data-add],[data-c] input').forEach((x) => { x.disabled = on; }); updatePublish(); }
  async function getFile() {
    if (st.output !== 'film') { takeShots(); render(); const b = await new Promise((ok) => cv.toBlob(ok, 'image/png')); return new File([b], name('png'), {type: 'image/png'}); }
    if (hasFilm()) return new File([film.blob], name(film.ext), {type: film.blob.type});
    busy = true; abort = new AbortController(); progressEl.hidden = false; setBar(0); lock(true); takeShots(); render();
    setStatus(st.move === 'tour' ? 'Nagrywam film: kamera przechodzi po elementach Twojej przestrzeni…' : 'Nagrywam film…'); emit('share_film_start', {format: st.format, style: st.style, move: st.move});
    const fk = filmKey();
    try {
      const r = await makeFilm(G, st, facts(), {onProgress: setBar, signal: abort.signal});
      if (film) URL.revokeObjectURL(film.url);
      film = {blob: r.blob, url: URL.createObjectURL(r.blob), key: fk, ext: r.blob.type.includes('webm') ? 'webm' : 'mp4'};
      emit('share_film_generated', {format: st.format, style: st.style, move: st.move, bytes: r.blob.size});
      busy = false; setStatus(`Film gotowy: ${Math.round(r.seconds)} s, ${film.ext.toUpperCase()}.`); render(); controls();
      return new File([film.blob], name(film.ext), {type: film.blob.type});
    } catch (e) { setStatus(e.name === 'AbortError' ? 'Nagrywanie przerwane.' : e.message); return null; }
    finally { busy = false; progressEl.hidden = true; lock(false); }
  }
  function download(f) { const a = doc.createElement('a'), u = URL.createObjectURL(f); a.href = u; a.download = f.name; doc.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000); }
  function projectLink() {
    const r = receipts()[0]; if (r?.url) return new URL(r.url, location.origin).href;
    const bytes = new TextEncoder().encode(JSON.stringify(G.state())); if (bytes.length > 9000) return HOST.location.href.split('#')[0];
    let raw = ''; for (const b of bytes) raw += String.fromCharCode(b);
    const lab = new URL(location.href); lab.hash = 'projekt=' + btoa(raw).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); return lab.href;
  }
  const copyLink = () => HOST.navigator.clipboard.writeText(projectLink()).then(() => true, () => false);

  /* Galeria Lab */
  function renderTray() {
    $('[data-tray]').innerHTML = tray.map((t, i) => `<figure>${t.kind === 'image' ? `<img src="${t.url}" alt="Grafika ${i + 1}">` : `<video src="${t.url}" muted playsinline></video><span>▶ film</span>`}<button type="button" data-remove="${i}" aria-label="Usuń z publikacji">×</button></figure>`).join('');
    updatePublish();
  }
  function renderMine() { const list = receipts(); $('[data-mine]').innerHTML = list.length ? '<p><b>Twoje publikacje</b></p>' + list.slice(0, 5).map((r) => `<p><a href="${esc(r.url)}" target="_top">${esc(r.title || 'Projekt')}</a> · <button type="button" class="gfhs-link" data-withdraw="${esc(r.id)}">Wycofaj</button></p>`).join('') : ''; }
  function updatePublish() {
    const hasImage = tray.some((t) => t.kind === 'image'), accepted = $('[data-accept]').checked;
    $('[data-publish]').disabled = busy || !hasImage || !accepted;
    $('[data-publish-help]').textContent = busy ? 'Przygotowuję materiały…' : !hasImage ? 'Dodaj grafikę lub film. Do filmu automatycznie dołączymy grafikę podglądową.' : !accepted ? 'Zaznacz zgodę na publikację w Galerii Lab.' : 'Materiały są gotowe do publikacji.';
  }
  async function addCurrent() {
    const f = await getFile(); if (!f) return;
    const kind = f.type.startsWith('video') ? 'video' : 'image';
    if (kind === 'image' && tray.filter((t) => t.kind === 'image').length >= MAX_IMAGES) return setStatus(`Możesz opublikować do ${MAX_IMAGES} grafik.`);
    if (kind === 'video') { const i = tray.findIndex((t) => t.kind === 'video'); if (i >= 0) { URL.revokeObjectURL(tray[i].url); tray.splice(i, 1); } }
    if (kind === 'video' && !tray.some((t) => t.kind === 'image')) {
      // The gallery requires a still for its card and social preview. Reuse the
      // project's current rendered canvas; no second recording or upload occurs here.
      takeShots(); render();
      const cover = await new Promise((resolve) => cv.toBlob(resolve, 'image/png'));
      if (!cover) { setStatus('Nie udało się przygotować grafiki podglądowej. Dodaj grafikę ręcznie.'); return; }
      tray.push({kind: 'image', blob: cover, url: URL.createObjectURL(cover)});
    }
    tray.push({kind, blob: f, url: URL.createObjectURL(f)}); renderTray(); setStatus(kind === 'image' ? 'Dodano grafikę do publikacji.' : 'Dodano film i grafikę podglądową do publikacji.');
  }
  async function publish() {
    const cfg = await fetch(API + 'config').then((r) => r.json()).catch(() => ({maxUpload: 8 * 1048576})), max = cfg.maxUpload || 8 * 1048576;
    const total = tray.reduce((s, t) => s + t.blob.size, 0);
    if (total > max) return setStatus(`Materiały mają ${(total / 1048576).toFixed(1)} MB, a limit to ${(max / 1048576).toFixed(0)} MB. Usuń film albo jedną grafikę.`);
    const fd = new FormData(), s = G.state();
    fd.append('state', JSON.stringify(s)); fd.append('mode', G.mode); if (G.mode === 'panna') fd.append('arena', s.panna?.model || '');
    fd.append('title', st.caption.trim() || G.sportName); fd.append('nickname', $('#gfhs-lab-nick').value.trim()); fd.append('accept', '1'); fd.append('social', $('[data-social]').checked ? '1' : '0'); fd.append('describe', JSON.stringify(G.describe()));
    tray.filter((t) => t.kind === 'image').forEach((t, i) => fd.append('image' + i, t.blob, `lab-${i}.png`));
    const v = tray.find((t) => t.kind === 'video'); if (v) fd.append('video', v.blob, v.blob.type.includes('webm') ? 'lab.webm' : 'lab.mp4');
    busy = true; lock(true); setStatus('Publikuję…');
    try {
      const res = await fetch(API + 'works', {method: 'POST', body: fd, credentials: 'omit'}), data = await res.json().catch(() => ({}));
      if (!res.ok) throw Error(data.message || 'Nie udało się opublikować. Spróbuj ponownie.');
      saveReceipts([{id: data.id, key: data.key, url: data.url, title: data.title, createdAt: data.createdAt}, ...receipts().filter((r) => r.id !== data.id)]);
      tray.splice(0).forEach((t) => URL.revokeObjectURL(t.url)); busy = false; renderTray(); renderMine();
      setStatus('Gotowe — Twoja przestrzeń jest w Galerii Lab.'); statusEl.insertAdjacentHTML('beforeend', ` <a class="gfhs-st" href="${esc(data.url)}" target="_top">Zobacz publikację →</a>`);
      emit('lab_published'); HOST.postMessage({type: 'gf-lab-published', id: data.id}, location.origin);
    } catch (e) { setStatus(e.message); }
    finally { busy = false; lock(false); }
  }
  async function withdraw(id) {
    const r = receipts().find((x) => x.id === id); if (!r || !HOST.confirm('Wycofać tę publikację z Galerii Lab? Grafiki i film zostaną usunięte.')) return;
    const res = await fetch(API + 'works/' + encodeURIComponent(id), {method: 'DELETE', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({key: r.key}), credentials: 'omit'});
    if (res.ok || res.status === 404) { saveReceipts(receipts().filter((x) => x.id !== id)); renderMine(); setStatus('Publikacja wycofana.'); HOST.postMessage({type: 'gf-lab-published', id}, location.origin); }
    else setStatus((await res.json().catch(() => ({}))).message || 'Nie udało się wycofać.');
  }

  $('[data-close]').addEventListener('click', () => { if (!busy) dlg.close(); });
  dlg.addEventListener('cancel', (e) => { if (busy) e.preventDefault(); });
  dlg.addEventListener('close', () => { abort?.abort(); });
  dlg.addEventListener('click', (e) => {
    if (e.target === dlg && !busy) dlg.close();
    const rm = e.target.closest('[data-remove]'); if (rm) { const [x] = tray.splice(Number(rm.dataset.remove), 1); URL.revokeObjectURL(x.url); renderTray(); }
    const wd = e.target.closest('[data-withdraw]'); if (wd) withdraw(wd.dataset.withdraw);
  });
  $('[data-abort]').addEventListener('click', () => abort?.abort());
  $('[data-c]').addEventListener('input', (e) => {
    const t = e.target;
    if (t.name === 'gfhs-format') st.format = t.value; else if (t.name === 'gfhs-style') st.style = t.value; else if (t.name === 'gfhs-output') st.output = t.value; else if (t.name === 'gfhs-move') st.move = t.value; else if (t.name === 'gfhs-bg') st.bg = t.value;
    else if (t.id === 'gfhs-lab-cap') { st.caption = t.value; render(); return; }
    controls(); render();
  });
  $('[data-accept]').addEventListener('change', updatePublish);
  $('[data-dl]').addEventListener('click', async () => { const f = await getFile(); if (!f) return; download(f); emit(st.output === 'film' ? 'share_film_download' : 'share_png_download', {format: st.format, style: st.style}); setStatus('Pobrano ' + f.name + '.'); });
  $('[data-copy]').addEventListener('click', async () => { const ok = await copyLink(); setStatus(ok ? 'Skopiowano link do projektu.' : 'Link: ' + projectLink()); if (ok) emit('share_link_copy'); });
  $('[data-add]').addEventListener('click', addCurrent);
  $('[data-publish]').addEventListener('click', publish);
  $('[data-share]').addEventListener('click', async () => {
    const f = await getFile(); if (!f) return;
    const copied = await copyLink(), link = projectLink(), data = {files: [f], title: G.sportName + ' · Gamefields Lab', text: 'Designed in Gamefields Lab · ' + link};
    const tail = copied ? ' Link jest w schowku: w Instagramie dodaj naklejkę „Link” i wklej.' : '';
    if (HOST.navigator.canShare?.(data)) {
      emit('share_native_open', {output: st.output, format: st.format, style: st.style});
      try { await HOST.navigator.share(data); emit('share_native_done', {output: st.output}); setStatus('Gotowe.' + tail); }
      catch (e) { if (e.name === 'AbortError') setStatus('Udostępnianie anulowane.'); else { download(f); setStatus('Zapisano plik.' + tail); } }
      return;
    }
    download(f); setStatus('Zapisano ' + f.name + '.' + tail);
  });

  return {async open() {
    if (film && film.key !== filmKey()) { URL.revokeObjectURL(film.url); film = null; }
    $('[data-sub]').textContent = sub(); setStatus(''); controls(); renderTray(); renderMine(); dlg.showModal(); emit('share_panel_open');
    const wait = $('[data-wait]'); wait.hidden = !!(shots && shotsKey === stateKey());
    try { if (doc.fonts) await Promise.all(['500', '700', '800', '900'].map((w) => doc.fonts.load(w + ' 40px GHInter'))).catch(() => {}); await new Promise((r) => requestAnimationFrame(r)); takeShots(); wait.hidden = true; render(); }
    catch (e) { console.error(e); wait.textContent = 'Nie udało się przygotować ujęć w tej przeglądarce.'; }
  }};
}

const G = await ready();
let ui = null;
const open = () => { try { (ui ||= build(G)).open(); } catch (e) { console.error(e); alert('Udostępnianie nie działa w tej przeglądarce.'); } };
document.getElementById('lab-media-open')?.addEventListener('click', open);
document.getElementById('lab-media-quick')?.addEventListener('click', open);
if (new URLSearchParams(location.search).get('media') === '1') open();
