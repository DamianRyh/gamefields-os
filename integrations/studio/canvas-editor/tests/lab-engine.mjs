// Gamefields Lab uses the Studio's pattern engine bundled as public/gamefields-lab/vendor/gf-patterns.js.
// Fails when lib/court-art-pro.mjs changes and the bundle was not rebuilt:
//   esbuild <entry exporting PRO_PALETTES, renderPro from lib/court-art-pro.mjs> --bundle --minify --format=esm
import assert from 'node:assert/strict';
const lib=await import('../lib/court-art-pro.mjs'),lab=await import('../public/gamefields-lab/vendor/gf-patterns.js');
assert.deepEqual(lab.PRO_PALETTES,lib.PRO_PALETTES);
for(const f of ['pro-p-wycinanka','pro-m-flora','pro-p-pasiak','pro-p-mozaika','pro-k-chevron','pro-p-witraz'])for(const p of lib.PRO_PALETTES)for(const v of [1,3,6])
 assert.equal(lab.renderPro(f,v,400,p.colors,{uid:'t'}),lib.renderPro(f,v,400,p.colors,{uid:'t'}),`${f} ${v} ${p.id}`);
console.log('PASS: Gamefields Lab pattern bundle equals the Studio engine (6 motifs × all palettes).');
// The Lab's sport data and court lines follow the Studio catalogue and the sport pages' lines.
import {execFileSync} from 'node:child_process';
execFileSync('node',['scripts/build-lab-data.mjs','--check'],{stdio:'inherit'});
const arr=JSON.parse((await import('node:fs')).readFileSync('public/gamefields-lab/aranzacje.json','utf8')),sports=JSON.parse((await import('node:fs')).readFileSync('public/gamefields-lab/sports.json','utf8'));
for(const [id,list] of Object.entries(arr)){if(id.startsWith('_'))continue;assert.ok(sports[id],'aranzacje.json: unknown sport '+id);for(const a of list){assert.ok(a.name,'arrangement without a name in '+id);if(a.familyId)assert.ok(lib.PRO_FAMILIES.some(f=>f.id===a.familyId),`${id}: unknown pattern ${a.familyId}`);if(a.palette&&!['wild','sunset','forest'].includes(a.palette))assert.ok(lib.PRO_PALETTES.some(p=>p.id===a.palette),`${id}: unknown palette ${a.palette}`)}}
console.log('PASS: aranzacje.json — every sport, pattern and palette exists.');
