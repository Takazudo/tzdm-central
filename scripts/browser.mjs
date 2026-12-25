import {chromium} from 'playwright'
import assert from 'node:assert/strict'
import {readFileSync,mkdirSync} from 'node:fs'
import {hash} from '../catalog/import.mjs'
const {modules}=JSON.parse(readFileSync('catalog/hub.json','utf8'))
const url='http://127.0.0.1:8831'
const browser=await chromium.launch({executablePath:process.env.CHROME, args:['--enable-unsafe-swiftshader']})
const out=process.env.CAPTURES
if(out)mkdirSync(out,{recursive:true})
const routes=['/','/docs/project/','/docs/components/','/docs/research/','/docs/architecture/','/docs/verification/','/docs/decisions/','/docs/project/catalog/','/docs/project/next-actions/','/docs/architecture/overview/','/docs/project/hand-parts/','/docs/architecture/shared-circuits/','/docs/architecture/dimensions/','/docs/architecture/rules/','/docs/architecture/design-practice/','/docs/project/develop-a-module/','/docs/architecture/panels/','/docs/panels/','/docs/verification/holds/','/docs/verification/bench/']
try{
 for(const colorScheme of ['light','dark'])for(const width of [390,1440]){
  const height=width===390?844:900
  const page=await browser.newPage({viewport:{width,height},colorScheme})
  for(const port of process.env.BASELINE?[8832,8831]:[8831])for(const path of routes){
    if(port===8832&&path.includes('project/catalog'))continue
    const target='http://127.0.0.1:'+port+path
    assert.equal((await page.goto(target)).status(),200)
    await page.evaluate(()=>document.fonts.ready)
    if(port===8831){
      assert.equal(await page.locator('link[rel=canonical]').getAttribute('href'),'https://tzdm.zudolab.dev'+path)
      if(path==='/docs/project/')for(const {id} of modules)await page.locator('#'+id).waitFor({timeout:4000})
      if(path==='/docs/components/'){const text=await page.locator('body').innerText();assert.doesNotMatch(text,/No component record/);for(const mpn of ['PZ254V-12-10P','BH254VS-10P','2.54-2*5P','IDC2.54-01-05PZS','2.54-2*8P','HYCW-PJ301CM-146B','OPA4197IPWR'])assert(text.includes(mpn),mpn)}
    }
    const metric=await page.evaluate(()=>{
      const h=document.querySelector('h1')||document.body, css=getComputedStyle(h),box=h.getBoundingClientRect()
      const img=document.querySelector('img[src*="lineup"]')
      return [document.documentElement.scrollWidth-innerWidth,css.fontSize,css.lineHeight,css.marginBottom,box.x,box.width,box.height,getComputedStyle(document.body).backgroundColor,img?Math.abs(img.width/img.height-img.naturalWidth/img.naturalHeight):0]
    })
    console.log(port,path,width,colorScheme,...metric)
    assert.equal(metric[0],0)
    if(port===8831) assert(metric.at(-1)<.05)
    if(out)await page.screenshot({path:out+'/'+port+'-'+width+'-'+colorScheme+path.replaceAll('/','-')+'.png'})
    await page.keyboard.press('Tab')
    assert(await page.evaluate(()=>document.activeElement!==document.body))
  }
  await page.goto(url+'/docs/project')
  assert.equal(page.url(),url+'/docs/project/')
  await page.reload()
  await page.locator('a[href="/docs/project/catalog/"]:visible').last().click()
  await page.waitForURL('**/docs/project/catalog/')
  await page.locator("strong").filter({hasText:"No reviewed snapshots"}).first().waitFor({timeout:6000})
  assert.match(await page.locator('body').innerText(),/No reviewed snapshots/)
  await page.close()
 }
 {
  const page=await browser.newPage(), errors=[]
  page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>m.type()==='error'&&errors.push(m.text()))
  await page.goto(url+'/docs/panels/')
  const panels=page.locator('.pv-panel:visible'), jacks=page.locator('[data-layer=jack]').first()
  assert.equal(await panels.count(),JSON.parse(readFileSync('doc/src/components/panels.json','utf8')).length)
  await page.waitForFunction(()=>[...document.querySelectorAll('.pv-panel img')].every(i=>i.complete&&i.naturalWidth))
  await page.locator('input[name=jack]').uncheck()
  await page.waitForURL('**/docs/panels/?off=jack')
  assert.equal(await jacks.isVisible(),false)
  await page.getByRole('button',{name:'Show all',exact:true}).click()
  await jacks.waitFor()
  await page.getByRole('button',{name:'Show only tzdm-ao'}).first().click()
  await page.waitForURL('**/docs/panels/?module=tzdm-ao')
  assert.equal(await panels.count(),2)
  await page.reload()
  await page.waitForFunction(()=>document.querySelectorAll('.pv-panel:not([hidden])').length===2)
  assert.deepEqual(errors,[]);await page.close();console.log('Panel viewer passed')
 }
 for(const path of ['/bad','/.claude/private-test.md','/docs/claude/','/missing.glb'])assert.equal((await fetch(url+path)).status,404)
 const receipt=readFileSync('circuit/r01.sha256','utf8').trim().split('\n')
 for(const line of receipt.filter(l=>/\.glb$|\/outputs\/hole-field-(lineup.png|3d.html)$/.test(l))){
   const file=line.split('/').pop(),resp=await fetch(url+'/r01/'+file)
   assert.equal(resp.status,200)
   const digest=hash(Buffer.from(await resp.arrayBuffer()))
   assert.equal(digest,line.slice(0,64));console.log(file,digest)
 }
}finally{await browser.close()}
