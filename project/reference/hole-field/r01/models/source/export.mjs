import {build,assembly,palette} from './model.mjs';
import {layouts,models} from './data.mjs';
import {Vector3} from 'three';
import fs from 'node:fs';
for (const name of ['glb','checks'])fs.mkdirSync(name,{recursive:true});
const align4=n=>(n+3)&~3,header=(...x)=>Buffer.from(new Uint32Array(x).buffer);
function toGLB(scene,file) {
 let bin=[],len=0,g={asset:{version:'2.0',generator:'Takazudo Modular / Hole Field • layout study 01',extras:{note:'Visual concept only. Unrouted component placeholders. Dimensions represent sketches.'}},scene:0,scenes:[{nodes:[0]}],nodes:[],meshes:[],materials:[],textures:[],images:[],accessors:[],bufferViews:[],buffers:[]};
 function view(arr,target){
 let buf=Buffer.isBuffer(arr)?arr:Buffer.from(arr.buffer,arr.byteOffset,arr.byteLength);
 let idx=g.bufferViews.length;g.bufferViews.push({buffer:0,byteOffset:len,byteLength:buf.length,target});bin.push(buf);len+=buf.length;
 if(len%4){bin.push(Buffer.alloc(align4(len)-len));len=align4(len)}
 return idx
 }
 function acc(a,sz,b=false){
 let v={bufferView:view(a,sz===1?34963:34962),componentType:a instanceof Uint16Array?5123:a instanceof Uint32Array?5125:5126,type:sz===1?'SCALAR':sz===2?'VEC2':'VEC3',count:a.length/sz};
 if(b){let min=[1e5,1e5,1e5],max=[-1e5,-1e5,-1e5];for(let i=0;i<a.length;i++){let k=i%3;min[k]=Math.min(min[k],a[i]);max[k]=Math.max(max[k],a[i])}v.min=min;v.max=max}
 return g.accessors.push(v)-1
 }
 const matIDs=new Map();
 function matNum(m,model){
 let code=m.name+(m.name==='panel'?model:'');
 if(matIDs.has(code))return matIDs.get(code);
 let mf={baseColorFactor:[...m.color.toArray(),1],metallicFactor:m.metalness,roughnessFactor:m.roughness};
 if(m.name==='panel'){
 const data=fs.readFileSync('gen/'+model+'.png');
 const source=g.images.push({name:model,mimeType:'image/png',bufferView:view(data)})-1;
 mf.baseColorTexture={index:g.textures.push({source})-1}
 }
 const num=g.materials.push({name:code,pbrMetallicRoughness:mf,emissiveFactor:m.emissive.toArray().map(x=>x*m.emissiveIntensity)})-1;matIDs.set(code,num);return num
 }
 function node(obj,model){
 if(obj.userData.module)model=obj.name;
 let n={name:obj.name};let i=g.nodes.push(n)-1;
 if(obj.position.lengthSq()>0)n.translation=obj.position.clone().multiplyScalar(.001).toArray();
 if(obj.isMesh){
 let geo=obj.geometry,aa=geo.attributes,positions=aa.position.array.map(v=>v*.001),normals=aa.normal.array.slice();
 let tmp=new Vector3();
 for(let j=0;j<normals.length;j+=3){tmp.fromArray(normals,j);if(tmp.lengthSq()<1e-9)tmp.set(0,0,1);tmp.normalize().toArray(normals,j)}
 const at={POSITION:acc(positions,3,true),NORMAL:acc(normals,3)};
 if(aa.uv)at.TEXCOORD_0=acc(aa.uv.array.map((x,i)=>i%2?1-x:x),2);
 n.mesh=g.meshes.push({name:n.name,primitives:[{attributes:at,material:matNum(obj.material,model),indices:acc(geo.index.array,1)}]})-1;
 }
 if(obj.children.length)n.children=obj.children.map(ch=>node(ch,model));return i
 }
 node(scene,scene.name);g.buffers.push({byteLength:len});
 let json=Buffer.from(JSON.stringify(g)),jl=align4(json.length);
 fs.writeFileSync(file,Buffer.concat([header(0x46546c67,2,28+jl+len),header(jl,0x4e4f534a),json,Buffer.alloc(jl-json.length,32),header(len,0x004e4942),...bin]));
}
let manifest=[];
for(let d of layouts){
 const a=build(d,null);toGLB(a,'glb/'+d.key+'.glb');manifest.push({key:d.key,width:d.w,height:d.h,hp:d.hp,ports:d.m.ports.length,controls:d.m.controls.length,leds:d.lights.length})
}
for(let i=-1;i<=1;i++)toGLB(assembly(()=>null,i),'glb/7U-40HP'+(i<0?'':'-P'+(i+1))+'.glb');
fs.writeFileSync('gen/manifest.json',JSON.stringify(manifest,null,2));fs.writeFileSync('gen/metadata.json',JSON.stringify(models,null,2));
console.log('Generated 22 module files + cabinet and two example patches')

