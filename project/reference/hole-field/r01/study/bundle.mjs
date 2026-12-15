import fs from 'node:fs';
import {build} from 'esbuild';
import {layouts} from './data.mjs';
const read=f=>fs.readFileSync(f,'utf8'),b64=f=>fs.readFileSync(f).toString('base64');
const html=read('template.html');
let images={};for(let d of layouts)images[d.key]='data:image/webp;base64,'+b64('gen/'+d.key+'.webp');
fs.writeFileSync('gen/silk.json',JSON.stringify(images));
let code=(await build({entryPoints:['viewer.mjs'],bundle:true,minify:true,platform:'browser',target:['es2020'],write:false,legalComments:'none'})).outputFiles[0].text;
let credits=['three','@fontsource/space-grotesk','@fontsource/ibm-plex-mono'].map(pkg=>read('node_modules/'+pkg+'/LICENSE')).join('\n').replaceAll('*/','* /');
let output=html.replace('/*CREDITS*/',()=> '/*\n'+credits+'\n*/').replace('/*APP*/',()=>code).replace('MONOFONT',b64('gen/mono.woff2')).replace('BOLDFONT',b64('gen/bold.woff2')).replace('REGULARFONT',b64('gen/regular.woff2'));
fs.writeFileSync('../outputs/hole-field-3d.html',output);console.log(output.length);

