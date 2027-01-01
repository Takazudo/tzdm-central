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
  await page.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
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
  await reopened.goto(new URL('./', page.url()).href)
  const firstReload = await camera(reopened)
  await reopened.close()
  await page.bringToFront()
  await page.keyboard.press('Control+z')
  const undo = await camera(page)
  assert.deepEqual((await saved(page)).layout.rack, voice.layout.rack)
  await page.keyboard.press('Control+Shift+z')
  const redo = await camera(page)
  await page.goto(new URL('./', page.url()).href)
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
  await page.goto(new URL('./', page.url()).href)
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
async function heldEnter(page, second) {
  if (second) {
    await page.click('#lessons')
    await page.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
    await page.waitForSelector('[data-instance=mix]')
  }
  await page.click('#power')
  await page.waitForFunction(() => window.trace?.events.some(e => e.type === 'applied'))
  const note = page.locator('[data-note="60"]')
  if (second) {
    await note.focus()
    await page.keyboard.down('Space')
    await page.waitForFunction(() => trace.peak > 0 && trace.events.some(e => e.type === 'noteOn'))
  }
  const fold = page.locator('[data-param="tone.fold"]')
  const value = rack => rack.sound.modules.find(m => m.id === 'tone').params.fold
  const left = rack => rack.layout.rack.placements.find(p => p.id === 'tone').left
  await fold.press('ArrowRight')
  await page.waitForFunction(() => writes === 1 && trace.events.filter(e => e.type === 'applied').length === 2)
  const adjusted = await saved(page)
  assert(Math.abs(value(adjusted) - (second ? .46 : .29)) < 1e-9)
  await page.press('#menu', 'Enter')
  for (const name of ['Modules', /· tone ·/, 'Move']) await action(page, name).press('Enter')
  await hp(page).press('ArrowRight')
  await page.keyboard.down('Enter')
  await page.waitForFunction(() => writes === 2)
  const placed = await saved(page)
  assert.equal(left(placed), second ? 17 : 15)
  assert.deepEqual(placed.sound, adjusted.sound)
  const focus = await page.evaluate(() => document.activeElement.id)
  assert.equal(focus, 'menu')
  const history = await page.getAttribute('#undo', 'title')
  for (let i = 0; i < 4; i++) {
    if (i === 2) await page.keyboard.press('Shift')
    await page.waitForTimeout(i ? 65 : 400)
    await page.keyboard.down('Enter')
  }
  await page.keyboard.up('Enter')
  await page.waitForTimeout(100)
  const stats = await page.evaluate(() => ({
    writes, plans: trace.edits, events: trace.events.map(e => e.type),
    focus: document.activeElement.id, hidden: document.querySelector('#sheet').hidden,
    history: document.querySelector('#undo').title,
  }))
  // Release must immediately allow another deliberate activation, even
  // before any blur or power change can clear keyboard state.
  await page.keyboard.press('Enter')
  assert(await action(page, 'Undo').evaluate(b => document.activeElement === b))
  await page.click('#close')
  if (second) {
    assert.equal(await note.getAttribute('aria-pressed'), 'true')
    await page.keyboard.up('Space')
    await page.waitForFunction(() => trace.events.some(e => e.type === 'noteOff'))
  }
  await page.click('#power')
  const reopened = await page.context().newPage()
  await reopened.goto(new URL('./', page.url()).href)
  const restored = await saved(reopened)
  const displayed = Number(await reopened.getAttribute('[data-param="tone.fold"]', 'aria-valuenow'))
  console.log('Held Enter · lesson', second ? 2 : 1, stats, 'reloaded HP and FOLD', left(restored), displayed)
  assert.deepEqual(stats, { writes: 2, plans: 2,
    events: second ? ['applied', 'noteOn', 'applied'] : ['applied', 'applied'], focus, hidden: true, history })
  assert.deepEqual(restored, placed)
  assert.equal(displayed, value(placed))
  await reopened.close()
  await page.bringToFront()
  await page.focus('#menu')
  // A fresh press must activate the restored menu and a deliberate Undo.
  await page.keyboard.press('Enter')
  assert(await action(page, 'Undo').evaluate(b => document.activeElement === b))
  await page.keyboard.press('Enter')
  await page.waitForFunction(() => writes === 3)
  assert.deepEqual(await saved(page), adjusted)
  assert.equal(await page.evaluate(() => trace.edits), 2)
}

// Snapshot after the first activation, then exercise native key repeat on
// whichever control the sheet or dismissal put under the keyboard.
async function repeatAction(page, target, key = 'Enter', committed = false) {
  await target.focus()
  await page.keyboard.down(key)
  if (committed) await page.waitForSelector('#sheet', { state: 'hidden' })
  const snapshot = () => page.evaluate(() => ({
    writes, plans: window.trace?.edits, history: document.querySelector('#undo').title,
    sheet: document.querySelector('#sheet').hidden ? null : document.querySelector('#heading').textContent,
    focus: document.activeElement.id || document.activeElement.textContent,
  }))
  const before = await snapshot()
  for (let i = 0; i < 4; i++) {
    await page.waitForTimeout(i ? 70 : 400)
    await page.keyboard.down(key)
  }
  await page.keyboard.up(key)
  await page.waitForTimeout(100)
  return [before, await snapshot()]
}

