import assert from 'node:assert/strict'
import { reduce } from '@tzdm/editor/commands'
import { examples } from '../src/lessons.mjs'
import { initial, observe } from './audio.mjs'
import { geometry } from './geometry.mjs'
import { receivers, verifyExample } from './voltage.mjs'

const port = (p, address) => p.locator('#world [data-port="' + address + '"]')
const action = (p, name) => p.locator('#items').getByRole('button', { name, exact: typeof name === 'string' })
const saved = p => p.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v3')))
const close = p => p.keyboard.press('Escape')
const writes = (p, n) => p.waitForFunction(count => writes === count, n)

async function picker(p, address) {
  await port(p, address).press('Enter')
  await action(p, 'Choose jack').press('Enter')
}

async function checkSheet(p) {
  const stats = await p.evaluate(() => {
    const items = document.querySelector('#items'), focus = document.activeElement
    const visible = el => {
      const r = el.getBoundingClientRect()
      return r.width >= 44 && r.height >= 44 && el.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2))
    }
    return {
      focus: items.contains(focus) && visible(focus),
      panic: visible(document.querySelector('#panic')),
      overflow: Math.max(items.scrollWidth - items.clientWidth, document.documentElement.scrollWidth - innerWidth),
      small: [...items.querySelectorAll('button')].filter(n => n.offsetWidth < 44 || n.offsetHeight < 44).length,
    }
  })
  assert.deepEqual(stats, { focus: true, panic: true, overflow: 0, small: 0 })
}

export async function jackViews(p, url, capture, label) {
  await p.goto(url + '?lesson=01')
  await picker(p, 'source.sin')
  assert.equal(await p.locator('#items .route').count(), 1)
  assert.match(await p.innerText('#items :focus'), /tone.bias-cv/)
  await checkSheet(p)
  await capture(p, label + '-starter-jacks')
  await action(p, /^Unavailable IN/).tap()
  assert.match(await p.innerText('#items'), /1V\/OCT/)
  await action(p, /^Switch to OSC 3/).tap()
  await checkSheet(p)
  await capture(p, label + '-revision')
  await close(p)
  assert.equal(await port(p, 'source.pitch').count(), 0)
  await p.click('#lessons')
  await action(p, /^Patch lab/).tap()
  await port(p, 'source.pitch').waitFor()
  assert.equal(await saved(p), null)
  assert.equal(await p.innerText('#monitor'), 'source.tri')
  await capture(p, label + '-lab')
  for (const view of ['rack', 'diagram']) {
    await p.click('#' + view)
    await picker(p, 'source.sin')
    await checkSheet(p)
    const choices = await p.locator('#items .route span').allTextContents()
    assert.deepEqual(choices.sort(), ['filter.freq-cv', 'filter.in', 'mix.cv1', 'mix.in1', 'motion.sig',
      'source.pitch', 'split.a-in', 'split.b-in', 'tone.bias-cv', 'tone.fold-cv', 'tone.in'])
    await capture(p, label + '-lab-' + view)
    await close(p)
  }
}

async function compactPicker(p, url, capture, theme) {
  const cdp = await p.context().newCDPSession(p)
  for (const [width, height] of [[320, 320], [320, 390], [510, 320], [320, 510]]) {
    await p.setViewportSize({ width, height })
    await p.goto(url + '?lesson=01')
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 2 })
    await p.waitForFunction(() => visualViewport.scale === 2 && document.body.clientHeight === innerHeight / 2)
    await picker(p, 'source.sin')
    const point = await p.locator('#items .route:focus').evaluate(button => {
      const r = button.getBoundingClientRect(), x = r.x + r.width / 2, y = r.y + r.height / 2
      const targets = [document.querySelector('#panic'), document.querySelector('#close'), button]
      const visible = targets.every(el => {
        const b = el.getBoundingClientRect()
        return b.width >= 44 && b.height >= 44 && b.x >= 0 && b.right <= visualViewport.width &&
          b.top >= 0 && b.bottom <= visualViewport.height && [b.y + 1, b.bottom - 1].every(py =>
            el.contains(document.elementFromPoint(b.x + b.width / 2, py)))
      })
      return { x, y, visible }
    })
    await capture(p, 'jacks-zoom-' + theme + '-' + width + 'x' + height)
    assert(point.visible, width + '×' + height + ' · 200% jack action covered')
    await p.touchscreen.tap(point.x, point.y)
    await writes(p, 1)
    assert.deepEqual((await saved(p)).sound.cables.at(-1), { id: 'cable-3', from: 'source.sin', to: 'tone.bias-cv' })
    // This dedicated isolated page only contains this test's guest patch.
    await p.evaluate(() => {
      localStorage.removeItem('tzdm.playground.v3')
      localStorage.removeItem('tzdm.playground.project.v1')
    })
  }
}

