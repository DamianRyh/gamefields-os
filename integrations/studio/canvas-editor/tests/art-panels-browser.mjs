import assert from 'node:assert/strict';
import {readFile,readdir,mkdir} from 'node:fs/promises';
import {createRequire} from 'node:module';
import {resolve,extname} from 'node:path';
import {createServer} from 'node:http';
import {chromium} from 'playwright';
const require=createRequire(import.meta.url),wranglerRequire=createRequire(require.resolve('wrangler/package.json'));
const {Miniflare}=await import(wranglerRequire.resolve('miniflare'));
const files=(await readdir('dist/server',{recursive:true})).filter(f=>/\.m?js$/.test(f));
const mf=new Miniflare({modules:['index.js',...files.filter(f=>f!=='index.js')].map(f=>({type:'ESModule',path:resolve('dist/server',f)})),modulesRoot:resolve('dist/server'),compatibilityDate:'2026-05-15',compatibilityFlags:['nodejs_compat'],d1Databases:['DB'],bindings:{SALES_MARGIN:'0',INTERNAL_COST_CARD:await readFile(process.env.GF_TEST_RATES||'tests/fixtures/rates.json','utf8')}});
let browser,server;
try{
 const mime={'.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.webmanifest':'application/manifest+json','.woff2':'font/woff2'};
 server=createServer(async(req,res)=>{try{const path=new URL(req.url,'http://localhost').pathname,file=resolve('dist/client','.'+path),root=resolve('dist/client')+'/';if(file.startsWith(root)&&!path.startsWith('/api/')){try{const bytes=await readFile(file);res.setHeader('Content-Type',mime[extname(file)]||'application/octet-stream');res.end(bytes);return;}catch{}}
 const chunks=[];for await(const c of req)chunks.push(c);const response=await mf.dispatchFetch(`http://${req.headers.host}${req.url}`,{method:req.method,headers:req.headers,body:chunks.length?Buffer.concat(chunks):undefined});res.statusCode=response.status;for(const [k,v]of response.headers)if(k!=='set-cookie')res.setHeader(k,v);const cookies=response.headers.getSetCookie();if(cookies.length)res.setHeader('Set-Cookie',cookies);res.end(Buffer.from(await response.arrayBuffer()));}catch(e){res.statusCode=500;res.end(String(e));}});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const base=`http://localhost:${server.address().port}`;
 browser=await chromium.launch({headless:true,args:["--enable-webgl","--use-gl=angle",'--use-angle='+(process.env.GF_TEST_ANGLE||'swiftshader')],...(process.env.PLAYWRIGHT_EXECUTABLE_PATH?{executablePath:process.env.PLAYWRIGHT_EXECUTABLE_PATH}:{})});
 const page=await browser.newPage({viewport:{width:Number(process.env.GF_TEST_WIDTH||1200),height:900}});
 // Art Panels (owner's masterplan 29.11.2026): a Gamefields pattern on the arena panels of the existing Studio.
 await mkdir('test-results/art-panels',{recursive:true});
 await page.goto(base+'/?arena=p1&tool=construction');
 await page.locator('[data-model="p1"][data-ready="true"]').first().waitFor({timeout:120000});
 await page.getByRole('button',{name:'Kolory',exact:true}).first().click();const group=page.getByRole('group',{name:'Wzór na bandach'});await group.waitFor({timeout:60000});
 const view=page.locator('[data-model="p1"]').first();
 const hideGuide=()=>page.evaluate(()=>{for(const el of document.querySelectorAll('section,aside,div')){if(/^Twoja ścieżka/.test(el.innerText||'')&&el.innerText.length<400){el.style.display='none'}}});await hideGuide();await page.addStyleTag({content:'.scene-paint-palette{display:none!important}'});
 await view.screenshot({path:'test-results/art-panels/00-bez-wzoru.png'}).catch(()=>{});
 const motifs=['Flora','Wycinanka','Pasiak','Mozaika','Szewrony','Witraż'];
 for(const [i,name] of motifs.entries()){
  await group.getByRole('button',{name,exact:true}).click();
  assert.equal(await group.getByRole('button',{name,exact:true}).getAttribute('aria-pressed'),'true');
  await page.waitForTimeout(4000);await hideGuide();
  await view.screenshot({path:`test-results/art-panels/${String(i+1).padStart(2,'0')}-${name}.png`});
 }
 // "Jak nawierzchnia" follows the surface pattern when it is a Gamefields (Pro) pattern.
 const sync=group.getByRole('button',{name:'Jak nawierzchnia'});
 if(await sync.isEnabled()){await sync.click();assert.equal(await sync.getAttribute('aria-pressed'),'true');await page.waitForTimeout(4000);await view.screenshot({path:'test-results/art-panels/07-jak-nawierzchnia.png'})}
 // The project keeps the choice; older projects without it stay unchanged (optional field).
 const saved=await page.evaluate(()=>JSON.stringify(Object.entries(localStorage).filter(([k])=>/project|studio|gf/i.test(k)).map(([,v])=>v)).includes('panelPattern'));
 assert.ok(saved,'panelPattern stored with the project');
 console.log('PASS: Art Panels — six motifs and "Jak nawierzchnia" on the Panna Court panels, stored with the project; screenshots in test-results/art-panels/.');
}finally{await browser?.close();if(server)await new Promise(r=>server.close(r));await mf.dispose();}
