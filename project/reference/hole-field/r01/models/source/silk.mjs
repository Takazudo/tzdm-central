import {GlobalFonts,createCanvas} from '@napi-rs/canvas';
import {layouts,short} from './data.mjs';
import fs from 'node:fs';
for(let n of ['silk','mono','head','bold'])GlobalFonts.registerFromPath('gen/'+n+'.ttf','z'+n);
const gold='#ebc979',white='#fffdf5',dim='#afbabf',bg='#171c21',amber='#f4c25b';
export function silk(d,scale=13){
const {w,h,hp,u,m,parts,divider,lights,screws}=d,id=m.id,wide=u===1;
const c=createCanvas(Math.round(w*scale),Math.round(h*scale)),g=c.getContext('2d');
g.scale(c.width/w,c.height/h);
g.fillStyle=bg;g.fillRect(0,0,w,h);
function line(x,y,X,Y,col=gold,s=.23){g.strokeStyle=col;g.lineWidth=s;g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);g.stroke()}
function ring(x,y,r,col,s,a=0,b=6.283){g.lineWidth=s;g.strokeStyle=col;g.beginPath();g.arc(x,y,r,a,b);g.stroke()}
function circle(x,y,r,col){g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fill()}
function label(t,x,y,h,col=white,font='silk',max=999,align='center'){g.save();g.font=h+'px z'+font;g.fillStyle=col;g.textAlign=align;g.textBaseline='alphabetic';const ms=g.measureText("H");g.fillText(t,x,y+ms.actualBoundingBoxAscent/2,max);g.restore()}
function stroke(coords,col=gold,t=.32){g.lineWidth=t;g.strokeStyle=col;g.beginPath();coords.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()}
function waveform(x,y,l,a,type=id){
g.save();g.translate(x,y);g.lineCap='round';g.lineJoin='round';
let points=[];
for(let i=0;i<=110;i++){
 const t=i/110,ang=t*Math.PI*2;
 let f=Math.sin(ang);
 if(type==='FOLD')f=Math.asin(Math.sin(f*4.7))*.62;
 if(type==='AR')f=2*(t<.27?1-t/.27:(t-.27)/.73)-1;
 if(type==='VCF')f=1.5/(1+Math.exp((t-.66)*13))-.8+.48*Math.exp(-((t-.53)**2)/.005);
 if(type==='NOISE')f=Math.sin(i*5427.395)*Math.cos(i*.23);
 if(type==='SH')f=[.5,-1,.15,-.55,.8][Math.min(4,Math.floor(t*5))];
 if(type==='AO')f=(.5-(t*2%1))*1.6;
 if(type==='SWITCH')f=t<.5?-.7:.7;
 if(type==='MIX5'||type==='MIX4')f=Math.sin(ang*2)*.6+Math.sin(ang*5)*.35;
 points.push([l*(t-.5),-a*f])
}
if(type==='MULT'){for(let i of [-1,0,1])stroke([[-l*.5,0],[-l*.15,0],[l*.2,i*a],[l*.5,i*a]],gold,.34)}
else stroke(points,gold,.34);
g.restore()
}
function shadow(x,y,r,spread=.68){
let grad=g.createRadialGradient(x+.32,y+.69,r*.6,x+.43,y+.65,r+spread*2);
grad.addColorStop(0,'rgba(0,0,0,.95)');grad.addColorStop(.45,'rgba(0,0,0,.65)');grad.addColorStop(1,'rgba(0,0,0,0)');circle(x+.43,y+.65,r+spread*2,grad)
}
for(let i of [-1,1])for(let j of [-1,1]){
const x=i<0?1.05:w-1.05,y=j<0?1.05:h-1.05;
line(x,y,x-i*2.55,y,gold,.26);line(x,y,x,y-j*3.5,gold,.26)
}
for(let p of screws){ring(p.x,p.y,2.6,'#ab976c',.18);shadow(p.x,p.y,2.1)}
if(!wide){
let head=id==='AR'?'ENV':m.code;
let size=hp>=8?5.55:hp===6?4.7:4.15;
const y=hp===4?10.05:8.37;
label(head,w*.5,y,size,white,'head',w-3.8);
let offset={MIX5:7.2,MIX4:7.2,FOLD:6.45,OSC:5.1,VCF:5.35,AR:5.45}[id]||6.6;
if(hp>=8){
waveform(w/2-offset-5.9,y,8,1.4);waveform(w/2+offset+5.9,y,8,1.4);
line(2.4,13,w-2.4,13,'#5c605e',.2)
}
if(hp>=6){
label('Z U D O',w/2,h-4.55,2.65,gold,'head',w-15.1);
if(hp>=8)for(let j of [-1,1])line(w/2+j*6.3,h-4.6,w/2+j*(w/2-11.65),h-4.6,'#9e8a5c',.21)
}else waveform(w/2,116.9,10,1.77);
if(divider){
line(2.1,divider,w-2.1,divider,gold,.27);for(let x of [2.1,w-2.1])line(x,divider-1.4,x,divider+1.4,gold,.35);
if(hp>=8){
g.fillStyle=bg;g.fillRect(w/2-2.2,divider-.95,4.4,1.9);
for(let dx of [-1.1,0,1.1])line(w/2+dx-.4,divider+.72,w/2+dx+.4,divider-.72,gold,.33)
}
}
if(id==='NOISE'||id==='MULT'){
for(let i=0;i<3;i++){
let y=36.8+i*25.5;
line(2.9,y+1.2,w-2.9,y+1.2,'#555550',.18)
}
if(id==='NOISE')for(let i=0;i<4;i++){
let color=['#f9f8e9','#ed9ca8','#78b0e4','#bc8653'][i];
for(let s of [-1,1])for(let t=0;t<5;t++){
let x=w/2+s*(7.1+t*.95);let k=1.6+[-0,.23,-.28,.33][i]*(2-t);
line(x,23.5+i*25.5+k,x,23.5+i*25.5-k,color,.5)}
}
}
}else{
const y=4.8;label(m.code,w/2,y,4.45,white,'head');let span=m.code==='NOISE'?6.9:6.2;
for(let s of [-1,1]){let z=w/2+s*(span+5.9);waveform(z,y,8.4,1.12);if(w>68)line(w/2+s*(span+12),y,w/2+s*(w/2-13),y,'#8e7d56',.22)}
label('Z U D O',w/2,h-3.8,2.65,gold,'head');for(let j of [-1,1])line(w/2+j*6.5,h-3.8,w/2+j*(w/2-12.2),h-3.8,'#7f714f',.21);
if(divider){line(divider,9,divider,h-8.4,gold,.25);for(let y of [9,h-8.4])line(divider-.8,y,divider+.8,y,gold,.28)}
}
for(let p of parts){
let {x,y,r,kind}=p,txt=short[p.label]||p.label;
if(kind==='jack'){
 shadow(x,y,4.2);
 ring(x,y,4.66,p.dir==='in'?'#b4b6b3':'#dfbd75',.23);
 let ly=y+(wide?8.9:6.95);
 if(id==='NOISE'||id==='MULT')ly=y+(wide?8.9:7.9);
 let tw=wide?11.55:hp>=8?12.4:16.2;
 const size=wide?3.13:(hp>=8?3.05:3.26);
 if(p.dir==='out'){
 g.font=size+'px zhead';
 let bw=Math.min(tw,g.measureText(txt).width+2);
 g.fillStyle='#edece2';g.beginPath();g.roundRect(x-bw/2,ly-1.73,bw,3.46,.52);g.fill();
 label(txt,x,ly,size,bg,'head',tw-1.2)
 }else label(txt,x,ly,size,white,'silk',tw);
}else if(kind==='pot'||kind==='octave'){
 shadow(x,y,r,1.2);
 const count=kind==='octave'?5:10;
 for(let j=0;j<=count;j++){
 const a=Math.PI*(.72+1.56*j/count),q=r+1.87+((j%5===0||kind==='octave')?.33:0);
 let c=j%5===0||kind==='octave'?gold:'#b9bcb9';
 line(x+(r+.68)*Math.cos(a),y+(r+.68)*Math.sin(a),x+q*Math.cos(a),y+q*Math.sin(a),c,j%5===0?.39:.22);
 }
 if(r>7.2)ring(x,y,r+.74,'#656662',.18,.72*Math.PI,2.28*Math.PI);
 let ty=y+(wide?9.66:r+3.1);
 label(txt,x,ty,wide?3.24:3.28,white,'head',wide?14.0:16.8);
}else if(kind==='switch'){
 shadow(x,y,3.82);
 ring(x,y,4.19,'#aa996e',.2);
 let variants={'RANGE':'VCO / LFO','SYNC':'S / OFF / H','MODE':'ASR / AR / LOOP','SHAPE':'LIN / CUR','STAGE':'RISE / FALL','A / B':'A / B'}[txt];
 label(variants,x,y-6.98,wide?2.32:2.36,gold,'silk',wide?14:13.35);
 label(txt==='A / B'?'SELECT':txt,x,y+(wide?9.3:7.1),3.18,white,'head',13.65)
}else{
 shadow(x,y,r);
 ring(x,y,r+.56,gold,.24);
 label(txt,x,y+(wide?9.34:7.4),3.09,white,'head',13.7)
}
}
for(let p of lights){circle(p.x,p.y,1.2,'#101317');ring(p.x,p.y,1.07,p.kind==='clip'?'#fa7764':'#93835f',.13);circle(p.x,p.y,.84,p.kind==='clip'?'#cd4536':amber)}
return c
}
if(process.argv[1].endsWith('silk.mjs')){
for(let d of layouts){
const c=silk(d,Math.min(14,3000/d.w));fs.writeFileSync('gen/'+d.key+'.png',c.toBuffer('image/png'));
fs.writeFileSync('gen/'+d.key+'.webp',c.toBuffer('image/webp',94))
}}