async function change(p, url, capture) {
  await p.goto(url + '?lesson=01')
  await p.click('#power')
  await p.waitForFunction(() => window.trace?.peak > 0)
  await picker(p, 'source.sin')
  await action(p, /source.tri → tone.in/).click()
  await capture(p, 'jacks-replace')
  await action(p, 'Cancel').click()
  assert.deepEqual(await p.evaluate(() => [writes, trace.edits]), [0, 1])
  await action(p, /source.tri → tone.in/).click()
  await action(p, 'Replace driver').press('Enter')
  await writes(p, 1)
  assert.deepEqual((await saved(p)).sound.cables[0], { ...initial.sound.cables[0], from: 'source.sin' })
  assert.equal(await p.evaluate(() => trace.edits), 2)
  assert.equal(await p.getAttribute('#undo', 'title'), '1 to undo · 0 to redo')
  await p.click('#undo')
  await writes(p, 2)
  assert.deepEqual((await saved(p)).sound, initial.sound)
  await picker(p, 'tone.bias-cv')
  await action(p, /source.tri → tone.in/).click()
  await action(p, 'Move destination').click()
  await writes(p, 3)
  assert.deepEqual((await saved(p)).sound.cables[0], { ...initial.sound.cables[0], to: 'tone.bias-cv' })
  await port(p, 'source.tri').press('Shift+F10')
  await action(p, 'Move destination…').click()
  await action(p, /tone.in$/).click()
  await writes(p, 4)
  await p.click('#menu')
  await action(p, 'Lock cables').click()
  await port(p, 'source.sin').press('Enter')
  assert.match(await p.innerText('#items'), /Cables locked/)
  await capture(p, 'jacks-locked')
  await p.click('#close')
  await p.click('#menu')
  await action(p, 'Unlock cables').click()
  for (const [id, name] of [['source', 'OSC'], ['motion', 'AR']]) {
    await p.locator('#world [data-instance="' + id + '"] [data-ref="J1"]').press('Shift+F10')
    await action(p, new RegExp('^Switch to ' + name)).click()
    await action(p, 'Switch revision').click()
    await port(p, id === 'source' ? 'source.pitch' : 'motion.sig').waitFor()
  }
  await writes(p, 6)
  assert.deepEqual((await saved(p)).sound.cables, initial.sound.cables)
  await p.click('#undo')
  await writes(p, 7)
  assert.equal(await port(p, 'motion.sig').count(), 0)
  await p.click('#menu')
  await action(p, 'Redo').click()
  await writes(p, 8)
  assert.equal(await p.evaluate(() => trace.edits), 9)
  await p.click('#power')
  await p.goto(url)
  await port(p, 'motion.sig').waitFor()
  assert.equal(await p.innerText('#power'), 'Start')
  assert.equal(await p.evaluate(() => writes), 0)
}

async function performanceInput(p, url, capture) {
  let rack = examples[0].rack
  for (const id of ['source', 'motion']) rack = reduce(rack, { type: 'remove', id })
  rack = reduce(rack, { type: 'connect', start: '@test.cc1', end: 'split.a-in' })
  rack = reduce(rack, { type: 'connect', start: '@test.gate', end: 'split.b-in' })
  rack = reduce(rack, { type: 'monitor', address: 'split.a-out-1' })
  await p.goto(url)
  await p.click('#menu')
  await action(p, 'Open JSON').click()
  await p.setInputFiles('#file', { name: 'strip.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(rack)) })
  await p.locator('#keys').waitFor()
  const open = async () => { await p.click('#menu'); await action(p, 'Set CC1…').click() }
  await open()
  assert(await action(p, 'Send CC1').isDisabled())
  await close(p)
  await p.click('#power')
  await p.waitForFunction(() => window.trace?.windows.length >= 2)
  await p.locator('[data-note="60"]').press('Space')
  await p.waitForFunction(() => trace.events.at(-1)?.type === 'noteOff')
  await open()
  await p.getByLabel('CC1 value').fill('127')
  await action(p, 'Send CC1').click()
  await p.waitForFunction(() => trace.peak === Math.fround(.2))
  await capture(p, 'jacks-cc1')
  await action(p, 'Reset to 0').click()
  await p.waitForFunction(() => trace.peak === 0)
  await p.click('#panic')
  await open()
  assert(await action(p, 'Send CC1').isDisabled())
  assert.deepEqual(await p.evaluate(() => [writes, trace.edits]), [0, 1])
  await p.click('#power')
}

export async function jacks(browser, url, wasm, capture) {
  receivers(wasm)
  const errors = []
  async function run(fn, options = {}) {
    const p = await browser.newPage({ viewport: { width: 1440, height: 990 }, hasTouch: true, ...options })
    p.setDefaultTimeout(6000)
    p.on('pageerror', e => errors.push(e.message))
    await p.addInitScript(observe)
    try { await fn(p, url, capture) } finally { await p.close() }
    assert.deepEqual(errors, [])
  }
  for (const colorScheme of ['light', 'dark'])
    await run(p => compactPicker(p, url, capture, colorScheme), { colorScheme, deviceScaleFactor: 2 })
  await run(change)
  await run(performanceInput)
  await run(async p => {
    await p.goto(url)
    await p.click('#lessons')
    await action(p, /^One oscillator/).click()
    await port(p, 'motion.sig').waitFor()
    assert.equal(await geometry(p, examples[1].rack) <= 1, true)
    await capture(p, 'jacks-cross')
    await p.click('#power')
    await p.waitForFunction(() => window.trace?.windows.length >= 3)
    verifyExample(wasm, await p.evaluate(() => trace))
    await p.click('#panic')
    await p.waitForFunction(() => trace.peak === 0 && document.querySelector('#panic').textContent === 'Resume')
    await p.click('#power')
    assert.equal(await saved(p), null)
  })
  for (const colorScheme of ['light', 'dark']) for (const [width, height] of [[1440, 990], [390, 844], [320, 640], [844, 390]]) {
    await run(p => jackViews(p, url, capture, 'jacks-' + colorScheme + '-' + width),
      { viewport: { width, height }, colorScheme, deviceScaleFactor: width === 1440 ? 1 : 2 })
  }
}
