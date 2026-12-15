import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {build,assembly} from './model.mjs';
import {models,byId,layout,rackPositions,patches,wireColors} from './data.mjs';
import shots from './gen/shots.json' with {type:'json'};
import silk from './gen/silk.json' with {type:'json'};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],pad=x=>String(x).padStart(2,'0');
const article=$('#info'),target=$('#target'),stills=$('#stills'),fmt=$('#format'),guide=$('#guide');
const names=['Oscillator','Filter + dry VCA','Wavefolder','Envelope','S&H + slew','Noise','Five-input mixer','Mixer + VCA','Atten. + offset','Buffered mult','A/B switch'];
const url='https://github.com/Takazudo/zudo-osc-hole-field/blob/d999b9294e7f78d4cff384ba3511597bba7894d7/';
let sel=-1,units=0,patch=-1,view='hero',zoom=1,px=0,py=0,ox=0,oy=0,items=[],tray=[],scale=1,live=false,renderer,scene,camera,env,moving=false,raf=0;
const webgl=(()=>{try{const c=document.createElement('canvas'),gl=c.getContext('webgl2');if(!gl)return false;gl.getExtension('WEBGL_lose_context')?.loseContext();return true}catch{return false}})();
let canOrbit=webgl;
const allRack=rackPositions();
const vecFor=(v,rack=false)=>({front:[0,0,1],hero:rack?[.16,.19,1]:[.31,.34,1],edge:[1,.016,.023],back:[.34,.34,-1],explode:[1.54,.36,1]})[v];

