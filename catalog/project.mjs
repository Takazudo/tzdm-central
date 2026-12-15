// Render only reviewed snapshots. Preserve the authored introduction in the empty state.
import {validate} from './import.mjs'
import {isDeepStrictEqual} from 'node:util'
import assert from 'node:assert/strict'

// Use HTML character references for punctuation from external data in MDX text.
const text=s=>s.replace(/[^a-zA-Z0-9 ]/gu,c=>'&#'+c.codePointAt(0)+';')
export function project(snapshots,master){
  const active=new Set(), byPart=new Map(), modules=[]
  for(const {data,bom} of snapshots){
    const summary=validate(data,bom,master)
    assert(!summary.blocked.length&&!summary.newParts.length,'unreviewed identity')
    const key=[data.repository,data.variant,data.board,data.population].join('/')
    assert(!active.has(key),'overlapping active revisions '+key)
    active.add(key)
    const heading=data.variant+' · '+data.board+' · '+data.population+' · '+data.revision
    const rows=[]
    for(const p of data.placements){
      const part=master.find(item=>item.id===p.part)
      assert(isDeepStrictEqual(part,data.parts.find(item=>item.id===p.part)))
      const state=p.dnp?'DNP':p.bench.length?'Bench verified':p.assembled.length?'Assembled':'Fitted intent'
      const site=p.refdes+' · '+state+' · '+p.side+' · '+p.assembly
      rows.push('- '+site+' · ['+text(part.mpn)+'](#'+part.id+')')
      if(!byPart.has(part.id))byPart.set(part.id,[])
      byPart.get(part.id).push('- '+heading+' · '+site+' · '+text(p.role))
    }
    modules.push('## '+heading+'\n\n'+rows.join('\n'))
  }
  for(const [id,rows] of byPart){
    const part=master.find(item=>item.id===id)
    modules.push('## '+id+'\n\n'+[part.manufacturer,part.mpn,part.package].map(text).join(' · ')+'\n\n**Where used**\n\n'+rows.join('\n'))
  }
  return modules.join('\n\n')
}
