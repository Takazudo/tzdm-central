#!/usr/bin/env node
// Builds the list of parts per module from the module inventories and renders it into the shared parts page.
import {readFileSync,writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {join} from 'node:path'
import assert from 'node:assert/strict'
import {readRecords} from './central-parts.mjs'

const root=join(import.meta.dirname,'..')
const HUB=join(root,'catalog/hub.json'),USAGE=join(root,'catalog/usage.json'),PAGE=join(root,'doc/src/content/docs/project/catalog.mdx')
const INVENTORY='.claude/skills/component-spec-audit/references/inventory.json'
const STOCK='doc/src/content/docs/project/parts-stock.mdx'
const START='{/* where-used:start */}',END='{/* where-used:end */}'
// The shop leaves out the maker's ending 0085 of the plain pots, and so do modules that pin an older central commit.
const FULL_NAMES={'RV09AF-40-25K-B10K':'RV09AF-40-25K-B10K-0085','RV09AF-40-25K-B100K':'RV09AF-40-25K-B100K-0085'}
const read=file=>JSON.parse(readFileSync(file,'utf8'))
const inWords=n=>['ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'][n-10]??String(n)
const byText=(a,b)=>a<b?-1:a>b?1:0
const GROUPS=[
  ['Panel parts',/jack|potentiometer|toggle|push button|\blamp/],
  ['Connectors',/header|socket|plug|cable|spacer/],
  ['Chips',/op amp|amplifier|comparator|reference|regulator|switch|one-shot|gate|flip-flop|noise|oscillator/],
  ['Diodes, transistors and fuses',/diode|schottky|fuse|transistor|mosfet|pair|led/i],
  ['Capacitors',/capacitor/],
  ['Resistors and trimmers',/resistor|trimmer|array/]
]
export function collect(hub,checkouts){
  const parts=new Map()
  for(const m of hub.modules){
    const git=(...a)=>execFileSync('git',['-C',join(checkouts,m.id),...a],{encoding:'utf8',maxBuffer:1<<28})
    const files=git('ls-tree','-r','--name-only',m.commit).split('\n')
    const stock=new Map()
    if(files.includes(STOCK)){
      const page=git('show',m.commit+':'+STOCK)
      if(!/2[345] (and 24 )?December 2026/.test(page))throw Error(m.id+': the date of the stock page changed. Update where-used.mjs')
      for(const row of page.split('\n').filter(r=>r.startsWith('|'))){
        const cells=row.split('|').map(c=>c.trim()),code=cells.find(c=>/^C\d+$/.test(c)),count=cells.at(-2)
        if(code&&/^[\d,]+$/.test(count))stock.set(code,Number(count.replaceAll(',','')))
      }
    }
    for(const line of JSON.parse(git('show',m.commit+':'+INVENTORY)).lines){
      const boards={}
      for(const p of line.placements)if(!p.dnp)boards[p.board]=(boards[p.board]??0)+1
      if(!Object.keys(boards).length)continue
      const mpn=FULL_NAMES[line.mpn]??line.mpn,key=line.manufacturer+' '+mpn
      const part=parts.get(key)??{manufacturer:line.manufacturer,mpn,lcsc:line.lcsc||null,function:line.function,package:line.package,stock:null,modules:{}}
      part.lcsc??=line.lcsc||null
      part.stock=stock.get(line.lcsc)??part.stock
      part.modules[m.id]=boards
      parts.set(key,part)
    }
  }
  return {schema_version:1,modules:Object.fromEntries(hub.modules.map(m=>[m.id,m.commit])),parts:[...parts.entries()].sort(([a],[b])=>byText(a,b)).map(([,p])=>p)}
}
const cell=s=>String(s).replaceAll('|','\\|').replaceAll('*','\\*')
export function render(usage,hub,lines){
  const line=new Map(lines.map(l=>[l.manufacturer+' '+l.mpn,l]))
  const link=(id,boards)=>`[${id.slice(5)}](/docs/project/#${id}) ${Object.values(boards).join(' + ')}`
  const stock=p=>p.stock===null?'—':p.stock.toLocaleString('en-US')
  const shared=usage.parts.filter(p=>Object.keys(p.modules).length>1)
  const single=usage.parts.filter(p=>Object.keys(p.modules).length===1)
  const group=p=>GROUPS.find(([,re])=>re.test(line.get(p.manufacturer+' '+p.mpn)?.function??p.function))?.[0]
  const out=[`${usage.parts.length} different parts are fitted in the ${inWords(hub.modules.length)} modules, ${shared.length} of them in more than one.`]
  for(const [title] of GROUPS){
    const rows=shared.filter(p=>group(p)===title)
    if(!rows.length)continue
    out.push('',`### ${title}`,'','| Part | Function | Order code | Used in | JLCPCB stock |','| --- | --- | --- | --- | --- |')
    for(const p of rows){
      const l=line.get(p.manufacturer+' '+p.mpn)
      out.push(`| [${cell(p.mpn)}](/docs/components/records/${l.line_id.slice(5)}/), ${cell(p.manufacturer)} | ${cell(l.function)} | ${p.lcsc??'none'} | ${Object.entries(p.modules).map(([id,b])=>link(id,b)).join(', ')} | ${stock(p)} |`)
    }
  }
  out.push('','## Parts used by one module','','Their records are in the module repository.')
  for(const m of hub.modules){
    const rows=single.filter(p=>p.modules[m.id])
    if(!rows.length)continue
    out.push('',`### Only in ${m.id}`,'','| Part | Function | Order code | Pieces | JLCPCB stock |','| --- | --- | --- | --- | --- |')
    for(const p of rows)out.push(`| ${cell(p.mpn)}, ${cell(p.manufacturer)} | ${cell(p.function)} | ${p.lcsc??'none'} | ${Object.values(p.modules[m.id]).join(' + ')} | ${stock(p)} |`)
  }
  return out.join('\n')
}
export function verify(usage,hub,lines){
  const errors=[],known=new Map(lines.map(l=>[l.manufacturer+' '+l.mpn,l]))
  for(const m of hub.modules)if(usage.modules[m.id]!==m.commit)errors.push(`${m.id}: usage.json is not from the commit in hub.json`)
  for(const p of usage.parts){
    const key=p.manufacturer+' '+p.mpn
    if(Object.keys(p.modules).length>1&&!known.has(key))errors.push(`${key}: used by several modules but has no central record`)
    else if(Object.keys(p.modules).length>1&&!GROUPS.some(([,re])=>re.test(known.get(key).function)))errors.push(`${key}: no group for "${known.get(key).function}"`)
    for(const id of Object.keys(p.modules))if(!usage.modules[id])errors.push(`${key}: unknown module ${id}`)
  }
  return errors
}
const place=(page,body)=>{
  const [before,rest]=page.split(START),after=rest?.split(END)[1]
  if(after===undefined)throw Error('Markers are missing in catalog.mdx')
  return before+START+'\n\n'+body+'\n\n'+END+after
}
if(import.meta.main){
  const hub=read(HUB),lines=read(join(root,INVENTORY)).lines,args=process.argv.slice(2)
  if(args[0]==='--update')writeFileSync(USAGE,JSON.stringify(collect(hub,args[1]),null,1)+'\n')
  const usage=read(USAGE),errors=verify(usage,hub,lines)
  if(errors.length)throw Error(errors.join('\n'))
  const broken=structuredClone(usage)
  broken.parts[0].modules={a:{},b:{}};broken.parts[0].mpn='missing'
  assert(verify(broken,hub,lines).length>=2)
  const old=readFileSync(PAGE,'utf8'),page=place(old,render(usage,hub,lines))
  if(args[0]==='--check'){
    if(page!==old)throw Error('project/catalog.mdx is out of date. Run node catalog/where-used.mjs')
    const records=readRecords(root)
    const unused=[...records.keys()].filter(k=>!usage.parts.some(p=>p.manufacturer+' '+p.mpn===k))
    console.log(`Where-used list: ${usage.parts.length} parts, ${hub.modules.length} modules. Central records without a fitted part: ${unused.join('; ')}`)
  }else writeFileSync(PAGE,page)
}