function vectorAngles(v){return [Math.atan2(v[0],v[2]),Math.atan2(v[1],Math.hypot(v[0],v[2]))]}
function sourceLinks(m){return '<a target="_blank" rel="noopener" href="'+url+'doc/src/content/docs/architecture/osc-'+m.doc+'.mdx">Design notes ↗</a> &nbsp; · &nbsp; <a target="_blank" rel="noopener" href="'+url+'design/spec/modules/'+m.source+'.py">Circuit source ↗</a>'}
function stats(rows){return '<div class="specs">'+rows.map(([x,t])=>'<div><b>'+x+'</b><small>'+t+'</small></div>').join('')+'</div>'}
function note(a,b){return '<section class="note"><h3>'+a+'</h3><p>'+b+'</p></section>'}
function showInfo(){
let m=models[sel];let content='';
if(!m){
content='<div class="tag">01 &nbsp;/&nbsp; Mixed rack</div><h1>One of each</h1><p>Eleven circuits from the 33-module instrument, arranged in three 40HP rows. The top strip puts the multiple, offset and A/B switch within reach.</p>';
content+=stats([[3,'1U modules'],[8,'3U modules'],[40,'HP / row']]);
content+='<section class="note"><h3>Patch examples</h3>'+patches.map((p,i)=>'<button class="patch '+(patch===i?'on':'')+'" data-patch="'+i+'" aria-pressed="'+(patch===i)+'"><span>0'+(i+1)+'</span>'+p.title+'<b>'+(i===patch?'×':'＋')+'</b></button>').join('')+'<div id="patchInfo">';
if(patch>=0){
 let p=patches[patch];
 content+='<div class="legs">'+p.wires.map(([a,b,c,d],i)=>'<div><i style="background:'+wireColors[i]+'"></i><span>'+byId[a].code+' '+b+' → '+byId[c].code+' '+d+'</span></div>').join('')+'</div><p>'+p.desc+'</p><div class="tiny" style="margin-top:8px">Cable routing illustration · no audio</div>'
}else content+='<p>Choose a patch to see the cable paths, then select a module to compare both formats.</p>';
content+='</div></section>';
if(patch===-1)content+='<section class="note"><h3>First boards to try</h3><div class="steps">'+[['MULT',1,'Buffered multiple'],['AO',1,'Attenuverter + offset'],['FOLD',3,'Wavefolder']].map(([id,u,t])=>'<button data-open="'+id+'" data-in="'+u+'">'+t+' <span>'+u+'U ↗</span></button>').join('')+'</div></section>';
content+='<div class="foot">Layout study only. Eleven powered modules exceed the eight outlets on one Zudo Bus r4.</div>'
}else{
content='<div class="kicker"><span class="tag">Family '+pad(m.index)+' &nbsp;/&nbsp; '+m.code+'</span><span id="next"><button class="round" data-skip="-1" aria-label="Previous module">←</button><button class="round" data-skip="1" aria-label="Next module">→</button></span></div><h1>'+m.title+'</h1><p>'+m.about+'</p>';
content+=stats([[m.ports.length,'Jacks'],[m.controls.length,'Controls'],[m.leds,'LEDs']]);
content+=note('Panel layout',m.why);
content+=note('First bench check',m.check);
content+='<section class="note"><h3>From the original instrument</h3><div class="mono">'+m.instances.join(' · ')+'</div><p>'+m.instances.length+' instance'+(m.instances.length===1?'':'s')+' in the frozen design</p><div style="font-size:12px;margin-top:9px">'+sourceLinks(m)+'</div></section>';
content+='<div class="foot"><button data-guide="1" class="detail">Single-board depth study ↗</button></div>'
}
article.innerHTML=content;article.scrollTop=0;
$('#rack').classList.toggle('sel',sel<0);$('#rack').setAttribute('aria-pressed',sel<0);
$$('.row').forEach((b,i)=>{b.classList.toggle('sel',i===sel);b.setAttribute('aria-pressed',i===sel)});
$('#choose').value=sel;fmt.hidden=sel<0;$('#count').hidden=sel>=0;
$('#size').textContent=sel<0?'7U × 40HP':units?units+'U · '+m['h'+units]+'HP   /   '+(m['h'+units]*5.08-.3).toFixed(1)+' × '+(units===1?'39.65':'128.5')+' mm':'1U · '+m.h1+'HP   /   3U · '+m.h3+'HP';
$('#count').innerHTML=patch<0?'11 MODULES':'PATCH <b>0'+(patch+1)+'</b><span>/</span>02';
$$('[data-fmt]').forEach(b=>{b.classList.toggle('on',+b.dataset.fmt===units);b.setAttribute('aria-pressed',+b.dataset.fmt===units)});
$$('[data-view]').forEach(b=>{b.hidden=sel<0&&!['hero','front'].includes(b.dataset.view)});
}
function hint(){
 const text=sel<0?'Select a module':view==='explode'?'Hardware · panel · PCBA':view==='edge'?'Cable and plug excluded':!units&&view==='front'?'Same scale':'';
 $('#hint').textContent=[text,canOrbit?'Drag to rotate':'Drag to pan','Scroll to zoom'].filter(Boolean).join('  ·  ')
}
function clearLive(){
 live=false;moving=false;
 if(renderer)renderer.domElement.hidden=true;
 for(let group of tray){
  group.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.map?.dispose();o.material.dispose()}});scene.remove(group)
 }
 tray=[]
}
function texture(d){
 const tex=new T.TextureLoader().load(silk[d.key],schedule);
 tex.anisotropy=4;tex.colorSpace=T.SRGBColorSpace;return tex
}
function init3D(){
 if(renderer)return;
 renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power'});
 renderer.setPixelRatio(Math.min(2,window.devicePixelRatio||1));renderer.setClearColor(0,0);
 renderer.domElement.hidden=true;target.appendChild(renderer.domElement);
 scene=new T.Scene();camera=new T.OrthographicCamera(-1,1,1,-1,1,3000);camera.position.set(0,0,1250);
 const pm=new T.PMREMGenerator(renderer),room=new RoomEnvironment();env=pm.fromScene(room,.032);
 scene.environment=env.texture;scene.environmentIntensity=.67;room.dispose();pm.dispose();
 const hemi=new T.HemisphereLight(0xfffdf5,0xe3e8fa,.83);scene.add(hemi);
 for(let [color,v,x,y,z] of [[0xfff6df,1.42,-5,8,10],[0xeaf3ff,.64,5,2,5],[0xfff5ea,1.22,3,2,-4]]){let l=new T.DirectionalLight(color,v);l.position.set(x,y,z);scene.add(l)}
 renderer.domElement.addEventListener('webglcontextlost',()=>{canOrbit=false;reset(view)})
}
function beginOrbit(){
 if(live)return true;if(!canOrbit)return false;
 try{
 init3D();
 if(!tray.length)for(let it of items){
  const g=sel<0?assembly(texture,patch):build(it.d,texture(it.d));
  if(view==='explode'){g.getObjectByName('Hardware').position.z=14;g.getObjectByName('PCBA').position.z=-16}
  scene.add(g);tray.push(g)
 }
 live=true;return true
 }catch(err){console.warn('Using the rendered views',err);canOrbit=false;clearLive();hint();return false}
}
function makeItems(){
 const m=models[sel];let parts=m?(units?[units]:[1,3]).map(n=>layout(m,n)):[null];
 return parts.map(d=>{
 const key=d?d.key:'7U-40HP'+(patch<0?'':'-P'+(patch+1));
 const which=d?({hero:'hero',front:'front',edge:'side',back:'rear',explode:'explode'})[view]:view==='hero'?'deck':'front';
 const [iw,ih,data]=shots[key+'-'+which];
 const img=new Image();img.src=data;img.alt=d?m.title+' '+d.u+'U '+d.hp+'HP, '+view+' view':'7U 40HP rack, '+(patch>=0?patches[patch].title:'unpatched');
 stills.appendChild(img);
 const w=d?d.w:219.2,h=d?d.h:318.25;
 const [az,el]=vectorAngles(vecFor(view,!d));
 const depth=!d?(patch<0?42:85):view==='explode'?59:30;
 const horizontal=(w*Math.abs(Math.cos(az))+Math.abs(Math.sin(az))*depth);
 const vertical=h*Math.cos(el)+Math.sin(el)*(Math.abs(Math.sin(az))*w+Math.abs(Math.cos(az))*depth);
 let mh=Math.min(vertical,horizontal*ih/iw);
 if(view==='front'||view==='edge')mh=h;
 if(!d)mh=h*(view==='front'?1:1.006);
 return {img,d,h:mh,w:mh*iw/ih,baseH:h,baseW:w}
 })
}
function schedule(){if(!raf)raf=requestAnimationFrame(draw)}
function draw(){
 raf=0;if(!items.length)return;
 const ww=target.clientWidth,hh=target.clientHeight;
 if(ww<10||hh<10)return;
 const gap=items.length>1?15:0;
 const boxes=items.map((it,i)=>{
   if(!live)return {w:it.w,h:it.h,cx:0,cy:0};
   const g=tray[i];
   g.rotation.set(oy,-ox,0,'XYZ');
   if(!g.userData.bound){g.rotation.set(0,0,0);g.userData.bound=new T.Box3().setFromObject(g);g.rotation.set(oy,-ox,0,'XYZ')}
   const bound=g.userData.bound.clone().applyMatrix4(new T.Matrix4().makeRotationFromEuler(g.rotation));
   return {w:bound.max.x-bound.min.x,h:bound.max.y-bound.min.y,cx:(bound.max.x+bound.min.x)*.5,cy:(bound.max.y+bound.min.y)*.5}
 });
 const rh=boxes.reduce((n,x)=>n+x.h,0)+gap,rw=Math.max(...boxes.map(x=>x.w));
 scale=Math.min((ww-Math.min(70,ww*.11))/rw,(hh-Math.min(40,hh*.075))/rh)*zoom;
 let y=-rh/2;
 for(let [i,it] of items.entries()){
  let bb=boxes[i];it.x=ww*.5+px-bb.cx*scale;it.y=(y+bb.h*.5+bb.cy)*scale+hh*.5+py;y+=bb.h+gap;
  const w=it.w*scale,h=it.h*scale;
  Object.assign(it.img.style,{width:w+'px',height:h+'px',left:it.x-w/2+'px',top:it.y-h/2+'px'})
 }
 stills.hidden=live;
 if(renderer)renderer.domElement.hidden=!live;
 if(live){
 const c=renderer.domElement;if(c.clientWidth!==ww||c.clientHeight!==hh||Math.abs(c.width-ww*renderer.getPixelRatio())>1||Math.abs(c.height-hh*renderer.getPixelRatio())>1)renderer.setSize(ww,hh,false);
 camera.left=-ww/(2*scale);camera.right=-camera.left;camera.top=hh/(2*scale);camera.bottom=-camera.top;camera.updateProjectionMatrix();
 tray.forEach((g,i)=>{
   g.rotation.set(oy,-ox,0,'XYZ');g.position.set((items[i].x-ww*.5)/scale,-(items[i].y-hh*.5)/scale,0)
 });
 renderer.render(scene,camera)
 }
 $$('[data-view]').forEach(b=>{b.classList.toggle('on',!live&&b.dataset.view===view);b.setAttribute('aria-pressed',!live&&b.dataset.view===view)})
}
function reset(v){
 clearLive();view=v;[ox,oy]=vectorAngles(vecFor(v,sel<0));
 zoom=1;px=0;py=0;stills.replaceChildren();items=makeItems();hint();schedule()
}
function select(index,format=units){
 sel=index;units=format;patch=-1;showInfo();reset(sel<0?'hero':units===0?'front':'hero');
 if(sel>=0){const list=$('aside'),el=$$('.row')[sel];if(el.offsetTop+el.offsetHeight-list.scrollTop>list.offsetHeight+list.offsetTop)list.scrollTop=el.offsetTop+el.offsetHeight-list.offsetHeight-list.offsetTop+9;else if(el.offsetTop-list.scrollTop<list.offsetTop)list.scrollTop=0}
}
function showGuide(){guide.showModal();guide.scrollTop=0}
function jump(step){select(((sel+1+step+12)%12)-1)}
function changeZoom(by,x=0,y=0){
 if(!by){px=py=0;zoom=1;schedule();return}
 let newZoom=Math.max(.52,Math.min(5.5,zoom*by));px=x+(px-x)*newZoom/zoom;py=y+(py-y)*newZoom/zoom;zoom=newZoom;schedule()
}
function hit(x,y){
 if(sel>=0)return;
 let mx=(x-items[0].x)/scale,my=(items[0].y-y)/scale;
 let mod;
 if(live){
 let r=new T.Raycaster();r.setFromCamera({x:x/target.clientWidth*2-1,y:-y/target.clientHeight*2+1},camera);
 const hits=r.intersectObjects(tray,true);
 for(let hit of hits){let p=hit.object;while(p&&!p.userData?.module)p=p.parent;if(p){mod=p.userData.module;break}}
 }else{
 let a=mx/Math.cos(ox),b=(my+a*Math.sin(ox)*Math.sin(oy))/Math.cos(oy);
 mod=allRack.find(({d,x,y})=>Math.abs(a-x)<d.w/2+.15&&Math.abs(b-y)<d.h/2+.5)?.d.m.id
 }
 if(mod)select(models.findIndex(m=>m.id===mod),0)
}
const points=new Map();let drag=null,pinch=0;
target.addEventListener('pointerdown',e=>{
 if(e.pointerType==='mouse'&&e.button!==0&&e.button!==2)return;
 target.setPointerCapture(e.pointerId);points.set(e.pointerId,[e.clientX,e.clientY]);
 if(points.size===1){drag={x:e.clientX,y:e.clientY,pan:e.button===2||e.shiftKey,moved:false};target.classList.add('grab')}
 else{const [a,b]=[...points.values()];pinch=Math.hypot(a[0]-b[0],a[1]-b[1]);drag.moved=true}
});
target.addEventListener('pointermove',e=>{
 if(!points.has(e.pointerId)||!drag)return;
 let [x,y]=points.get(e.pointerId);points.set(e.pointerId,[e.clientX,e.clientY]);
 if(points.size>=2){const [a,b]=[...points.values()];let dist=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pinch>2)changeZoom(dist/pinch);pinch=dist;return}
 if(!drag.moved&&Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<4)return;
 drag.moved=true;
 if(!drag.pan&&beginOrbit()){ox-=(e.clientX-x)*.012;oy=Math.max(-1.52,Math.min(1.52,oy+(e.clientY-y)*.012))}
 else{px+=e.clientX-x;py+=e.clientY-y}schedule()
});
function endDrag(e){
 if(!points.has(e.pointerId))return;
 points.delete(e.pointerId);if(points.size>0)return;
 if(drag&&!drag.moved&&!drag.pan&&e.type==='pointerup'){let r=target.getBoundingClientRect();hit(e.clientX-r.left,e.clientY-r.top)}
 drag=null;target.classList.remove('grab')
}
for(let ev of ['pointerup','pointercancel','lostpointercapture'])target.addEventListener(ev,endDrag);
target.addEventListener('contextmenu',e=>e.preventDefault());
target.addEventListener('wheel',e=>{e.preventDefault();let r=target.getBoundingClientRect();changeZoom(Math.exp(-Math.max(-120,Math.min(120,e.deltaY))*.00245),e.clientX-r.left-r.width/2,e.clientY-r.top-r.height/2)},{passive:false});
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return;
 const a=b.dataset;
 if(b.id==='rack'||b.id==='home')select(-1,0);
 if(a.idx!==undefined)select(+a.idx);
 if(a.fmt!==undefined)select(sel,+a.fmt);
 if(a.patch!==undefined){patch=patch===+a.patch?-1:+a.patch;const top=article.scrollTop;showInfo();article.scrollTop=top;reset('hero')}
 if(a.skip)jump(+a.skip);
 if(a.open)select(models.findIndex(m=>m.id===a.open),+a.in);
 if(a.view)reset(a.view);
 if(a.zoom)changeZoom(a.zoom==='0'?0:Math.pow(1.28,+a.zoom));
 if(a.guide||b.id==='notes')showGuide();if(b.classList.contains('close'))guide.close()
});
guide.onclick=e=>{if(e.target===guide){let r=guide.getBoundingClientRect();if(e.clientX<r.left||e.clientY<r.top||e.clientX>r.right||e.clientY>r.bottom)guide.close()}};
window.addEventListener('keydown',e=>{
 if(guide.open||e.target.tagName==='SELECT'||e.ctrlKey||e.metaKey||e.altKey)return;
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){jump(e.key==='ArrowRight'?1:-1);e.preventDefault()}
 if(e.key==='Escape')select(-1,0);
 if(e.key==='0')reset(view);
 if(e.key==='+'||e.key==='=')changeZoom(1.25);if(e.key==='-')changeZoom(.8);
 if((e.key==='1'||e.key==='3')&&sel>=0)select(sel,+e.key);
 if(e.key.toLowerCase()==='b'&&sel>=0)select(sel,0)
});
$('#families').innerHTML=models.map((m,i)=>'<button class="row" data-idx="'+i+'" aria-label="'+m.title+', 3U '+m.h3+' HP or 1U '+m.h1+' HP"><span>'+pad(i+1)+'</span><span>'+names[i]+'</span><span>'+m.h3+'</span><span>'+m.h1+'</span></button>').join('');
$('#choose').innerHTML='<option value="-1">Full rack · 7U × 40HP</option>'+models.map((m,i)=>'<option value="'+i+'">'+pad(i+1)+'  '+m.title+'</option>').join('');
$('#choose').onchange=e=>select(+e.target.value);$('#exploded').src=shots['FOLD-3U-explode'][2];
$$('dialog a').forEach(a=>{a.target='_blank';a.rel='noopener noreferrer'});
new ResizeObserver(schedule).observe(target);
select(-1,0)

