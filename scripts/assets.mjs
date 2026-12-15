import {readFileSync, mkdirSync, writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
import {models, layouts, patches, rackRows} from '../project/reference/hole-field/r01/study/data.mjs'

const root = 'project/reference/hole-field/r01/'
const prepare = process.argv.includes('--prepare')
const dir = prepare ? 'doc/public/r01/' : 'doc/dist/r01/'
const receipts = new Map(readFileSync('circuit/r01.sha256','utf8').trim().split('\n').map(line=>line.split('  ').reverse()))
assert.equal(receipts.size,80)
assert.deepEqual([models.length,layouts.length,patches.length],[11,22,2])
assert.deepEqual(models.reduce((a,m)=>a.map((n,i)=>n+m.instances.length*[1,m.ports.length,m.controls.length,m.leds][i]),[0,0,0,0]),[33,180,144,114])
assert.deepEqual(rackRows.map((row,i)=>row.reduce((hp,id)=>hp+models.find(m=>m.id===id)[i?'h3':'h1'],0)),[40,40,40])
assert.notDeepEqual(patches[0].wires,patches[1].wires)
mkdirSync(dir,{recursive:true})
const allow = ['outputs/hole-field-3d.html','outputs/hole-field-lineup.png',
  ...models.flatMap(m=>[1,3].map(u=>'models/modules/'+m.id+'-'+u+'U.glb')),
  ...['','-P1','-P2'].map(s=>'models/rack/7U-40HP'+s+'.glb')]
for(const name of allow){
  if(prepare && !name.endsWith('.png')) continue
  const data=readFileSync(root+name)
  assert.equal(createHash('sha256').update(data).digest('hex'),receipts.get(root+name))
  if(name.endsWith('.glb')){
    assert.equal(data.toString('ascii',0,4),'glTF')
    assert.equal(data.readUInt32LE(4),2)
    assert.equal(data.readUInt32LE(8),data.length)
    JSON.parse(data.toString('utf8',20,20+data.readUInt32LE(12)))
  }
  writeFileSync(dir+name.split('/').pop(),data)
}
if(!prepare) writeFileSync('doc/dist/usage-v1.json', readFileSync('catalog/usage-v1.json'))
