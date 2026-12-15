import {chromium} from 'playwright'
import {strict as assert} from 'node:assert'
import {hash} from '../catalog/import.mjs'
const browser=await chromium.launch({executablePath:process.env.CHROME,args:['--enable-unsafe-swiftshader']})
try{
for(const fallback of [true,false]){
 const results=[]
 for(const url of ['http://127.0.0.1:8831/reference.html','http://127.0.0.1:8831/r01/hole-field-3d.html']){
  const p=await browser.newPage({hasTouch:true,viewport:{width:1440,height:900}})
  p.setDefaultTimeout(8000)
  if(fallback)await p.addInitScript(()=>{const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return t.startsWith('webgl')?null:get.call(this,t,...a)}})
  await p.route("**/reference.html",r=>r.fulfill({path:"project/reference/hole-field/r01/outputs/hole-field-3d.html",contentType:"text/html"}))
  await p.goto(url)
  const click=s=>p.locator(s).first().click()
  const labels=[]
  for(let i=0;i<11;i++){
    await click('[data-idx="'+i+'"]')
    labels.push(await p.locator('h1').innerText())
    for(const u of [1,3,0]){
      await click('[data-fmt="'+u+'"]')
      for(const v of ['hero','front','edge','back','explode']){
        await click('[data-view="'+v+'"]')
        if(fallback)assert.equal(await p.locator('#stills img').count(),u?1:2)
      }
    }
  }
  assert.equal(new Set(labels).size,11)
  await click('#home')
  const paths=[]
  for(const i of [0,1]){
    await click('[data-patch="'+i+'"]')
    assert.equal(await p.locator('.legs div').count(),4)
    paths.push(await p.locator('.legs').innerText())
    await click('[data-view="front"]')
    await click('[data-view="hero"]')
  }
  assert.notEqual(paths[0],paths[1])
  await click('#notes')
  assert(await p.locator('#guide').isVisible())
  await click('.close')
  if(!fallback){
    const box=await p.locator('#target').boundingBox()
    const x=box.x+box.width/2,y=box.y+box.height/2
    await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+90,y+45,{steps:5});await p.mouse.up()
    await p.locator('#target canvas').waitFor({state:'visible'})
    const snap=async()=>hash(await p.locator('#target').screenshot())
    const before=await snap()
    const client=await p.context().newCDPSession(p)
    for(const [type,touchPoints] of [['touchStart',[{x,y}]],['touchMove',[{x:x-90,y:y-30}]],['touchEnd',[]]])await client.send('Input.dispatchTouchEvent',{type,touchPoints})
    await p.waitForTimeout(350)
    assert.notEqual(before,await snap())
    const rot=await snap()
    await click('[data-zoom="1"]')
    assert.notEqual(rot,await snap())
    await click('[data-zoom="0"]')
  }
  results.push([labels,paths])
  console.log(fallback,url.slice(-28),labels.length,paths.length)
  await p.close()
 }
 assert.deepEqual(...results)
}
}finally{await browser.close()}
