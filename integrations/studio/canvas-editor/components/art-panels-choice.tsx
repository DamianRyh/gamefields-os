"use client";
// Art Panels (owner's masterplan 29.11.2026): a Gamefields pattern on the panels of the existing arenas.
// Same pattern engine as the surface (lib/panel-artwork.ts); personalisation is quoted individually.
import type {ArenaDesign,Project} from "@/lib/project";
import {ART_PANEL_MOTIFS,isPro} from "@/lib/panel-artwork";

/** Arenas whose panels carry artwork in the 3D model (public/arenas/*.json, artwork: true). */
export const ART_PANEL_ARENAS=["p1","o1","street15","circle-cage-1","circle-cage-2"];

export function ArtPanelsChoice({project:p,design:d,onChange}:{project:Project;design:ArenaDesign;onChange:(design:ArenaDesign)=>void}){
 if(!p.arenaModel||!ART_PANEL_ARENAS.includes(p.arenaModel))return null;
 const pp=d.panelPattern,syncable=isPro(p.patternFamily);
 const choices:[string,string][]=[["none","Bez wzoru"],["surface","Jak nawierzchnia"],...ART_PANEL_MOTIFS.map(m=>[m.familyId,m.name] as [string,string])];
 return <div className="art-panels-choice" style={{display:"grid",gap:8,margin:"12px 0"}}>
  <div><b>Art Panels · wzór na bandach</b><p style={{margin:"2px 0 0",fontSize:13}}>Wzór Gamefields na panelach areny. Personalizacja do indywidualnej wyceny.</p></div>
  <div role="group" aria-label="Wzór na bandach" style={{display:"flex",flexWrap:"wrap",gap:6}}>{choices.map(([id,name])=>{
   const active=id==="none"?!pp:id==="surface"?pp?.mode==="surface":pp?.mode==="own"&&pp.familyId===id,disabled=id==="surface"&&!syncable;
   return <button key={id} type="button" aria-pressed={active} disabled={disabled} title={disabled?"Wybierz na nawierzchni wzór z kolekcji Gamefields":undefined}
    onClick={()=>onChange({...d,panelPattern:id==="none"?undefined:id==="surface"?{mode:"surface",scale:pp?.scale}:{mode:"own",familyId:id,scale:pp?.scale}})}
    style={{padding:"6px 12px",borderRadius:999,border:"1px solid "+(active?"#6336F5":"#D9CFD4"),background:active?"#6336F5":"#fff",color:active?"#fff":"#47132D",fontWeight:700,fontSize:13,opacity:disabled?.45:1}}>{name}</button>})}</div>
  {pp&&<label style={{display:"flex",gap:8,alignItems:"center",fontSize:13}}>Skala wzoru<input type="range" min={0.5} max={3} step={0.25} value={pp.scale||1} onChange={e=>onChange({...d,panelPattern:{...pp,scale:Number(e.target.value)}})}/></label>}
 </div>;
}
