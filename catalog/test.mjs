import assert from 'node:assert/strict'
import {demo,bom} from './fixtures.mjs'
import {validate} from './import.mjs'
for(const board of ['main','panel'])assert.equal(validate({...demo,board},bom).dnp,1)
for(const [pattern,mutate] of [
  [/duplicate placement/,d=>d.placements[1].refdes='U1'],
  [/missing identifier/,d=>d.placements[0].part='missing'],
  [/BOM mismatch/,d=>d.placements[0].dnp=true],
  [/BOM mismatch/,d=>d.parts[0].package='wrong'],
  [/identity collision/,d=>Object.assign(d.parts[1],{package:'SOIC8',mpn:'d-s'})],
  [/orphan/,d=>d.placements.forEach(p=>p.alternates=[])],
  [/hash drift/,d=>d.bom.sha256='0'.repeat(64)],
  [/bench without/,d=>d.placements[0].bench=['https://example.invalid/result']],
  [/required/,d=>delete d.parts[0].mpn]
]){
  const data=structuredClone(demo)
  mutate(data)
  assert.throws(()=>validate(data,bom),e=>{console.log(e.message);return pattern.test(e.message)})
}
import {project} from './project.mjs'
const snapshot={data:demo,bom}
const panel={data:{...demo,board:'panel'},bom}
const result=project([snapshot,panel],demo.parts)
assert.equal(result.match(/U2 · DNP/g).length,4)
assert.equal(result.match(/^## demo-dual$/gm).length,1)
assert.throws(()=>project([snapshot,{data:{...demo,revision:'r2'},bom}],demo.parts),/overlapping/)
assert.throws(()=>project([snapshot],[]),/unreviewed/)
assert.throws(()=>project([{data:demo,bom:bom+' '}],demo.parts),/hash drift/)

await import('./snapshot-cli.test.mjs')
