import type {ArenaDesign,PanelPattern} from './project';
import type {Mesh} from '../components/renderer';
import {renderPro} from './court-art-pro.mjs';
import {getPatternFamily,projectPatternColors} from './pattern-library';

/** Art Panels (owner's masterplan, 29.11.2026): the six motifs offered first on arena panels. */
export const ART_PANEL_MOTIFS:{familyId:string;variant:number;name:string}[]=[
 {familyId:'pro-m-flora',variant:6,name:'Flora'},{familyId:'pro-p-wycinanka',variant:3,name:'Wycinanka'},{familyId:'pro-p-pasiak',variant:1,name:'Pasiak'},
 {familyId:'pro-p-mozaika',variant:3,name:'Mozaika'},{familyId:'pro-k-chevron',variant:1,name:'Szewrony'},{familyId:'pro-p-witraz',variant:2,name:'Witraż'}];

export type ResolvedPanelPattern={familyId:string;variant:number;colors:string[];scale:number;name:string};
type PatternSource={patternFamily?:string;patternVariant?:number;patternPalette?:string;patternColors?:string[];zone?:string;base?:string;arenaDesign?:ArenaDesign};

export const isPro=(id?:string)=>{if(!id)return false;try{return getPatternFamily(id).renderer==='pro'}catch{return false}};
/** The pattern drawn on the panels: the project's surface pattern ("surface", only Court Art Pro families) or an own motif. */
export function resolvePanelPattern(p:PatternSource):ResolvedPanelPattern|null{
 const pp:PanelPattern|undefined=p.arenaDesign?.panelPattern;if(!pp)return null;
 const colors=pp.colors?.length===5?pp.colors:projectPatternColors(p),scale=pp.scale||1;
 if(pp.mode==='surface'){if(!isPro(p.patternFamily))return null;return {familyId:p.patternFamily!,variant:p.patternVariant||1,colors:projectPatternColors(p),scale,name:getPatternFamily(p.patternFamily!).name}}
 const motif=ART_PANEL_MOTIFS.find(m=>m.familyId===pp.familyId)||ART_PANEL_MOTIFS[0];
 return {familyId:motif.familyId,variant:pp.variant||motif.variant,colors,scale,name:motif.name};
}
/** Arena design with the panel pattern resolved against the project (what the 3D preview draws). */
export function panelDesign(p:PatternSource&{arenaDesign?:ArenaDesign},fallback:ArenaDesign):ArenaDesign&{resolvedPattern?:ResolvedPanelPattern|null}{
 const d=p.arenaDesign||fallback;return d.panelPattern?{...d,resolvedPattern:resolvePanelPattern(p)}:d;
}

type Metrics={width:number;start:number;radius:number;height:number};
const metrics=new WeakMap<Mesh['v'],Metrics>();
function measure(m:Mesh):Metrics{
 let x=metrics.get(m.v);if(x)return x;
 const angles=m.v.map(p=>Math.atan2(p[0],p[2])),center=Math.atan2(angles.reduce((s,a)=>s+Math.sin(a),0),angles.reduce((s,a)=>s+Math.cos(a),0)),unwrapped=angles.map(a=>center+(a-center+Math.PI)%(Math.PI*2)-Math.PI),height=Math.max(...m.v.map(p=>p[1]))-Math.min(...m.v.map(p=>p[1])),radius=Math.max(...m.v.map(p=>Math.hypot(p[0],p[2]))),aspect=radius*(Math.max(...unwrapped)-Math.min(...unwrapped))/height;
 x={width:Math.max(64,Math.min(2048,Math.round(768*aspect))),start:Math.min(...unwrapped),radius,height};metrics.set(m.v,x);return x;
}
const tiles=new Map<string,Promise<HTMLImageElement>>();
function patternTile(pat:ResolvedPanelPattern):Promise<HTMLImageElement>{
 const key=JSON.stringify([pat.familyId,pat.variant,pat.colors]);let t=tiles.get(key);
 if(!t){t=new Promise((ok,no)=>{const img=new Image();img.onload=()=>ok(img);img.onerror=no;
  img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="900" height="600" viewBox="0 0 600 400">${renderPro(pat.familyId,pat.variant,400,pat.colors,{uid:'ap'})}</svg>`)});tiles.set(key,t);void t.catch(()=>tiles.delete(key))}
 return t;
}

/** One instance belongs to one render generation; GPU textures remain per mesh. */
export function createPanelArtwork(){
 const cache=new Map<string,Promise<string>>();
 return (design:ArenaDesign&{resolvedPattern?:ResolvedPanelPattern|null},m:Mesh):Promise<string>=>{
  const {width,start,radius,height}=measure(m),pat=design.resolvedPattern||null;
  const key=JSON.stringify(['panel-artwork-v2',width,768,design.panelColor,design.text,design.src,pat&&[pat.familyId,pat.variant,pat.colors,pat.scale],pat?start:0]);
  const existing=cache.get(key);if(existing)return existing;
  const promise=(async()=>{const c=document.createElement('canvas');c.width=width;c.height=768;const ctx=c.getContext('2d')!;ctx.fillStyle=design.panelColor;ctx.fillRect(0,0,c.width,c.height);
   if(pat){
    // Art Panels: one continuous band of the pattern around the arena. Tile height = panel height × scale; the x offset
    // is the panel's position along the arena's circumference, so neighbouring panels continue the same drawing.
    const img=await patternTile(pat),th=768*pat.scale,tw=th*1.5,offset=((start+Math.PI)*radius/height*768)%tw;
    for(let x=-offset;x<c.width;x+=tw)for(let y=(768-th)/2-Math.ceil((768-th)/2/th)*th;y<768;y+=th)ctx.drawImage(img,x,y,tw,th);
   }
   if(design.src){const img=new Image();await new Promise<void>((ok,no)=>{img.onload=()=>ok();img.onerror=no;img.src=design.src!});const scale=Math.min(c.width*.8/img.width,c.height*.5/img.height);ctx.drawImage(img,(c.width-img.width*scale)/2,(c.height-img.height*scale)/2,img.width*scale,img.height*scale)}if(design.text){ctx.fillStyle='white';ctx.textAlign='center';ctx.textBaseline='middle';ctx.font=`bold ${Math.min(100,c.width*.15)}px Arial`;ctx.fillText(design.text,c.width/2,c.height*(design.src?.78:.5),c.width*.88)}return c.toDataURL('image/png')})();
  cache.set(key,promise);void promise.catch(()=>{if(cache.get(key)===promise)cache.delete(key)});return promise;
 };
}
