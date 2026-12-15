import contracts from './contracts.json' with {type:'json'};
const descriptions=[
['OSC','OSC','Oscillator',14,48,'O1','oscillator','block-osc',
'One oscillator, four simultaneous waves. Switch between VCO and LFO ranges, select one of six octaves, or choose soft, off or hard sync.',
'The six-position selector and four wave outputs want elbow room. The 1U version takes more than a 40HP row.',
'Recreate the shared octave reference locally. Check AS3340D and selector sourcing, then measure tracking and warm-up drift.'],
['VCF','VCF','Filter + dry VCA',12,40,'F1','filter','block-vcf',
'Low-pass, band-pass and high-pass run together. GAIN and its CV affect only the dry OUT. Patch LP into MIX4 for a voltage-controlled filtered voice.',
'Three pairs put each manual control above its CV depth in 3U. The horizontal version fills a 40HP row.',
'Compare all three filtered levels while sweeping dry gain. Check resonance stability, clipping and dry bleed.'],
['FOLD','FOLD','Wavefolder',8,24,'W1','wavefolder','block-fold',
'Drive a triangle through four reflection stages. Change fold depth and asymmetry separately. FOLD ± sets CV depth, while BIAS CV has fixed depth.',
'An early sound prototype. Four knobs give the 3U version a compact two-by-two layout. 1U keeps them in a single sweep.',
'Listen through a full bias sweep and measure headroom at each fold. Check the output level with an external oscillator first.'],
['AR','ENV','Looping envelope',12,38,'E1','envelope','block-ar',
'Switch between ASR, AR and loop. Shape the rise and fall, then patch the envelope, bipolar signal, end pulse or selected stage gate independently.',
'Leave space around the manual trigger. Two stage lights sit by the rise and fall knobs. The 1U strip works as a hands-on modulation row.',
'Verify the three-position switch route. Retrigger from the current level and check the end pulse and stage gates against real timing.'],
['SH','S&H','Sample & hold + slew',6,16,'H1','sample_hold','sample-hold-slew',
'Patch an external signal and trigger, or press SAMPLE. A separate slew stage glides to the captured level. Noise and clock require patch cables.',
'One button and one knob suit a 1U utility row. 3U leaves a little more hand clearance for the button.',
'Compare the captured value with the final output. Measure droop and settling separately and check the hold IC sourcing route.'],
['NOISE','NOISE','Four-colour noise',6,12,'N1','noise','block-noise',
'One NOISE2 source provides the basis for white and pink. Blue comes from pink and brown from white. All four jacks have separate buffers.',
'Four parallel outputs make a small 1U source. In 3U, the spectrum marks can sit beside the jacks.',
'Confirm a factory route for the programmed NOISE2 first. Check supply isolation, output levels and all four spectra.'],
['MIX5','MIX 5','Five-input mixer',10,34,'M5A','mix5','block-mix5',
'Invert or scale five inputs independently, sum to mono, then set the output with LEVEL. Watch the internal clip indicator even with LEVEL low.',
'A matching three-by-two jack and knob grid makes the channel mapping visible. The long 1U version separates cables from knobs.',
'Check summing headroom with several hot inputs. Confirm that lowering LEVEL never hides internal clipping.'],
['MIX4','MIX 4','Four-input mixer + VCA',12,34,'M4A','mix4_vca','block-mix4',
'Mix four bipolar channels, then control the summed VCA with GAIN and CV depth. ATTEN is a CV input. Use it for the final envelope of a voice.',
'The wider 3U panel makes the CV and gain pair easier to find. The 1U version has the same knob count as MIX5.',
'Measure residual signal with zero audio input across the CV sweep. Verify gain law, calibration and clip detection before the VCA.'],
['AO','AO','Attenuverter + offset',6,16,'A01','offset','block-ao',
'Scale or invert IN, then add the manual offset and OFFSET CV. Use it to centre a modulation signal or reverse the sweep of a filter.',
'Two knobs, three jacks and a clip light exercise most of the proposed panel hardware in one small board. A useful first build.',
'Provide local positive and negative references. Check centre zero, offset range and clipping under load. Confirm the DC pot is orderable.'],
['MULT','MULT','Buffered multiple',4,12,'B1','mult','block-mult',
'Send a single pitch or modulation signal to three separately buffered outputs. The input indicator gives a quick signal check.',
'A good first board for testing jack spacing, the power lead and low-profile assembly. The 3U strip is just 4HP.',
'Measure output error with all three jacks loaded and check stability with patch cables. Verify the jack nut and bushing against the panel.'],
['SWITCH','A / B','Manual A/B switch',4,12,'X1','manual_ab','block-switch',
'Choose between two buffered inputs with a maintained toggle. The switch selects a source directly, so a click may be audible.',
'In 1U an isolated lever keeps the switching hand away from the cables. In 3U a slim column can sit beside a voice.',
'Verify the physical contact map, test transitions with two live sources and confirm the selected toggle can arrive fitted.']
];
export const models=descriptions.map(([id,code,title,h3,h1,ref,source,doc,about,why,check],i)=>{
const rows=contracts.filter(a=>a[1]===id);
const [,,p,c]=rows.find(a=>a[0]===ref);
if(rows.some(t=>JSON.stringify(t.slice(2))!==JSON.stringify([p,c])))throw Error(id+' mismatched instances');
return {id,code,title,h3,h1,ref,source,doc,about,why,check,instances:rows.map(t=>t[0]),index:i+1,ports:p.map(([label,dir,led,clip])=>({label,dir,led,clip})),controls:c.map(([label,kind])=>({label,kind})),leds:p.reduce((s,x)=>s+x[2]+x[3],0)+(id==='AR'?2:0)}
});
export const byId=Object.fromEntries(models.map(m=>[m.id,m]));
export const rackRows=[['MULT','AO','SWITCH'],['OSC','FOLD','VCF','NOISE'],['AR','SH','MIX5','MIX4']];
export const patches=[
{title:'Folded voice',desc:'Set ENV to loop. Open channel 1, start with low SUM GAIN and turn CV ± positive. Listen at MIX4 SUM. This puts the final VCA after the low-pass output.',out:'MIX4 SUM',wires:[['OSC','TRI','FOLD','IN'],['FOLD','OUT','VCF','IN'],['VCF','LP','MIX4','1'],['AR','ENV','MIX4','ATTEN']]},
{title:'Stepped cutoff',desc:'Set ENV to loop. Each end pulse samples white noise. Open FREQ ± and turn SLEW to glide between cutoff positions. Listen at VCF LP.',out:'VCF LP',wires:[['NOISE','WHITE','SH','IN'],['AR','EOC','SH','TRIGGER'],['SH','OUT','VCF','FREQ CV'],['OSC','SAW','VCF','IN']]}
];
export const wireColors=['#1ba69d','#eb9035','#6098ed','#e25160'];
export const short={'1V/OCT':'1V/OCT','SYNC CV':'SYNC CV','FREQ CV':'FREQ CV','GAIN CV':'GAIN CV','FOLD CV':'FOLD CV','BIAS CV':'BIAS CV','ATTEN ±':'ATTEN ±','SUM GAIN':'SUM GAIN','TRIGGER':'TRIG','IN-A':'IN A','IN-B':'IN B'};
export function layout(m,u){
const hp=u===1?m.h1:m.h3,w=hp*5.08-.30,h=u===1?39.65:128.5, {id,ports,controls}=m;
const parts=[],lights=[],screws=[];
function part(i,x,y,r=4.5,control=false){
const p=control?controls[i]:ports[i],q={...p,kind:p.kind||'jack',i,x,y,r};
parts.push(q);
if(p.led)lights.push({x:x-4.56,y:y-4.05,kind:'sig',i});
if(p.clip)lights.push({x:x+4.56,y:y-4.05,kind:'clip',i});
if(id==='AR'&&control&&i>=4)lights.push({x:x-r-1.0,y:y-r*.87,kind:'stage',i});
}
const control=(i,x,y,r)=>part(i,x,y,r,true);
const span=(i,n,pitch,c=w/2)=>c+(i-(n-1)/2)*pitch;
let divider=0;
if(u===1){
const np=ports.length,nc=controls.length;
let jp=nc?({OSC:13.5,VCF:12.0,FOLD:13.2,AR:13.1,SH:14,AO:14,SWITCH:13.35,MIX4:12.95,MIX5:12.95}[id]):w/np;
divider=nc?np*jp+1.3:0;
ports.forEach((p,i)=>part(i,(i+.5)*jp+.2,19.65));
const step=(w-divider-1.2)/nc;
controls.forEach((c,i)=>control(i,divider+(i+.5)*step+.35,19.65,c.kind==='pot'||c.kind==='octave'?Math.min(6.5,(step-4)/2):4.1));
}else if(['OSC','VCF','AR','FOLD','MIX5','MIX4'].includes(id)){
const col=ports.length>=7?4:ports.length===4?2:3;
const pitch=(w-3.2)/col;
const rows=id==='AR'?[3,4]:[col,col];
let k=0;
for(let j=0;j<2;j++)for(let l=0;l<rows[j];l++)part(k++,span(l,rows[j],pitch),22+j*17);
divider=50;
if(id==='OSC'){
[0,1,2].forEach((i)=>control(i,span(i,3,21.5),62.1,i===0?7:4));
[3,4].forEach((i,j)=>control(i,span(j,2,29),83.8,7.9));
[5,6,7].forEach((i,j)=>control(i,span(j,3,21.5),107.2,6.7));
}else if(id==='AR'){
[0,1,2,3].forEach((i)=>control(i,span(i,4,14.2),66,4));
[4,5].forEach((i,j)=>control(i,span(j,2,27),99,9.4));
}else if(id==='VCF'){
[0,1,4,2,3,5].forEach((i,j)=>control(i,span(j%3,3,19.3),69+Math.floor(j/3)*33,j<3?7.35:6.15));
}else if(id==='FOLD'){
[0,1,2,3].forEach((i)=>control(i,span(i%2,2,19.1),69+Math.floor(i/2)*33,7.15));
}else{
controls.forEach((p,i)=>control(i,span(i%3,3,(w-3.1)/3),69+Math.floor(i/3)*33,id==='MIX4'?7.2:5.80));
}
}else if(controls.length===0){
ports.forEach((p,i)=>part(i,w/2,23.5+i*25.5));
}else{
ports.forEach((p,i)=>part(i,w/2,21+i*17.3));
divider=67.5;
if(controls.length===1)control(0,w/2,93,4);
else{control(0,w/2,81.3,id==='AO'?7.1:4);control(1,w/2,107,7.1)}
}
for(let x of hp===4?[w/2]:[7.5,w-7.5])for(let y of [3.1,h-3.1])screws.push({x,y});
if(lights.length!==m.leds)throw Error('light count '+id);
return {key:id+'-'+u+'U',w,h,hp,u,m,parts,lights,screws,divider};
}
export const layouts=models.flatMap(m=>[layout(m,3),layout(m,1)]);
export function rackPositions(){
let y=0,all=[];
for(let [i,row] of rackRows.entries()){
let x=-101.6;
for(let id of row){
const d=layout(byId[id],i===0?1:3);
all.push({d,x:x+d.hp*2.54,y:(39.65+128.5*2+2*4.8)/2-y-d.h/2});
x+=d.hp*5.08;
}
if(Math.abs(x-101.6)>.01)throw Error('width');
y+=(i===0?39.65:128.5)+4.8;
}
return all;
}
