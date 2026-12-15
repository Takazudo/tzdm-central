import {hash} from './import.mjs'
const commit='1'.repeat(40)
const source='https://example.invalid/fixture'
const date='2026-12-16'
const asset={name:'sample',sha256:'2'.repeat(64)}
const ic={
  id:'demo-dual',manufacturer:'Synthetic',mpn:'DUAL-S',package:'SOIC8',
  aliases:['D-S'],normalizedValue:'dual op amp',ratings:'5 V',tolerance:'unknown',
  datasheet:{url:source,revision:'A',date},symbol:asset,footprint:asset,evidence:[source]
}
const row={
  refdes:'U1',part:ic.id,role:'buffer',quantity:1,dnp:false,side:'top',assembly:'machine',
  supplier:'Example',orderCode:'unassigned',sourcingDate:date,status:'unverified',
  substitution:'held',alternates:['demo-small'],assembled:[],bench:[]
}
export const bom=JSON.stringify(['U1','U2'].map((refdes,i)=>({
  refdes,manufacturer:ic.manufacturer,mpn:ic.mpn,package:ic.package,dnp:!!i
})))
export const demo={
  version:'1.0.0',repository:'Takazudo/tzdm-ao',variant:'tzdm-ao-1u',board:'main',
  revision:'r1',population:'default',commit,
  bom:{url:'https://github.com/Takazudo/tzdm-ao/blob/'+commit+'/example.json',sha256:hash(bom)},
  parts:[ic,{...ic,id:'demo-small',mpn:'DUAL-M',aliases:[],package:'MSOP8'}],
  unresolved:[],placements:[row,{...row,refdes:'U2',dnp:true}]
}