async function heldCommand(page, name) {
  await page.click('#lessons')
  await page.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
  await page.waitForSelector('[data-instance=mix]')
  const modules = async () => {
    await page.press('#menu', 'Enter')
    await action(page, 'Modules').press('Enter')
  }
  // Remove a disconnected copy so the voice should keep playing.
  if (name === 'Remove module' || name === 'Unlock placement') {
    await modules()
    await action(page, /· tone ·/).press('Enter')
    if (name === 'Remove module') {
      await action(page, 'Duplicate').press('Enter')
      await action(page, 'Place module').press('Enter')
    } else await action(page, 'Lock placement').press('Enter')
  }
  await page.click('#power')
  await page.waitForFunction(() => window.trace?.events.some(e => e.type === 'applied'))
  await page.focus('[data-note="60"]')
  await page.keyboard.down('Space')
  await page.waitForFunction(() => trace.peak > 0)
  await page.press('[data-param="tone.fold"]', 'ArrowRight')
  await page.waitForFunction(() => trace.events.filter(e => e.type === 'applied').length === 2)
  const adjusted = await saved(page)
  const writes = await page.evaluate(() => window.writes)
  await modules()
  if (name === 'Remove module') {
    await action(page, /· module-1 ·/).press('Enter')
    await action(page, 'Remove…').press('Enter')
  } else if (name !== 'Add 84 HP row') await action(page, /· tone ·/).press('Enter')
  const [before, after] = await repeatAction(page, action(page, name), 'Enter', true)
  const rack = await saved(page)
  const fold = rack.sound.modules.find(m => m.id === 'tone').params.fold
  const plans = name === 'Remove module' ? 3 : 2
  console.log('Held', name, { before, after, fold })
  assert.deepEqual(after, before)
  assert.equal(after.focus, 'menu')
  assert.equal(after.writes, writes + 1)
  assert.equal(after.plans, plans)
  assert.equal(fold, .46)
  if (name === 'Remove module') assert(!rack.sound.modules.some(m => m.id === 'module-1'))
  else {
    assert.deepEqual(rack.sound, adjusted.sound)
    if (name === 'Add 84 HP row') assert.equal(rack.layout.rack.rows.length, 2)
    else assert.equal(rack.layout.rack.placements.find(p => p.id === 'tone').locked, name === 'Lock placement')
  }
  assert.equal(await page.getAttribute('[data-note="60"]', 'aria-pressed'), 'true')
  assert.deepEqual(await page.evaluate(() => trace.events.filter(e => e.type.startsWith('note')).map(e => e.type)), ['noteOn'])
  await page.keyboard.up('Space')
  await page.waitForFunction(() => trace.events.some(e => e.type === 'noteOff'))
  await page.click('#power')
  await page.goto(new URL('./', page.url()).href)
  assert.deepEqual(await saved(page), rack)
  assert.equal(Number(await page.getAttribute('[data-param="tone.fold"]', 'aria-valuenow')), .46)
}

async function heldNavigation(page) {
  const hold = async (target, key) => {
    const [before, after] = await repeatAction(page, target, key)
    assert.deepEqual(after, before)
  }
  await hold(page.locator('#menu'))
  await hold(action(page, 'Modules'))
  await hold(action(page, /· tone ·/))
  await hold(action(page, 'Remove…'))
  await hold(action(page, 'Keep'))
  await hold(action(page, 'Duplicate'))
  await hold(action(page, 'Before'))
  await hold(action(page, 'After'))
  await hold(page.locator('#close'))
  await hold(page.locator('#menu'), 'NumpadEnter')
  await hold(action(page, 'Add module'))
  await hold(action(page, /tzdm-fold/))
  assert.equal(await page.evaluate(() => writes), 0)
  await action(page, 'Place module').focus()
  await page.keyboard.down('NumpadEnter')
  await page.waitForFunction(() => writes === 1)
  await page.keyboard.press('Tab')
  assert(await page.locator('#stage:focus').count())
  await page.keyboard.press('Shift+Tab')
  assert(await page.locator('#menu:focus').count())
  await page.keyboard.down('NumpadEnter')
  await page.keyboard.up('NumpadEnter')
  assert(await page.isHidden('#sheet'))
  await page.keyboard.press('NumpadEnter')
  await hold(action(page, 'Undo'))
  assert.equal((await saved(page)).sound.modules.length, 3)
  await page.keyboard.press('Enter')
  await hold(action(page, 'Redo'))
  assert.equal((await saved(page)).sound.modules.length, 4)
  assert.equal(await page.evaluate(() => writes), 3)
}

async function removal(page) {
  const rack = structuredClone(voice)
  rack.sound.monitor = 'split.b-out-2'
  for (const [from, to] of [['source.sin', 'split.b-in'], ['split.b-out-1', 'tone.fold-cv'], ['split.a-out-3', 'tone.bias-cv']])
    rack.sound.cables.push({ id: 'extra-' + rack.sound.cables.length, from, to })
  validateRack(rack)
  await page.evaluate(r => localStorage.setItem('tzdm.playground.v3', JSON.stringify(r)), rack)
  await page.goto(new URL('./', page.url()).href)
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
  for (const check of [p => edge(p, false), p => edge(p, true), fit, keyboard, removal,
    p => heldEnter(p, false), p => heldEnter(p, true), heldNavigation,
    ...['Lock placement', 'Unlock placement', 'Add 84 HP row', 'Remove module'].map(name => p => heldCommand(p, name))]) {
    const viewport = check === removal ? { width: 844, height: 390 } : { width: 390, height: 844 }
    const context = await browser.newContext({ viewport, hasTouch: true })
    const page = await context.newPage()
    page.setDefaultTimeout(6500)
    page.on('pageerror', error => failures.push(error))
    try {
      await page.addInitScript(observe)
      await page.goto(url + '?lesson=01')
      await check(page)
    } catch (error) { failures.push(error) }
    finally { await context.close() }
  }
  assert.deepEqual(failures, [])
}
