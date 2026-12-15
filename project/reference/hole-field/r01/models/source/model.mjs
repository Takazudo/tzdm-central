import * as T from 'three';
import {rackPositions,patches,wireColors} from './data.mjs';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const tau=Math.PI*2;
export const palette={
 edge:['#25292e',.38,.37],laminate:['#867147',.38,.46],rim:['#424549',.54,.52],
 metal:['#ccd1d2',.84,.27],nickel:['#909698',.86,.34],chrome:['#e3e5e2',.94,.2],
 gold:['#edbd65',.69,.31],dark:['#1a1c1f',.3,.38],black:['#0a0b10',.04,.76],hole:['#030307',0,1],
 input:['#2c3034',.66,.31],out:['#dc3229',.37,.32],outTop:['#fe4833',.31,.32],
 milky:['#f3efe1',.07,.37],knob:['#282c31',.12,.46],cap:['#454950',.39,.38],pale:['#e7e2d2',.11,.34],marker:['#ffecbd',.06,.29],
 panel:['#ffffff',.15,.56],amber:['#ffb51d',.16,.29,0.55],warn:['#ed4937',.12,.24,.23],stage:['#ffda77',.07,.25,.7],
 pcb:['#13524c',.25,.38],pcbTrace:['#22625c',.28,.35],pcbEdge:['#b7a879',.28,.54],ic:['#30343b',.11,.52],ceramic:['#bba180',.13,.55],
 rail:['#5e6366',.73,.4],railDark:['#34383b',.47,.46],shell:['#3f4244',.52,.35],wood:['#856149',.02,.63]
};
for(let i=0;i<4;i++)palette['cable'+i]=[wireColors[i],.06,.43];
export function mat(name,texture){
 const [color,metalness,roughness,glow]=palette[name];
 let args={color,roughness,metalness};
 if(name==='panel')args.map=texture;
 if(glow){args.emissive=color;args.emissiveIntensity=glow}
 const m=new T.MeshStandardMaterial(args);m.name=name;return m
}
function factory(root,texture=null){
 const store=new Map();
 function add(group,kind,g,x=0,y=0,z=0){
   g.translate(x,y,z);
   let key=group+'|'+kind;
   if(!store.has(key))store.set(key,[]);
   if(!g.index){let num=g.attributes.position.count;g.setIndex(Array.from({length:num},(_,i)=>i))}
   if(kind!=='panel')g.deleteAttribute('uv');
   store.get(key).push(g)
 }
 const box=(group,kind,w,h,t,x,y,z,ang=0)=>{const geo=new T.BoxGeometry(w,h,t);if(ang)geo.rotateZ(ang);add(group,kind,geo,x,y,z)};
 function disc(group,kind,x,y,z0,z1,rb,rt=rb,n=32){
 const geo=new T.CylinderGeometry(rt,rb,z1-z0,n,1,false);geo.rotateX(Math.PI/2);add(group,kind,geo,x,y,(z0+z1)*.5)
 }
 function lathe(group,kind,x,y,profile,n=36){
   const geom=new T.LatheGeometry(profile.map(p=>new T.Vector2(...p)),n);
   geom.rotateX(Math.PI/2);add(group,kind,geom,x,y,0);
 }
 function rib(group,kind,x,y,z0,z1,r0,r1,n=28,depth=.24,rot=0){
   const pos=[],idx=[];
   for(let i=0;i<n*4;i++){
    let ang=rot+tau*(i/4)/n,co=Math.cos(ang),si=Math.sin(ang),k=i%4<2?0:depth;
    pos.push((r0-k)*co,(r0-k)*si,z0,(r1-k)*co,(r1-k)*si,z1);
    let a=2*i,b=(a+2)%(8*n);idx.push(a,b,b+1,a,b+1,a+1)
   }
   const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setIndex(idx);geo.computeVertexNormals();add(group,kind,geo,x,y)
 }
 function finish(){
 const groups={};for(let [key,geos] of store){
   const [g,name]=key.split('|');
   if(!groups[g]){groups[g]=new T.Group();groups[g].name=g;root.add(groups[g])}
   const merged=geos.length===1?geos[0]:mergeGeometries(geos,false);
   if(geos.length>1)geos.forEach(a=>a.dispose());
   const mesh=new T.Mesh(merged,mat(name,texture));mesh.name=g+'_'+name;mesh.castShadow=name!=='panel';mesh.receiveShadow=true;
   groups[g].add(mesh)
 } return root}
 return {add,box,disc,lathe,rib,finish}
}
export function build(d,texture){
 const root=new T.Group();root.name=d.key;root.userData={module:d.m.id,hp:d.hp,units:d.u};
 const {box,disc,lathe,rib,add,finish}=factory(root,texture),{w,h,m}=d,face='Panel',hardware='Hardware',board='PCBA';
 const coords=p=>[p.x-w/2,h/2-p.y];
 box(face,'edge',w-.12,h-.12,2,0,0,-1.02);
 box(face,'laminate',w-.08,h-.08,.36,0,0,-1.85);
 box(face,'rim',w,h,.14,0,0,-.11);
 add(face,'panel',new T.PlaneGeometry(w-.08,h-.08),0,0,.001);
 for(let p of d.screws){
 const [x,y]=coords(p);
 disc(hardware,'dark',x,y,0,.25,2.41);
 lathe(hardware,'nickel',x,y,[[2.27,.2],[2.29,.4],[2.24,.78],[2.06,1.02],[1.73,1.15],[.8,1.15]],28);
 disc(hardware,'hole',x,y,1.13,1.17,1.01,1.01,6)
 }
 for(let l of d.lights){
   const [x,y]=coords(l);
   disc(hardware,l.kind==='clip'?'warn':l.kind==='stage'?'stage':'amber',x,y,.015,.22,.80,.70,20);
   disc(hardware,'milky',x-.15,y+.14,.215,.232,.25,.25,12)
 }
 for(let p of d.parts){
 const [x,y]=coords(p),r=p.r;
 if(p.kind==='jack'){
   let isout=p.dir==='out',k=isout?'out':'input',t=isout?'outTop':'rim';
   disc(hardware,'black',x,y,.01,.36,4.16);
   disc(hardware,k,x,y,.28,.55,4.05,4.27,6);
   disc(hardware,k,x,y,.55,2.14,4.27,4.27,6);
   disc(hardware,t,x,y,2.14,2.42,4.27,3.99,6);
   disc(hardware,k,x,y,2.42,2.61,3.63,3.51);
   disc(hardware,'dark',x,y,2.61,2.74,3.02);
   lathe(hardware,'chrome',x,y,[[2.9,2.65],[2.9,3.22],[2.82,3.41],[2.6,3.5],[2.13,3.5],[1.94,3.39],[1.86,3.26],[1.86,2.7]]);
   disc(hardware,'hole',x,y,2.71,2.76,1.98);
   box(board,'dark',9,10.2,9.85,x,y,-7.075);
   disc(board,'nickel',x,y,-2.2,-1.25,3.08);
   for(let j of [-1,1])disc(board,'metal',x+j*3.25,y-2.9,-13.68,-13.16,.57,.6,10)
 }else if(p.kind==='pot'||p.kind==='octave'){
   const tall=p.kind==='octave',z=tall?12.4:r>7.25?11.8:10.25;
   const hero=['FREQ','FOLD','RISE','FALL','TUNE','LEVEL','SUM GAIN','SLEW','ATTEN ±'].includes(p.label);
   const top=tall?'gold':hero?'pale':'cap',marker=tall||hero?'dark':'marker';
   const angle=(p.i*1.141+m.index*1.92)%3.45-1.725;
   disc(hardware,'metal',x,y,0,.91,3.23);
   disc(hardware,'black',x,y,.91,2.27,r-.45,r);
   disc(hardware,'knob',x,y,2.27,2.96,r,r*.929);
   disc(hardware,'black',x,y,2.96,z-1.2,r*.913-.31,r*.849-.31);
   rib(hardware,'knob',x,y,2.97,z-1.14,r*.94,r*.873,r>7?34:26,.35,angle);
   disc(hardware,'knob',x,y,z-1.16,z-.70,r*.866,r*.8);
   disc(hardware,top,x,y,z-.686,z-.22,r*.784,r*.756);
   disc(hardware,top,x,y,z-.22,z,r*.756,r*.713);
   const xx=-Math.sin(angle),yy=Math.cos(angle);
   box(hardware,marker,r*.14,r*.576,.055,x+xx*r*.405,y+yy*r*.405,z+.023,angle);
   box(hardware,'marker',r*.152,r*.16,.31,x+xx*r*.806,y+yy*r*.806,z-.84,angle);
   box(board,tall?'dark':'pcb',tall?15.5:10,tall?14:10,7.8,x,y,-8.1);
   disc(board,'nickel',x,y,-4.3,-1.6,4.1);
   for(let j of [-1,0,1])disc(board,'metal',x+2.54*j,y-3.9,-13.67,-13.17,.55,.56,10)
 }else if(p.kind==='switch'){
   disc(hardware,'metal',x,y,0,.51,3.86);
   disc(hardware,'nickel',x,y,.51,2.32,3.86,3.86,6);
   disc(hardware,'chrome',x,y,2.32,2.58,3.86,3.57,6);
   disc(hardware,'dark',x,y,2.58,2.87,2.86);
   disc(hardware,'metal',x,y,2.87,3.27,2.46,2.21);
   disc(hardware,'black',x,y,3.27,3.39,1.75);
   const a=p.label==='SYNC'?0:(p.i%2?.36:-.36);
   const geo=new T.CylinderGeometry(1.22,.88,8.55,20);geo.rotateX(Math.PI/2);geo.translate(0,0,4.2);geo.rotateX(a);
   add(hardware,'chrome',geo,x,y,3.3);
   const cap=new T.SphereGeometry(1.22,20,10);cap.scale(1,1,.52);cap.rotateX(a);
   add(hardware,'metal',cap,x,y-Math.sin(a)*8.48,3.3+Math.cos(a)*8.48);
   box(board,'out',6.9,11.23,8.6,x,y,-7.7);
   disc(board,'nickel',x,y,-3.6,-1.5,2.72);
 }else{
   disc(hardware,'black',x,y,0,1,4.13);
   disc(hardware,'metal',x,y,1,1.55,4.1,3.84);
   disc(hardware,'dark',x,y,1.55,1.89,3.63);
   disc(hardware,'out',x,y,1.89,4.31,3.17);
   disc(hardware,'outTop',x,y,4.31,4.75,3.16,2.87);
   disc(board,'black',x,y,-8.1,-1.6,2.57);
   box(board,'nickel',7,7,4.3,x,y,-9.85)
 }
 }
 // A single board in the panel plane. All markings and component bodies on the back are schematic placeholders.
 const bw=w-3.4,bh=h-13;
 box(board,'pcbEdge',bw,bh,1.15,0,0,-12.6);
 for(let z of [-12.02,-13.18])box(board,'pcb',bw+.04,bh+.04,.06,0,0,z);
 const sx=d.u===1?bw/2-8:0,sy=d.u===1?0:-bh/2+8;
 box(board,'milky',11.9,6.6,5.75,sx,sy,-16.075);
 box(board,'ceramic',10.6,5.14,.05,sx,sy,-18.96);
 box(board,'black',9.7,4.68,.05,sx,sy,-19.01);
 box(board,'milky',5,1.1,.34,sx,sy+3.5,-19.03);
 for(let j=0;j<4;j++){
   box(board,'gold',.54,.55,.12,sx+(j-1.5)*2.35,sy,-19.09);
   box(board,'metal',1.02,1.95,.22,sx+(j-1.5)*2.35,sy+3.94,-13.3)
 }
 const nx=Math.floor(bw/12),ny=Math.floor(bh/13);
 const pins=d.parts.flatMap(p=>{let [x,y]=coords(p);return p.kind==='jack'?[-3.25,3.25].map(dx=>[x+dx,y-2.9]):p.kind==='pot'||p.kind==='octave'?[-2.54,0,2.54].map(dx=>[x+dx,y-3.9]):[]});
 for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){
  let x=(i-(nx-1)/2)*((bw-1)/nx),y=(j-(ny-1)/2)*((bh-1)/ny);
  if(Math.abs(x-sx)<11&&Math.abs(y-sy)<12)continue;
  if((i+j)%2===0&&!pins.some(([a,b])=>Math.abs(a-x)<4&&Math.abs(b-y)<3.52)){
    box(board,'ic',4.6,5.26,1.49,x,y,-14.05);
    for(let v of [-1,1])for(let k=0;k<4;k++)box(board,'nickel',1.18,.49,.55,x+v*2.77,y+(k-1.5)*1.27,-13.48);
    disc(board,'rim',x+1.22,y-1.63,-14.84,-14.8,.43,.43,9)
  }else{
    for(let f of [-1,1])for(let k=0;k<4;k++){
      const a=x+f*2.25,b=y+(k-1.5)*2.32;
      if(pins.some(([l,r])=>Math.abs(l-a)<2.05&&Math.abs(r-b)<1.41))continue;
      box(board,'metal',2.65,1.09,.41,a,b,-13.44);
      box(board,(i+k+j)%3===0?'ceramic':'ic',1.6,1.07,.64,a,b,-13.57)
    }
  }
  for(let v of [-1,1])box(board,'pcbTrace',.23,8.7,.04,x+v*4.64,y,-13.23)
 }
 for(let i=0;i<Math.floor((bw-2)/3.05);i++)for(let v of [-1,1]){
  let x=-bw/2+2+i*3.05,y=v*(bh*.5-1.4);
  disc(board,'gold',x,y,-13.26,-13.19,.36,.36,10);
  disc(board,'black',x,y,-13.28,-13.26,.19,.19,8);
 }
 return finish()
}
export function assembly(textureFn,patch=-1){
const root=new T.Group();root.name='7U-40HP';const {box,disc,add,finish}=factory(root);
const mount='Rack',tab={};
const fullH=306.25;
box(mount,'dark',206,fullH+2,2.6,0,0,-29);
for(let x of [-105.6,105.6]){
box(mount,'shell',7.93,fullH+12,31,x,0,-14.8);
box(mount,'rail',1.05,fullH+12,.72,x-Math.sign(x)*2.5,0,.85);
}
for(let y of [-156.1,156.1]){
box(mount,'railDark',203.4,5.9,30.5,0,y,-14.8);
box(mount,'rail',203.4,1.1,.98,0,y-Math.sign(y)*1.62,.48)
}
for(let y of [111.075,-22.225]){
box(mount,'railDark',203.3,4.82,8,0,y,-4.2);
box(mount,'rail',203.3,1.5,.9,0,y,-.35)
}
for(let {d,x,y} of rackPositions()){
 let g=build(d,textureFn(d));g.position.set(x,y,0);root.add(g);tab[d.m.id]={};
 for(let p of d.parts.filter(p=>p.kind==='jack'))tab[d.m.id][p.label]=[x+p.x-d.w/2,y+d.h/2-p.y]
}
if(patch>=0)for(let [i,[a,b,c,e]] of patches[patch].wires.entries()){
 const [x,y]=tab[a][b],[X,Y]=tab[c][e],g='Patch',color='cable'+i;
 for(let [vx,vy] of [[x,y],[X,Y]]){
   disc(g,'dark',vx,vy,3.25,6.4,3.63,3.63,16);
   disc(g,color,vx,vy,6.4,19.2,3.68,3.25,24);
   disc(g,color,vx,vy,19.2,24.5,3.2,1.88,20);
   for(let t=0;t<3;t++)disc(g,'dark',vx,vy,7.25+t*1.57,7.55+t*1.57,3.68,3.68,18);
 }
 const sag=27+i*5,z=42+7*i;
 let pts=[[x,y,24],[x,y-2,33],[x*.78+X*.22,y-(sag*.7),z],[(x+X)/2,Math.min(y,Y)-sag,z+9],[X*.84+x*.16,Y-sag*.55,z],[X,Y-2,33],[X,Y,24]];
 const path=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p)));
 add(g,color,new T.TubeGeometry(path,100,1.65,12,false))
}
return finish()
}
