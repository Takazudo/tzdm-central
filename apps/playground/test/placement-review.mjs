import assert from 'node:assert/strict'
import { validateRack } from '@tzdm/contracts/rack-v3'
import { voice, observe } from './audio.mjs'
import { geometry } from './geometry.mjs'

const action = (page, name) => page.locator('#items').getByRole('button', { name, exact: typeof name === 'string' })
const saved = page => page.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v3')))
const tone = '[data-instance=tone]'
const hp = page => page.getByLabel('Left HP')
async function move(page) {
  await page.click('#menu')
  await action(page, 'Modules').click()
  await action(page, /· tone ·/).click()
  await action(page, 'Move').click()
}
async function camera(page) {
  return page.evaluate(() => {
    const world = document.querySelector('#world')
    const r = world.getBoundingClientRect()
    const face = document.querySelector('[data-instance=tone]').getBoundingClientRect()
    const stage = document.querySelector('#stage').getBoundingClientRect()
    return { x: face.x, y: face.y, zoom: new DOMMatrix(getComputedStyle(world).transform).a / .45,
      visible: face.right > 0 && face.left < innerWidth && face.bottom > stage.top && face.top < stage.bottom,
      origin: r.x }
  })
}
async function edge(page, touch) {
  await page.click('#lessons')
  await page.locator('#items button').last().click()
  await page.waitForSelector('[data-instance=mix]')
  await page.click('#scale')
  const face = await page.locator(tone).boundingBox()
  const x = face.x + face.width / 2, y = face.y + 8
  const cdp = await page.context().newCDPSession(page)
  const send = (type, ...touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints })
  if (touch) {
    await send('touchStart', { x, y })
    await send('touchMove', { x: 379, y })
  } else {
    await page.mouse.move(x, y)
    await page.mouse.down()
    await page.mouse.move(379, y)
  }
  await page.waitForSelector('.ghost')
  // Leave the edge zone before release to stop automatic scrolling.
  await page.waitForFunction(() => document.querySelector('#world').getBoundingClientRect().x <= 300 - 75 * 5.08 * 4.5)
  const moveTo = x => touch ? send('touchMove', { x, y }) : page.mouse.move(x, y)
  await moveTo(250)
  await page.waitForTimeout(100)
  const end = (await camera(page)).origin + 75 * 5.08 * 4.5
  assert(end > 24 && end < 366)
  await moveTo(end)
  await page.waitForFunction(() => document.querySelector('#message').textContent.includes('72 HP'))
  const preview = await camera(page)
  if (touch) await send('touchEnd')
  else await page.mouse.up()
  await page.waitForFunction(() => writes === 1)
  const next = await saved(page)
  assert.equal(next.layout.rack.placements.find(p => p.id === 'tone').left, 72)
  assert.deepEqual(next.sound, voice.sound)
  const drop = await camera(page)
  await geometry(page, next)
  // Check the original autosave independently of later Undo/Redo writes.
  const reopened = await page.context().newPage()
  await reopened.goto(page.url())
  const firstReload = await camera(reopened)
  await reopened.close()
  await page.bringToFront()
  await page.keyboard.press('Control+z')
  const undo = await camera(page)
  assert.deepEqual((await saved(page)).layout.rack, voice.layout.rack)
  await page.keyboard.press('Control+Shift+z')
  const redo = await camera(page)
  await page.reload()
  const reload = await camera(page)
  console.log('edge', touch ? 'touch' : 'mouse', { preview, drop, undo, redo, reload })
  for (const point of [drop, firstReload, undo, redo, reload]) assert(point.visible)
  assert(Math.abs(firstReload.x - drop.x) < 1)
  assert(Math.abs(preview.x - drop.x) < 1 && Math.abs(redo.x - reload.x) < 1)
  assert.equal(drop.zoom, 1)
}
async function fit(page) {
  await page.click('#fit')
  await move(page)
  await hp(page).fill('74')
  await action(page, 'Place module').click()
  const placed = await camera(page)
  const rack = await saved(page)
  assert.equal(await page.evaluate(() => writes), 1)
  await page.reload()
  const reload = await camera(page)
  console.log('Fit HP 74', placed, rack.layout.cameras.rack, reload)
  assert(Math.abs(placed.zoom - rack.layout.cameras.rack.zoom) < .00001)
  assert(placed.visible && reload.visible && Math.abs(placed.x - reload.x) < 1)
}
async function keyboard(page) {
  await page.focus('#menu')
  await page.keyboard.press('Enter')
  for (const name of ['Modules', /· tone ·/, 'Move']) await action(page, name).press('Enter')
  await hp(page).press('ArrowRight')
  await page.keyboard.press('Enter')
  assert.equal((await saved(page)).layout.rack.placements.find(p => p.id === 'tone').left, 15)
  console.log('Enter focus', await page.evaluate(() => document.activeElement.textContent.slice(0, 20)))
  assert(await page.isHidden('#sheet'))
  assert(await page.locator('#menu:focus').count())
}
async function removal(page) {
  const rack = structuredClone(voice)
  rack.sound.monitor = 'split.b-out-2'
  for (const [from, to] of [['source.sin', 'split.b-in'], ['split.b-out-1', 'tone.fold-cv'], ['split.a-out-3', 'tone.bias-cv']])
    rack.sound.cables.push({ id: 'extra-' + rack.sound.cables.length, from, to })
  validateRack(rack)
  await page.evaluate(r => localStorage.setItem('tzdm.playground.v3', JSON.stringify(r)), rack)
  await page.reload()
  await page.click('#menu')
  await action(page, 'Modules').click()
  await action(page, /· split ·/).click()
  await action(page, 'Remove…').click()
  assert.equal(await page.locator('#items p').count(), 7)
  const visible = await action(page, 'Keep').evaluate(button => {
    const box = button.getBoundingClientRect()
    const sheet = document.querySelector('#sheet').getBoundingClientRect()
    return document.activeElement === button && box.bottom <= sheet.bottom &&
      box.top >= document.querySelector('.top').getBoundingClientRect().bottom
  })
  console.log('Keep focused and visible', visible)
  assert(visible)
}

export async function placementReview(browser, url) {
  const failures = []
  for (const check of [p => edge(p, false), p => edge(p, true), fit, keyboard, removal]) {
    const viewport = check === removal ? { width: 844, height: 390 } : { width: 390, height: 844 }
    const context = await browser.newContext({ viewport, hasTouch: true })
    const page = await context.newPage()
    page.setDefaultTimeout(6500)
    page.on('pageerror', error => failures.push(error))
    try {
      await page.addInitScript(observe)
      await page.goto(url)
      await check(page)
    } catch (error) { failures.push(error) }
    finally { await context.close() }
  }
  assert.deepEqual(failures, [])
}
