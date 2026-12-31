import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {copyFileSync,mkdirSync,mkdtempSync,readdirSync,readFileSync,readlinkSync,rmSync,symlinkSync,writeFileSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {demo,bom} from './fixtures.mjs'

const hash=bytes=>createHash('sha256').update(bytes).digest('hex')
const encode=data=>Buffer.from(JSON.stringify(data)+'\n')
// Preserve noncanonical whitespace so a JSON round trip cannot pass as a byte copy.
const bytes=Buffer.from('  '+JSON.stringify(demo,null,2)+'\n')
const digest=hash(bytes)
const filename=digest+'.json'
const {variant,board,revision,population}=demo
const summary={variant,board,revision,population,count:2,dnp:1,blocked:[],newParts:[]}

const root=mkdtempSync(join(tmpdir(),'catalog-cli-'))
try{
  for(const file of ['import.mjs','usage-v1.json','modules.json']){
    copyFileSync(new URL(file,import.meta.url),join(root,file))
  }
  symlinkSync(new URL('../node_modules',import.meta.url),join(root,'node_modules'),'dir')
  writeFileSync(join(root,'parts.json'),encode(demo.parts))
  writeFileSync(join(root,'export.json'),bytes)
  writeFileSync(join(root,'bom.json'),bom)

  function run(out,expected=digest){
    const args=['import.mjs','export.json','bom.json',expected]
    if(out)args.push(out)
    const result=spawnSync(process.execPath,args,{cwd:root,encoding:'utf8'})
    assert.ifError(result.error)
    assert.equal(result.signal,null)
    return result
  }
  function success(out){
    const {status,stdout,stderr}=run(out)
    assert.equal(status,0,stderr)
    assert.equal(stderr,'')
    assert.deepEqual(JSON.parse(stdout),summary)
    return stdout
  }
  function reject(out,diagnostic,reported,expected=digest){
    const before=contents(out)
    const {status,stdout,stderr}=run(out,expected)
    assert.ok(status>0,stderr)
    assert.match(stderr,diagnostic)
    if(reported)assert.deepEqual(JSON.parse(stdout),reported)
    else assert.equal(stdout,'')
    assert.deepEqual(contents(out),before)
  }
  function contents(dir){
    return readdirSync(dir).sort().map(name=>{
      const path=join(dir,name)
      // Compare the dependency link itself without walking the installed packages.
      return [name,dir===root && name==='node_modules'?readlinkSync(path):readFileSync(path)]
    })
  }
  function destination(name){
    const dir=join(root,name)
    mkdirSync(dir)
    return dir
  }

  const initial=contents(root)
  const first=success()
  assert.deepEqual(contents(root),initial)
  assert.equal(success(),first)
  assert.deepEqual(contents(root),initial)

  const out=destination('accepted')
  success(out)
  assert.deepEqual(contents(out),[[filename,bytes]])
  assert.equal(hash(readFileSync(join(out,filename))),digest)
  reject(out,/EEXIST/,summary)

  const conflict=destination('conflict')
  writeFileSync(join(conflict,filename),'synthetic sentinel\n')
  reject(conflict,/EEXIST/,summary)

  reject(destination('wrong-export'),/export hash drift/,null,'0'.repeat(64))
  writeFileSync(join(root,'bom.json'),bom+'\n')
  reject(destination('wrong-bom'),/BOM hash drift/)
  writeFileSync(join(root,'bom.json'),bom)

  writeFileSync(join(root,'parts.json'),'[]')
  reject(destination('new'),/review identities first/,{...summary,newParts:demo.parts.map(p=>p.id)})
  writeFileSync(join(root,'parts.json'),encode(demo.parts))

  // Both placements retain demo-small as an alternate. Neither uses demo-dual now.
  const pending=structuredClone(demo)
  const id='demo-pending'
  pending.unresolved.push({id,source:'https://example.invalid/pending',reason:'Unknown identity'})
  for(const row of pending.placements)row.part=id
  pending.parts=pending.parts.filter(p=>p.id==='demo-small')
  const rows=JSON.parse(bom)
  for(const row of rows)Object.assign(row,{manufacturer:null,mpn:null,package:null})
  const pendingBom=encode(rows)
  pending.bom.sha256=hash(pendingBom)
  const pendingBytes=encode(pending)
  writeFileSync(join(root,'bom.json'),pendingBom)
  writeFileSync(join(root,'export.json'),pendingBytes)
  reject(destination('unresolved'),/review identities first/,{...summary,blocked:[id]},hash(pendingBytes))
}finally{
  rmSync(root,{recursive:true,force:true})
}
