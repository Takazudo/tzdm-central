import assert from 'node:assert/strict'
import { once } from 'node:events'
import { createInstance, descriptorFor } from '@tzdm/contracts/rack-v2'
import { openPatch, validateRack } from '@tzdm/contracts/rack-v3'
import { observe, voice } from './audio.mjs'
import { geometry } from './geometry.mjs'

const saved = p => p.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v3')))
const item = (p, name) => p.locator('#items').getByRole('button', { name, exact: typeof name === 'string' })
const act = (p, name) => item(p, name).click()
async function menu(p, name) {
  await p.click('#menu')
  await act(p, name)
}
async function drag(p, id, target) {
  const face = await p.locator('[data-instance="' + id + '"]').boundingBox()
  await p.mouse.move(face.x + face.width / 2, face.y + 5)
  await p.mouse.down()
  await p.mouse.move(target + face.width / 2, face.y + 5, { steps: 5 })
}
async function open(p, url, rack) {
  await p.addInitScript(observe)
  await p.addInitScript(data => localStorage.setItem('tzdm.playground.v3', JSON.stringify(data)), rack)
  await p.goto(url)
  await p.click('#fit')
}

export async function placementTests(browser, url) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 990 } })
  page.setDefaultTimeout(5000)
  const errors = []
  page.on('pageerror', e => errors.push(e.message))
  const rack = structuredClone(voice)
  rack.layout.cameras.diagram = { zoom: 2, panX: 14, panY: -36 }
  rack.bindings.macros.push({ slot: 1, target: 'tone.fold' })
  rack.sound.monitor = 'tone.out'
  validateRack(rack)
  await open(page, url, rack)
  await menu(page, 'Add module')
  await page.fill('#items input', 'fold')
  await act(page, /tzdm-fold/)
  await page.press('#items input', 'Enter')
  await page.focus('[data-param="module-1.fold"]')
  await page.keyboard.press('ArrowRight')
  await menu(page, 'Modules')
  await act(page, /module-1/)
  await act(page, 'Duplicate')
  await act(page, 'Place module')
  const before = await saved(page)
  const folds = before.sound.modules.filter(m => m.model === 'tzdm-fold')
  assert.equal(folds.length, 3)
  assert.deepEqual(folds[1].params, folds[2].params)
  assert.notDeepEqual(folds[0].params, folds[1].params)
  await page.click('#power')
  await page.waitForFunction(() => window.trace?.events.length)
  await page.focus('[data-note="60"]')
  await page.keyboard.down('Space')
  await page.waitForFunction(() => trace.peak > 0)
  const left = (await page.locator('[data-instance=source]').boundingBox()).x
  await drag(page, 'module-2', left)
  await page.waitForSelector('.ghost')
  assert.equal(await page.locator('.shifted').count(), 7)
  const during = await geometry(page, before)
  assert.deepEqual(await saved(page), before)
  await page.mouse.up()
  const next = await saved(page)
  assert.equal(next.layout.rack.placements.find(p => p.id === 'source').left, 6)
  assert.deepEqual(next.layout.diagram, before.layout.diagram)
  assert.deepEqual(next.layout.cameras.diagram, rack.layout.cameras.diagram)
  assert.deepEqual(next.sound, before.sound)
  assert.deepEqual(await page.evaluate(() => [trace.edits, trace.peak > 0, trace.events.map(e => e.type)]),
    [1, true, ['applied', 'noteOn']])
  console.log('R held reorder · zero new plans · max CSS px', Math.max(during, await geometry(page, next)))
  await page.click('#undo')
  assert.deepEqual(await saved(page), before)
  await menu(page, 'Modules')
  await act(page, /· source ·/)
  await act(page, 'Lock placement')
  const locked = await saved(page)
  await drag(page, 'module-2', left)
  await page.mouse.up()
  assert.deepEqual(await saved(page), locked)
  await menu(page, 'Modules')
  await act(page, /· tone ·/)
  await act(page, 'Remove…')
  assert.match(await page.innerText('#items'), /Deactivate tone.fold/)
  assert.match(await page.innerText('#items'), /Silence monitor/)
  await act(page, 'Remove module')
  await page.waitForSelector('[data-instance=tone]', { state: 'detached' })
  const removed = await saved(page)
  assert.equal(removed.sound.monitor, null)
  assert.equal(removed.bindings.macros[0].orphan, 'tone.fold')
  assert(!removed.sound.cables.some(c => [c.from, c.to].some(a => a.startsWith('tone.'))))
  await page.click('#undo')
  await page.waitForSelector('[data-instance=tone]')
  assert.deepEqual(await saved(page), locked)
  assert.equal(await page.getAttribute('[data-note="60"]', 'aria-pressed'), 'false')
  await page.keyboard.up('Space')
  await page.click('#power')
  await menu(page, 'Modules')
  await act(page, 'Add 84 HP row')
  await menu(page, 'Modules')
  await act(page, /module-2/)
  await act(page, 'Move')
  await page.selectOption('#items select:first-child', 'row-2')
  await page.fill('#items input', '83')
  assert(await item(page, 'Place module').isDisabled())
  await page.fill('#items input', '0')
  await page.press('#items input', 'ArrowRight')
  await page.press('#items input', 'Enter')
  const moved = await saved(page)
  assert.deepEqual(moved.layout.rack.placements.find(p => p.id === 'module-2'),
    { row: 'row-2', left: 1, id: 'module-2', locked: false })
  await geometry(page, moved)
  assert.deepEqual(errors, [])
  await page.close()
  await capacity(browser, url)
}

