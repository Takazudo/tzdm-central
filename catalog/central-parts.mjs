#!/usr/bin/env node
// Master copy: Takazudo/tzdm-central catalog/central-parts.mjs. The module repositories hold an identical copy in circuit/checks/.
import {readFileSync,writeFileSync,readdirSync,existsSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {execFileSync} from 'node:child_process'
import {join,resolve} from 'node:path'

const LOCK='circuit/central-parts.json'
const SKILLS='.claude/skills'
// These facts describe one module, its purchase or its fit, so they never belong to the shared record.
const MODULE_ONLY=/^(application|procurement|mechanical-fit|selection)/
const partKey=p=>p.manufacturer+' '+p.mpn
const json=(root,...path)=>JSON.parse(readFileSync(join(root,...path),'utf8'))

export function normalise(value){
  if(typeof value==='string')return value.replace(/\btzdm-[a-z0-9-]+:(?=[A-Z])/g,'')
  if(Array.isArray(value))return value.map(normalise)
  if(value&&typeof value==='object')return Object.fromEntries(Object.keys(value).filter(k=>!k.startsWith('project')).sort().map(k=>[k,normalise(value[k])]))
  return value
}
export function digest(fact){
  const value=fact.provenance==='DISTRIBUTOR-IDENTITY'?{lcsc:fact.value.lcsc,manufacturer:fact.value.manufacturer,mpn:fact.value.mpn}:fact.value
  return createHash('sha256').update(JSON.stringify(normalise([value,fact.unit,fact.class,fact.provenance,fact.verdict]))).digest('hex').slice(0,16)
}
function shorten(ids,recordId){
  const own='fact-'+recordId.replace(/^rec-/,'')+'-'
  if(ids.every(id=>id.startsWith(own)))return id=>id.slice(own.length)
  let common=ids[0]??''
  for(const id of ids)while(!id.startsWith(common))common=common.slice(0,-1)
  const cut=common.lastIndexOf('-')+1
  return id=>id.slice(cut)
}
export function readRecords(root){
  const out=new Map()
  for(const name of readdirSync(join(root,SKILLS)).filter(n=>n.startsWith('component-')).sort()){
    const file=join(root,SKILLS,name,'manifest.json')
    if(!existsSync(file))continue
    const facts=json(root,SKILLS,name,'facts.json').facts
    for(const record of JSON.parse(readFileSync(file,'utf8')).records??[]){
      const own=facts.filter(f=>f.record_id===record.record_id)
      const short=shorten(own.map(f=>f.fact_id),record.record_id)
      out.set(partKey(record),{record:record.record_id,manufacturer:record.manufacturer,mpn:record.mpn,facts:Object.fromEntries(own.map(f=>[short(f.fact_id),digest(f)]))})
    }
  }
  return out
}
const shared=facts=>Object.fromEntries(Object.entries(facts).filter(([name])=>!MODULE_ONLY.test(name)).sort(([a],[b])=>a<b?-1:1))

export function compare(lock,local){
  const errors=[],allowed=new Map(lock.deviations.map(d=>[d.part+' '+d.fact,d])),used=new Set()
  let same=0,absent=0
  for(const d of lock.deviations)if(!d.reason?.trim())errors.push(`${d.part} ${d.fact}: the deviation has no reason`)
  for(const part of lock.parts){
    const key=partKey(part),own=local.get(key)
    if(!own){errors.push(`${key}: pinned, but this repository has no record of it`);continue}
    for(const [name,expected] of Object.entries(part.facts)){
      const actual=own.facts[name],id=key+' '+name
      if(actual===undefined){absent++;continue}
      if(actual===expected){same++;continue}
      const d=allowed.get(id)
      if(d&&d.local===actual&&d.central===expected){used.add(id);continue}
      errors.push(`${id}: differs from the central record ${part.record}`)
    }
  }
  for(const id of allowed.keys())if(!used.has(id))errors.push(`${id}: listed as a deviation, but it does not differ as recorded`)
  return {errors,same,absent}
}
export function pin(central,commit,local,previous){
  const parts=[],deviations=[]
  for(const [key,own] of [...local].sort(([a],[b])=>a<b?-1:1)){
    const master=central.get(key)
    if(!master)continue
    const facts=shared(master.facts)
    parts.push({manufacturer:own.manufacturer,mpn:own.mpn,record:master.record,facts})
    for(const [fact,expected] of Object.entries(facts)){
      const actual=own.facts[fact]
      if(actual===undefined||actual===expected)continue
      const old=previous?.deviations.find(d=>d.part===key&&d.fact===fact&&d.local===actual&&d.central===expected)
      deviations.push({part:key,fact,local:actual,central:expected,reason:old?.reason??''})
    }
  }
  return {schema_version:1,central:'https://github.com/Takazudo/tzdm-central',commit,parts,deviations}
}
function selfTest(){
  const fact={fact_id:'f',value:{V:40,project_land:'a'},unit:'V',class:'c',provenance:'p',verdict:'v'}
  const record=facts=>new Map([['Maker X1',{record:'rec-x1',manufacturer:'Maker',mpn:'X1',facts}]])
  const good=digest(fact),bad=digest({...fact,value:{V:36}})
  const lock=pin(record({limits:good,procurement:'x'}),'c',record({limits:good}))
  const cases=[
    ['equal records pass',compare(lock,record({limits:good})).errors.length===0],
    ['a changed value is found',compare(lock,record({limits:bad})).errors.length===1],
    ['a missing record is found',compare(lock,new Map()).errors.length===1],
    ['a module footprint name is ignored',digest({...fact,value:{V:40,project_land:'b'}})===good],
    ['a deviation needs a reason',compare(pin(record({limits:good}),'c',record({limits:bad})),record({limits:bad})).errors.length===1],
    ['a deviation with a reason passes',compare({...lock,deviations:[{part:'Maker X1',fact:'limits',local:bad,central:good,reason:'r'}]},record({limits:bad})).errors.length===0],
    ['a stale deviation is found',compare({...lock,deviations:[{part:'Maker X1',fact:'limits',local:bad,central:good,reason:'r'}]},record({limits:good})).errors.length===1],
    ['purchase facts are not pinned',!('procurement' in lock.parts[0].facts)]
  ]
  const failed=cases.filter(([,ok])=>!ok)
  for(const [name] of failed)console.error('SELF-TEST FAILED: '+name)
  if(failed.length)process.exit(1)
  return cases.length
}
if(import.meta.main){
  const tests=selfTest(),root=process.cwd(),args=process.argv.slice(2)
  if(args[0]==='--update'){
    const source=resolve(args[1]??'')
    const git=(...a)=>execFileSync('git',['-C',source,...a],{encoding:'utf8'}).trim()
    if(git('status','--porcelain','--',SKILLS))throw Error('The central checkout has uncommitted evidence changes')
    const lock=pin(readRecords(source),git('rev-parse','HEAD'),readRecords(root),existsSync(join(root,LOCK))?json(root,LOCK):undefined)
    writeFileSync(join(root,LOCK),JSON.stringify(lock,null,2)+'\n')
    console.log(`Pinned ${lock.parts.length} parts at central ${lock.commit.slice(0,7)}. Deviations without a reason: ${lock.deviations.filter(d=>!d.reason).length}`)
  }else if(args[0]==='--self-test')console.log(`PASS: ${tests} self-tests`)
  else if(args.length&&args[0]!=='--check')throw Error('Usage: central-parts.mjs [--check | --self-test | --update <tzdm-central checkout>]')
  else{
    const lock=json(root,LOCK),result=compare(lock,readRecords(root))
    for(const e of result.errors)console.error('ERROR: '+e)
    console.log(`${result.errors.length?'FAIL':'PASS'}: ${lock.parts.length} shared parts against central ${lock.commit.slice(0,7)}; ${result.same} facts equal, ${lock.deviations.length} accepted deviations, ${result.absent} central facts not copied here; ${tests} self-tests`)
    console.log('SCOPE: offline comparison with the pinned digests. It does not read the central repository, so newer central changes are not reported.')
    if(result.errors.length)process.exit(1)
  }
}
