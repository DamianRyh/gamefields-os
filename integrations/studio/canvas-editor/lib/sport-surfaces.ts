import {ACRYLIC_MATERIAL,PAINTED_MATERIAL} from './surface-finish.ts';
import {nextProjectName} from './studio-ux.mjs';
import equipmentManifest from './sport-equipment-manifest.json' with {type:'json'};
import {requiredSportEquipment} from './primary-sports.ts';
import {getSportProfile} from './sport-profiles.ts';
import catalog from '../public/sport-surfaces/catalog.json' with {type:'json'};
import manifest from '../public/sport-surfaces/manifest.json' with {type:'json'};
import type {Project} from './project';
export const surfaceIds=['street-football-3x3','basketball-3x3','basketball-full','tennis','padel','volleyball','pickleball','futsal','teqball','multisport'] as const;
export type SurfaceModel=typeof surfaceIds[number];
export type SportSurface={id:string;name:string;sport:string;fieldLength:number;fieldWidth:number;length:number;width:number;fieldOffsetY?:number;base:string;zone:string;material:string;compatibleConstructions:string[];dimensionNote:string;sources:string[]};
export const sportSurfaces:SportSurface[]=catalog.items;
export const sportSurface=(id?:string)=>sportSurfaces.find(s=>s.id===id);
/** Sport courts start on acrylic Hard Court, as on the sport pages of gamefields.eu (owner 29.11.2026); the catalogue's
 * painted "Akryl sportowy" stays available as a cheaper option in the surface picker. Padel keeps its turf. */
export function sportSurfaceDefaultFinish(material:string){return material===PAINTED_MATERIAL?ACRYLIC_MATERIAL:material;}
export function selectSurface(p:Project,id:SurfaceModel):Partial<Project>{const s=sportSurface(id)!;return {matProduct:undefined,name:nextProjectName(p.name,sportSurface(p.surfaceModel)?.name||getSportProfile(p.sport,p.arenaModel).label,s.name),surfaceModel:id,arenaModel:undefined,arenaDesign:undefined,modular:undefined,lines:true,sport:s.sport,length:s.length,width:s.width,courtShape:'rectangle',diameter:undefined,surface:sportSurfaceDefaultFinish(s.material),base:s.base,zone:s.zone};}
export function surfaceGeometry(id:SurfaceModel){const s=sportSurface(id)!,m=manifest.models.find(m=>m.id===id)!;return {area:s.length*s.width,source:'Niezależny model nawierzchni Blender · 20 cm',surfaceBounds:{x:s.length,z:s.width,y:.2},constructionBounds:{x:0,z:0,y:0},sourceRevision:m.files.json,sourceFiles:[{path:`public/sport-surfaces/${id}.json`,sha256:m.files.json},...requiredSportEquipment({surfaceModel:id}).map(item=>({path:`public/sport-equipment/${item.asset}.json`,sha256:equipmentManifest.assets[item.asset].sha256}))],clearance:null,modulePitch:null};}
