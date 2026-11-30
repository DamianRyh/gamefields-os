// Gamefields Lab uses the Studio's pattern engine bundled as public/gamefields-lab/vendor/gf-patterns.js.
// Fails when lib/court-art-pro.mjs changes and the bundle was not rebuilt:
//   esbuild <entry exporting PRO_PALETTES, renderPro from lib/court-art-pro.mjs> --bundle --minify --format=esm
import assert from 'node:assert/strict';
const lib=await import('../lib/court-art-pro.mjs'),lab=await import('../public/gamefields-lab/vendor/gf-patterns.js');
assert.deepEqual(lab.PRO_PALETTES,lib.PRO_PALETTES);
for(const f of ['pro-p-wycinanka','pro-m-flora','pro-p-pasiak','pro-p-mozaika','pro-k-chevron','pro-p-witraz'])for(const p of lib.PRO_PALETTES)for(const v of [1,3,6])
 assert.equal(lab.renderPro(f,v,400,p.colors,{uid:'t'}),lib.renderPro(f,v,400,p.colors,{uid:'t'}),`${f} ${v} ${p.id}`);
console.log('PASS: Gamefields Lab pattern bundle equals the Studio engine (6 motifs × all palettes).');
