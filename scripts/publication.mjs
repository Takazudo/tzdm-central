import {checkComposed} from './compose-playground.mjs'
import {readdirSync,readFileSync,lstatSync} from 'node:fs'
import assert from 'node:assert/strict'
checkComposed('apps/playground/dist', 'doc/dist')
const files=readdirSync('doc/dist',{recursive:true})
assert.deepEqual(readdirSync("doc/dist/playground-audio").sort(), ["engine.wasm", "wide.wasm", "worklet.js"])
assert.deepEqual(readFileSync('doc/dist/playground-audio/worklet.js'), readFileSync('software/web/worklet.mjs'))
for (const name of ['engine', 'wide']) assert(WebAssembly.validate(readFileSync(`doc/dist/playground-audio/${name}.wasm`)))
const search = JSON.parse(readFileSync('doc/dist/search-index.json'))
assert(search.some(entry => entry.id === 'playground' && entry.body.includes('Catch a voltage')))
for(const name of files){
 const path='doc/dist/'+name
 const stat=lstatSync(path)
 assert(!stat.isSymbolicLink(),name)
 if(stat.isDirectory())continue
 assert(!/^(software|compat|src)\/|\.cpp$|claude|history|\.zip$|\.pdf$|\.map$|\.md$|\.env|private|fixtures|\.git|\.ya?ml$|\.jsonl$|\.py$/i.test(name),name)
 const bytes=readFileSync(path)
 for(const token of ['TZDM_CANARY_7b400','/workspace/','/home/agent/','/Users/','demo-dual','BEGIN PRIVATE KEY','github_pat_']) assert(!bytes.includes(token),name+' includes '+token)
 if(!name.endsWith('.js'))assert(!bytes.includes('/docs/claude/'),name)
 if(name.endsWith('.glb'))assert(name.startsWith('r01/'))
}
assert.equal(files.filter(p=>p.startsWith('r01/')).length,27)
const html=p=>readFileSync('doc/dist/'+p+'index.html','utf8')
assert(!/\.glb|hole-field-3d.html|hole-field-lineup.png/.test(html('')))
assert(html('docs/components/').includes('has not published the raw agent-resource routes'))
assert.equal(html('docs/components/integration/').match(/\bid=["']?integration-index\b/g)?.length,1)
console.log('Publication checks passed')
