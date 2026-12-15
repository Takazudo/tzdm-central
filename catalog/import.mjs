import Ajv from 'ajv'
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {isDeepStrictEqual} from 'node:util'
import {pathToFileURL} from 'node:url'
import schema from './usage-v1.json' with {type:'json'}
import modules from './modules.json' with {type:'json'}
import master from './parts.json' with {type:'json'}

const valid = new Ajv().compile(schema)
export const hash = bytes=>createHash('sha256').update(bytes).digest('hex')
function check(ok,msg){if(!ok) throw Error(msg)}
const norm=s=>s.trim().normalize('NFKC').toUpperCase().replace(/\s+/g,' ')
export function validate(data,bom,known=master){
  check(valid(data),JSON.stringify(valid.errors))
  const {repository,variant,board,revision,population,commit,parts,placements,unresolved}=data
  check(modules[variant]===repository,'unregistered module')
  check(data.bom.url.startsWith('https://github.com/'+repository+'/blob/'+commit+'/') &&
    !data.bom.url.includes('..'),'untrusted BOM path')
  check(hash(bom)===data.bom.sha256,'BOM hash drift')
  const names=new Map(), ids=new Map(), local=new Set(), unknown=new Set(), used=new Set()
  for(const p of [...known,...parts]){
    check(!ids.has(p.id)||isDeepStrictEqual(ids.get(p.id),p),'canonical conflict '+p.id)
    ids.set(p.id,p)
    for(const mpn of [p.mpn,...p.aliases]){
      const key=JSON.stringify([p.manufacturer,mpn,p.package].map(norm))
      check(!names.has(key)||names.get(key)===p.id,'identity collision '+key)
      names.set(key,p.id)
    }
  }
  for(const p of [...parts,...unresolved]){
    check(!local.has(p.id),'duplicate ID '+p.id)
    local.add(p.id)
    if(p.reason){check(!ids.has(p.id),'known ID marked unresolved'); unknown.add(p.id)}
  }
  const rows=JSON.parse(bom)
  check(Array.isArray(rows)&&rows.length===placements.length,'BOM count mismatch')
  const refs=new Set()
  for(const p of placements){
    const key=[repository,variant,board,revision,population,p.refdes].join('/')
    check(!refs.has(key),'duplicate placement '+key)
    refs.add(key)
    for(const id of [p.part,...p.alternates]){
      check(local.has(id),'missing identifier '+id+' at '+key)
      used.add(id)
    }
    check(!p.alternates.includes(p.part),'self alternate '+key)
    check(!p.bench.length||p.assembled.length,'bench without assembly '+key)
    check(!p.dnp||!p.assembled.length,'assembly conflicts with DNP '+key)
    const part=ids.get(p.part)
    const expected={refdes:p.refdes,manufacturer:part?.manufacturer??null,mpn:part?.mpn??null,package:part?.package??null,dnp:p.dnp}
    check(isDeepStrictEqual(rows.find(r=>r.refdes===p.refdes),expected),'BOM mismatch '+key)
  }
  for(const id of local) check(used.has(id),'orphan '+id)
  return {variant,board,revision,population,count:refs.size,dnp:placements.filter(p=>p.dnp).length,blocked:[...unknown],newParts:parts.filter(p=>!known.some(k=>k.id===p.id)).map(p=>p.id)}
}
if(import.meta.url===pathToFileURL(process.argv[1]).href){
  const [file,bom,digest,out]=process.argv.slice(2)
  const bytes=readFileSync(file)
  check(hash(bytes)===digest,'export hash drift')
  const result=validate(JSON.parse(bytes),readFileSync(bom))
  console.log(JSON.stringify(result))
  if(out){
    check(!result.blocked.length&&!result.newParts.length,'review identities first')
    writeFileSync(out+'/'+digest+'.json',bytes,{flag:'wx'})
  }
}
