// Render the production MDX template with isolated synthetic usage. Never write the production tree.
import {cpSync,mkdtempSync,symlinkSync,writeFileSync,readFileSync,mkdirSync} from 'node:fs'
import {resolve} from 'node:path'
import {tmpdir} from 'node:os'
import {execFileSync} from 'node:child_process'
import {chromium} from 'playwright'
import assert from 'node:assert/strict'
import {demo,bom} from '../catalog/fixtures.mjs'
import {project} from '../catalog/project.mjs'

const scratch=mkdtempSync(tmpdir()+'/tzdm-catalog-')
const docs=scratch+'/doc'
cpSync('doc',docs,{recursive:true,filter:path=>!['doc/node_modules','doc/dist','doc/.zfb','doc/.zfb-build'].includes(path)})
for(const path of ['node_modules','doc/node_modules'])symlinkSync(resolve(path),scratch+'/'+path,'dir')
// Retain the same first-party workspace boundary for the Playground island.
cpSync('pnpm-workspace.yaml',scratch+'/pnpm-workspace.yaml')
for(const dir of ['software/contracts','software/engine','software/web'])
  cpSync(dir,scratch+'/'+dir,{recursive:true,filter:path=>path===dir||path.endsWith('.mjs')})
// Omit one dual-format family in this isolated build to catch hard-coded counts.
const panelFile=docs+'/src/components/panels.json'
const panels=JSON.parse(readFileSync(panelFile)).filter(p=>p.module!=='tzdm-ao')
writeFileSync(panelFile,JSON.stringify(panels))
const families=new Set(panels.map(p=>p.module)).size
const alternatives=panels.filter(p=>p.units===1).length
const source=docs+'/src/content/docs/project/catalog.mdx'
const intro=readFileSync(source,'utf8').split('**No reviewed')[0]
const snapshots=[{data:demo,bom},{data:{...demo,board:'panel'},bom}]
let diagnostic
try{project([{data:demo,bom:bom+' '}],demo.parts)}catch(e){diagnostic=e.message}
assert.equal(diagnostic,'BOM hash drift')
const mdx=project(snapshots,demo.parts)
writeFileSync(source,intro+mdx+'\n\n## Excluded sources\n\n'+diagnostic+'\n')
execFileSync('git',['init','-q',scratch])
execFileSync(resolve('doc/node_modules/.bin/zfb'),['build'],{cwd:docs,stdio:'inherit'})
const browser=await chromium.launch({executablePath:process.env.CHROME})
try{
 for(const width of [390,1440])for(const colorScheme of ['light','dark']){
  const p=await browser.newPage({viewport:{width,height:width===390?844:900},colorScheme})
  await p.route('http://fixture.test/**',route=>{
    const pathname=new URL(route.request().url()).pathname
    return route.fulfill({path:docs+'/dist'+pathname+(pathname.endsWith('/')?'index.html':'')})
  })
  await p.goto('http://fixture.test/docs/project/catalog/')
  await p.locator('a[href="#demo-dual"]:visible').last().click({timeout:5000})
  await p.waitForURL('**/#demo-dual',{timeout:5000})
  const body=await p.locator('body').innerText()
  for(const label of ['Where used','U2 · DNP','U1 · Fitted intent','BOM hash drift','Synthetic','SOIC8'])assert(body.includes(label),label)
  assert(!body.includes('demo-small'))
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  await p.locator('button[aria-label=Search]:visible').first().click({timeout:5000})
  await p.getByPlaceholder('Type to search...').fill('zzzznothere12345')
  await p.getByText('No results found.',{exact:true}).first().waitFor({timeout:5000})
  await p.keyboard.press('Escape')
  await p.evaluate(()=>scrollTo(0,0))
  await p.waitForTimeout(400)
  if(process.env.SYNTHETIC_CAPTURES){
    mkdirSync(process.env.SYNTHETIC_CAPTURES,{recursive:true})
    await p.screenshot({path:process.env.SYNTHETIC_CAPTURES+'/'+width+'-'+colorScheme+'.png',fullPage:true})
  }
  await p.goto('http://fixture.test/docs/playground/')
  const index=p.locator('.pg-index')
  assert((await index.innerText()).includes(`${families} families · ${panels.length} panels · ${alternatives} with a 1U alternative`))
  await index.getByRole('checkbox').check()
  assert.equal(await index.locator('li:visible').count(),alternatives)
  console.log(width,colorScheme,'synthetic catalog and reduced panel index passed')
  await p.close()
 }
}finally{await browser.close()}
