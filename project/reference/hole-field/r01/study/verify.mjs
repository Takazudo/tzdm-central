import {JSDOM,VirtualConsole} from 'jsdom';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {models,layouts,rackPositions,byId,patches} from './data.mjs';
let bugs=[];const v=new VirtualConsole();v.on('jsdomError',e=>{console.log('error',e.message);bugs.push(e.message)});
const dom=new JSDOM(readFileSync('../outputs/hole-field-3d.html','utf8'),{virtualConsole:v,pretendToBeVisual:true,runScripts:'dangerously',beforeParse(w){w.ResizeObserver=class{observe(){}};w.HTMLCanvasElement.prototype.getContext=()=>null;w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;w.structuredClone=structuredClone;w.HTMLDialogElement.prototype.showModal=function(){this.open=true};w.HTMLDialogElement.prototype.close=function(){this.open=false}}});
const $=s=>dom.window.document.querySelector(s);
const all=s=>[...dom.window.document.querySelectorAll(s)];
assert.equal(all('.row').length,11);
let count=0;
for(let m of models){
 $('[data-idx="'+(m.index-1)+'"]').click();
 assert.equal($('h1').textContent,m.title);
 for(let u of [0,1,3]){
  $('[data-fmt="'+u+'"]').click();
  for(let b of all('[data-view]')){
   b.click();const imgs=all('#stills img');assert.equal(imgs.length,u===0?2:1);assert(imgs.every(im=>im.src.startsWith("data:image/webp;base64,UklG"))); count+=1
  }
 }
}
$('#home').click();for(let i of [1,0]){$('[data-patch="'+i+'"]').click();assert.equal(all('.legs div').length,4);$('[data-view="front"]').click();assert.equal(all('#stills img').length,1)}
$('#notes').click();assert.equal($('#guide').open,true);$('.close').click();assert.equal($('#guide').open,false);
assert.deepEqual(models.reduce((a,m)=>a.map((t,i)=>t+m.instances.length*[1,m.ports.length,m.controls.length,m.leds][i]),[0,0,0,0]),[33,180,144,114]);
assert.equal(new Set(rackPositions().map(p=>p.d.m.id)).size,11);
for(let d of layouts){
  for(let [i,p] of d.parts.entries()){
  assert.ok(p.x-p.r>=0&&p.x+p.r<=d.w&&p.y-p.r>=0&&p.y+p.r<=d.h,d.key);
  for(let q of d.parts.slice(i+1))assert.ok(Math.hypot(q.x-p.x,q.y-p.y)>p.r+q.r,d.key+' '+p.label+' '+q.label)
 }
}
for(let p of patches)for(let [a,b,c,d] of p.wires){assert(byId[a].ports.find(x=>x.label===b&&x.dir==='out'));assert(byId[c].ports.find(x=>x.label===d&&x.dir==='in'))}
assert.deepEqual(bugs,[]);console.log(count,'format × preset selections and both patch paths passed. 33 original instances matched. No overlapping face circles.');dom.window.close()