// The double RAF sweep includes sub-HP motion. Separately cross a slot
// boundary on every event and time Chromium dispatch to the end of the
// first main-thread Paint. Neither measure includes physical scanout.
export async function paintTiming(page, face, label = 'R') {
  const cdp = await page.context().newCDPSession(page)
  const events = []
  cdp.on('Tracing.dataCollected', ({ value }) => {
    for (const e of value) {
      if ((e.name === 'EventDispatch' && e.args.data?.type === 'pointermove') ||
          (e.name === 'Paint' && e.ph === 'X')) events.push(e)
    }
  })
  await cdp.send('Tracing.start', { categories: 'devtools.timeline', transferMode: 'ReportEvents' })
  try {
    for (let j = 0; j < 100; j++) await page.mouse.move(face.x - 40 - (j % 10) * 10, face.y + 5)
    await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))))
  } finally {
    const done = once(cdp, 'Tracing.tracingComplete')
    await cdp.send('Tracing.end')
    await done
    await cdp.detach()
  }
  const moves = events.filter(e => e.name === 'EventDispatch')
  const paints = events.filter(e => e.name === 'Paint').sort((a, b) => a.ts - b.ts)
  assert.equal(moves.length, 100)
  const times = moves.map(m => {
    const paint = paints.find(p => p.pid === m.pid && p.tid === m.tid && p.ts > m.ts)
    assert(paint, 'Missing Paint after pointermove')
    return (paint.ts + paint.dur - m.ts) / 1000
  }).sort((a, b) => a - b)
  console.log(label, '100/100 pointermove to Paint ms', { p95: times[94], max: times[99] })
  assert(Number.isFinite(times[94]) && times[94] <= 50,
    label + ' pointermove to Paint p95 must be finite and at most 50 ms, got ' + times[94] + ' ms')
}

export function capacityRack() {
  const modules = Array.from({ length: 32 }, (_, i) =>
    createInstance('unit-' + i, i < 8 ? 'tzdm-b-mult' : 'tzdm-fold', 1))
  const ports = group => modules.flatMap(m => descriptorFor(m.model, m.revision).slots[group]
    .filter(Boolean).map(key => m.id + '.' + key))
  const outputs = ports('outputs')
  const cables = ports('inputs').slice(0, 64).map((to, i) => ({ from: outputs[i], to }))
  const rack = structuredClone(openPatch(JSON.stringify({ format: 'tzdm.rack', version: 2,
    sound: { modules, cables, monitor: outputs[0] }, bindings: [] })).rack)
  rack.layout.rack.rows[0].hp = 180
  validateRack(rack)
  return rack
}

async function capacity(browser, url) {
  const rack = capacityRack()
  const page = await browser.newPage({ viewport: { width: 1440, height: 990 } })
  page.setDefaultTimeout(5000)
  await page.addInitScript(() => {
    window.contexts = []
    window.AudioContext = class extends AudioContext {
      constructor(...args) {
        super(...args)
        contexts.push(this)
      }
    }
  })
  await open(page, url, rack)
  assert.equal(await page.locator('.face').count(), 32)
  assert.equal(await page.locator('[data-cable]').count(), 64)
  const error = await geometry(page, rack)
  let gaps = 0, edits = 0, underruns = 0
  for (let i = 0; i < 10; i++) {
    await page.evaluate(() => { window.trace = null })
    await page.click('#power')
    await page.waitForFunction(i => contexts.length === i + 1 && window.trace?.windows.length >= 2 &&
      trace.events.some(e => e.type === 'applied'), i)
    if (!i) {
      const face = await page.locator('[data-instance="unit-10"]').boundingBox()
      await drag(page, 'unit-10', face.x - 25)
      await page.waitForSelector('.ghost')
      await page.evaluate(() => {
        window.times = []
        document.addEventListener('pointermove', e => {
          requestAnimationFrame(() => requestAnimationFrame(() => times.push(performance.now() - e.timeStamp)))
        })
      })
      for (let j = 0; j < 100; j++) await page.mouse.move(face.x - 40 - j % 30, face.y + 5)
      await page.waitForFunction(() => times.length === 100)
      console.log('R capacity max CSS px', error, '100 moves p95 ms (double RAF)', await page.evaluate(() => times.sort((a,b) => a-b)[94]))
      await paintTiming(page, face)
      assert.equal(await page.evaluate(() => trace.edits), 1)
      await page.press('#cancel', 'Enter')
      await page.mouse.up()
      await page.click('#scale')
      const mid = await page.locator('[data-instance="unit-20"]').boundingBox()
      const x = await page.locator('#world').evaluate(n => n.getBoundingClientRect().x)
      await drag(page, 'unit-20', 1435 - mid.width / 2)
      await page.waitForFunction(x => document.querySelector('#world').getBoundingClientRect().x < x - 10, x)
      await geometry(page, rack)
      await page.press('#cancel', 'Enter')
      await page.mouse.up()
      assert.equal(await page.locator('#world').evaluate(n => n.getBoundingClientRect().x), x)
    }
    const stats = await page.evaluate(() => contexts.at(-1).playbackStats?.underrunEvents)
    if (stats === undefined) underruns = NaN
    else underruns += stats
    const trace = await page.evaluate(() => window.trace)
    edits += trace.events.filter(e => e.type === 'applied').length
    for (const [j, w] of trace.windows.entries()) if (j)
      gaps += (w.frame - trace.windows[j - 1].frame) / w.samples.length - 1
    await page.click('#power')
    await page.waitForFunction(() => contexts.every(c => c.state === 'closed'))
  }
  assert.equal(edits, 10)
  console.log('R 10 closed contexts · edit acknowledgements', edits, 'scope window gaps', gaps, 'playback underruns', underruns)
  await page.close()
}
