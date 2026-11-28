#!/usr/bin/env node
/* Painting data for the pattern pages (28.11.2026). Usage: node measure.mjs
   For each of the 52 curated presets of the Studio's pattern library (pattern-library-pro.ts: Wzory polskie, Murale,
   Kompozytor, Masters) it renders the pattern with the Studio engine (court-art-pro.mjs) for a 15 × 10 m court,
   measures it in Chromium with the Studio's paint plan (paint-plan.mjs: measureSvg), builds the painter's plan
   (buildPlan: layers in painting order, m², coats, litres with reserve, masking tape on new edges only) and the step
   drawings (layerSvg). Output: plans.json for build.py. Same numbers as the Studio's "Plan malowania". */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const HERE = path.dirname(new URL(import.meta.url).pathname);
const ENG = path.resolve(HERE, '../../../studio/surface-pro-2026-11');
const { PRO_PALETTES, PRO_FAMILIES, renderPro, courtLines, recommendLineColor } = await import(path.join(ENG, 'court-art-pro.mjs'));
const { buildPlan, layerSvg, gridSvg } = await import(path.join(ENG, 'paint-plan.mjs'));
const lib = fs.readFileSync(path.resolve(HERE, '../../../studio/canvas-editor/lib/pattern-library-pro.ts'), 'utf8');
const grab = (n) => { const a = lib.indexOf('export const ' + n); const s = lib.indexOf('=[', a) + 1; return JSON.parse(lib.slice(s, lib.indexOf('\n];', s) + 2)); };
const COLS = [['polskie', 'Wzory polskie', 'polishSignaturePresets'], ['murale', 'Murale', 'muralSignaturePresets'],
  ['kompozytor', 'Kompozytor', 'composerSignaturePresets'], ['masters', 'Masters', 'mastersSignaturePresets']];
const PAL = Object.fromEntries(PRO_PALETTES.map((p) => [p.id, p]));
const FAM = Object.fromEntries(PRO_FAMILIES.map((f) => [f.id, f]));
const slim = (s) => s.replace(/(\d+\.\d)\d+/g, '$1');
const H = 400; // 600 × 400 = 15 × 10 m

const items = [];
for (const [cid, cname, v] of COLS) for (const p of grab(v)) {
  const colors = PAL[p.paletteId].colors;
  const art = slim(renderPro(p.familyId, p.variant, H, colors, { uid: 'w' + items.length }));
  items.push({ collection: cid, collectionName: cname, ...p, paletteName: PAL[p.paletteId].name, colors, family: FAM[p.familyId] || {}, art,
    lines: courtLines(H, recommendLineColor(colors)), lineColor: recommendLineColor(colors) });
}

const pp = fs.readFileSync(path.join(ENG, 'paint-plan.mjs'), 'utf8').replace(/^export /gm, '');
const { chromium } = require('playwright');
const b = await chromium.launch();
const page = await b.newPage();
await page.setContent('<!doctype html><html><body><script>' + pp + '\nwindow.measureSvg = measureSvg;</script></body></html>');
for (const it of items) {
  const m = await page.evaluate(([svg, h]) => window.measureSvg('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 ' + h + '">' + svg + '</svg>', h, 2), [it.art, H]);
  it.plan = buildPlan(m, { length: 15, width: 10 });
  it.steps = it.plan.layers.map((_, k) => layerSvg(it.art, it.plan, k + 1));
  process.stdout.write('.');
}
await b.close();
const grid = gridSvg(H, 15, 10, { color: '#1C0912', halo: '#FFFFFF' });
fs.writeFileSync(path.join(HERE, 'plans.json'), JSON.stringify({ court: { length: 15, width: 10, h: H }, grid, items }));
console.log('\n' + items.length + ' patterns');
