import { chromium } from 'playwright'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { lesson } from '../software/contracts/lesson.mjs'
import { migrateStudy } from '../software/contracts/patch.mjs'
import { playable, variants } from '../software/contracts/variants.mjs'

const panels = JSON.parse(await readFile('doc/src/components/panels.json'))
const families = new Set(panels.map(p => p.module))
const oneU = panels.filter(p => p.units === 1)
const browser = await chromium.launch({ executablePath: process.env.CHROME })
const url = 'http://127.0.0.1:8831/docs/playground/'
const preset = migrateStudy(lesson.patch)
try {
  for (const path of ['/playground-audio/missing.wasm', '/software/web/worklet.mjs', '/docs/playground/missing/'])
    assert.equal((await fetch(new URL(path, url))).status, 404)
  for (const width of [1440, 390]) for (const colorScheme of ['light', 'dark']) {
    const viewport = { width, height: width === 390 ? 844 : 900 }
    const page = await browser.newPage({ viewport, colorScheme, hasTouch: true, locale: 'en-US' })
    page.setDefaultTimeout(12000)
    const errors = []
    page.on('pageerror', e => errors.push(e.message))
    await page.addInitScript(() => {
      window.edits = 0
      const send = MessagePort.prototype.postMessage
      MessagePort.prototype.postMessage = function (data, ...args) {
        if (data?.type === 'edit') {
          window.edits++
          if (window.refuse) {
            data.plan = new Uint8Array()
            window.refuse = false
          }
        }
        return send.call(this, data, ...args)
      }
    })
    const at = s => page.locator('.pg ' + s)
    const button = name => page.locator('.pg').getByRole('button', { name, exact: true })
    const click = name => button(name).click()
    const port = id => at('[data-port="' + id + '"]')
    const saved = () => page.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v1')))
    const edits = () => page.evaluate(() => window.edits)
    const waitFor = to => page.waitForFunction(to =>
      JSON.parse(localStorage.getItem('tzdm.playground.v1'))?.sound.cables.find(c => c.from === 'motion.env')?.to === (to || undefined), to)
    const centre = async locator => {
      const { x, y, width, height } = await locator.boundingBox()
      return { x: x + width / 2, y: y + height / 2 }
    }
    async function measure() {
      const error = await page.evaluate(variants => {
        const deltas = []
        for (const plug of document.querySelectorAll('.pg-wires g')) {
          const jack = document.querySelector('[data-port="' + plug.dataset.to + '"]')
          const face = jack.closest('.pg-face')
          const { x, y, width, height } = face.getBoundingClientRect()
          const panel = variants[face.dataset.model + '-3u'].panel
          const part = panel.bindings[plug.dataset.to.split('.')[1]]
          const c = plug.querySelectorAll('circle')[2].getBoundingClientRect()
          deltas.push(Math.abs(c.x + c.width / 2 - x - part.x * width / panel.width),
            Math.abs(c.y + c.height / 2 - y - part.y * height / panel.height),
            Math.abs(width - height * panel.width / panel.height))
        }
        return Math.max(...deltas, document.documentElement.scrollWidth - innerWidth)
      }, variants)
      assert.ok(error <= 2, 'error ' + error)
      return error
    }
    const audio = []
    page.on('response', r => {
      if (r.url().endsWith('/playground-audio/engine.wasm'))
        audio.push([r.url(), r.headers()['content-type'].split(';')[0]])
    })
    await page.addInitScript(() => {
      window.worklets = []
      window.violations = []
      const load = Worklet.prototype.addModule
      Worklet.prototype.addModule = function (path, ...args) {
        window.worklets.push(String(path))
        return load.call(this, path, ...args)
      }
      document.addEventListener('securitypolicyviolation', e => window.violations.push(e.violatedDirective))
    })
    await page.goto(url)
    const index = page.locator('.pg-index')
    const search = index.getByRole('searchbox')
    const one = index.getByRole('checkbox')
    const rows = index.locator('li:visible')
    await search.waitFor()
    assert.equal(await page.locator('[data-nav-category=project][aria-current=page]').count() > 0, true)
    assert.ok((await index.innerText()).includes(`${families.size} families · ${panels.length} panels · ${oneU.length} with a 1U alternative`))
    assert.equal(await rows.count(), families.size)
    for (const p of panels) {
      const row = rows.filter({ has: page.locator(`a[href="/docs/project/#${p.module}"]`) })
      const status = playable[p.module] === p.id ? 'Playable here' : 'Reference'
      assert.ok((await row.innerText()).includes(`${p.units}U · ${p.hp} HP · ${status}`))
    }
    await one.check()
    assert.equal(await rows.count(), oneU.length)
    await search.fill('  ENVELOPE ')
    assert.equal(await rows.count(), 0)
    assert.match(await index.getByRole('status').innerText(), /No matches/)
    await one.uncheck()
    assert.equal(await rows.count(), 1)
    await search.fill('')
    assert.equal(await rows.count(), families.size)
    assert.deepEqual(audio, [])
    assert.deepEqual(await page.evaluate(() => window.worklets), [])
    await click('Start audio')
    await at('canvas[data-frame]').waitFor()
    assert.deepEqual(audio, [[new URL('/playground-audio/engine.wasm', url).href, 'application/wasm']])
    const worklet = new URL('/playground-audio/worklet.js', url).href
    assert.deepEqual(await page.evaluate(() => window.worklets), [worklet])
    assert.match((await fetch(worklet)).headers.get('content-type'), /^(text|application)\/javascript/)
    assert.deepEqual(await page.evaluate(() => window.violations), [])
    const cdp = await page.context().newCDPSession(page)
    // Geometry alone passes when an ancestor clips the cable. Sample the
    // composited screenshot along the actual curve and on the plug sleeve.
    async function heldUnplug(tip, touch) {
      const screenshot = await page.screenshot({ scale: 'css',
        path: process.env.PLAYGROUND_CAPTURES &&
          `${process.env.PLAYGROUND_CAPTURES}/${width}-${colorScheme}-${touch ? 'touch' : 'mouse'}.png` })
      const result = await page.evaluate(async ({ png, tip }) => {
        const bitmap = await createImageBitmap(new Blob([Uint8Array.from(atob(png), c => c.charCodeAt(0))], { type: 'image/png' }))
        const ctx = new OffscreenCanvas(bitmap.width, bitmap.height).getContext('2d')
        ctx.drawImage(bitmap, 0, 0)
        const pixels = ctx.getImageData(0, 0, bitmap.width, bitmap.height).data
        const green = ({ x, y }) => {
          for (let i = Math.floor(x) - 2; i <= x + 2; i++) for (let j = Math.floor(y) - 2; j <= y + 2; j++) {
            const k = (j * bitmap.width + i) * 4
            if (pixels[k] < 155 && pixels[k + 1] > 180 && pixels[k + 2] > 120) return true
          }
          return false
        }
        const preview = document.querySelector('[data-to=preview]')
        const path = preview.querySelector('path')
        const point = d => path.getPointAtLength(d).matrixTransform(path.getScreenCTM())
        const centre = node => {
          const r = node.getBoundingClientRect()
          return new DOMPoint(r.x + r.width / 2, r.y + r.height / 2)
        }
        const jack = centre(document.querySelector('[data-port="motion.env"]'))
        const end = centre(preview.querySelectorAll('circle')[2])
        const length = path.getTotalLength()
        const missing = []
        for (let d = 3; d < length - 3; d += 1)
          if (!green(point(d))) missing.push(d)
        const sleeve = preview.querySelectorAll('circle')[2].getBoundingClientRect().width * .36
        return {
          error: Math.max(Math.hypot(end.x - tip.x, end.y - tip.y),
            Math.hypot(point(0).x - jack.x, point(0).y - jack.y)),
          hit: document.elementFromPoint(tip.x, tip.y).classList.contains('pg-unplug'),
          outside: tip.y > document.querySelector('.pg-scroll').getBoundingClientRect().bottom,
          visible: [-1, 1].every(sign => green({ x: tip.x + sign * sleeve, y: tip.y })),
          overflow: document.documentElement.scrollWidth - innerWidth, missing,
        }
      }, { png: screenshot.toString('base64'), tip })
      assert.ok(result.error <= 2 && result.hit && result.outside && result.visible && !result.overflow, JSON.stringify(result))
      assert.deepEqual(result.missing, [])
      errorsPx.push(result.error)
    }
    async function drag(from, target, touch = false, cancel = false) {
      await at('.pg-stage').evaluate(n => n.scrollIntoView({ block: 'center' }))
      const a = await centre(port(from)), b = await centre(target)
      const n = await edits(), previous = await saved()
      const send = (type, point) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: point ? [point] : [] })
      if (touch) {
        await send('touchStart', a)
        await send('touchMove', b)
      } else {
        await page.mouse.move(a.x, a.y)
        await page.mouse.down()
        await page.mouse.move(b.x, b.y, { steps: 5 })
      }
      await at('[data-to=preview]').waitFor()
      if (await target.evaluate(node => node.classList.contains('pg-unplug'))) await heldUnplug(b, touch)
      assert.equal(await edits(), n)
      assert.deepEqual(await saved(), previous)
      if (touch) await send(cancel ? 'touchCancel' : 'touchEnd')
      else await page.mouse.up()
      await at('[data-to=preview]').waitFor({ state: 'detached' })
    }
    const errorsPx = [await measure()]
    await drag('tone.fold-cv', port('tone.in'))
    await drag('tone.fold-cv', port('tone.bias-cv'), true, true)
    assert.equal(await edits(), 1)
    const peaks = []
    async function scope() {
      const frame = Number(await at('canvas').getAttribute('data-frame'))
      await page.waitForFunction(frame => Number(document.querySelector('.pg canvas').dataset.frame) > frame + 5000, frame)
      const peak = Number(await at('canvas').getAttribute('data-peak'))
      assert.ok(peak > 0 && peak <= .25)
      peaks.push(peak)
    }
    await scope()
    await drag('tone.fold-cv', port('tone.bias-cv'))
    await waitFor('tone.bias-cv')
    assert.equal(await edits(), 2)
    assert.match(await at('.pg-sheet').innerText(), /tone.bias-cv/)
    await scope()
    await drag('tone.bias-cv', button('Unplug'), true)
    await waitFor(null)
    assert.equal(await edits(), 3)
    await scope()
    await drag('tone.fold-cv', port('motion.env'), true)
    await waitFor('tone.fold-cv')
    const beforeUnplug = await edits()
    await drag('tone.fold-cv', button('Unplug'))
    await waitFor(null)
    assert.equal(await edits(), beforeUnplug + 1)
    await click('Undo')
    await waitFor('tone.fold-cv')
    await drag('motion.env', port('tone.bias-cv'))
    await page.waitForFunction(() => document.querySelectorAll('.pg-wires g').length === 3)
    await click('Undo')
    await page.waitForFunction(() => document.querySelectorAll('.pg-wires g').length === 2)
    const previous = await saved()
    await page.evaluate(() => { window.refuse = true })
    await drag('tone.fold-cv', port('tone.bias-cv'), true)
    await page.getByText(/Patch unchanged.*Graph refused/).waitFor()
    assert.deepEqual(await saved(), previous)
    await scope()
    await click('Hide cables')
    assert.equal(await at('.pg-wires g').count(), 0)
    await click('Show cables')
    await click('Lock cables')
    assert.ok(await port('motion.env').isDisabled())
    await click('Unlock cables')
    await click('+')
    errorsPx.push(await measure())
    for (const w of [799, 801, width]) {
      await page.setViewportSize({ ...viewport, width: w })
      errorsPx.push(await measure())
    }
    await click('Fit')
    await click('Stop')
    await port('tone.fold-cv').tap()
    await port('tone.bias-cv').tap()
    await waitFor('tone.bias-cv')
    await port('tone.bias-cv').press('Enter')
    await port('tone.fold-cv').press('Space')
    await waitFor('tone.fold-cv')
    console.log(width, colorScheme, 'max CSS px', Math.max(...errorsPx), 'monitor peaks', peaks)
    assert.deepEqual(errors, [])
    await page.close()
  }
  const p = await browser.newPage()
  p.setDefaultTimeout(12000)
  p.on('pageerror', e => console.error(e.message))
  const app = p.locator('.pg')
  const press = name => app.getByRole('button', { name, exact: true }).first().click()
  const rack = () => p.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v1')))
  const upload = buffer => app.locator('input[type=file]').setInputFiles({ name: 'rack.json', mimeType: 'application/json', buffer })
  await p.goto(new URL('/', url).href)
  await p.getByRole('link', { name: 'Play a first patch', exact: true }).click()
  await p.waitForURL(url)
  await press('Reset patch')
  assert.deepEqual(await rack(), preset)
  const fitWidth = (await app.locator('.pg-row').boundingBox()).width
  await press('Edit in free rack')
  await press('+')
  assert.ok((await app.locator('.pg-row').boundingBox()).width > fitWidth)
  await press('Reset patch')
  await app.getByText('Edit in free rack', { exact: true }).waitFor()
  assert.equal(await app.locator('.pg-module').count(), 0)
  assert.equal((await app.locator('.pg-row').boundingBox()).width, fitWidth)
  assert.ok(await app.getByRole('button', { name: 'Undo' }).isDisabled())

  const tune = app.getByRole('slider', { name: 'source.hz' })
  await p.evaluate(() => {
    window.writes = 0
    const save = Storage.prototype.setItem
    Storage.prototype.setItem = function (key, value) {
      if (key === 'tzdm.playground.v1') window.writes++
      return save.call(this, key, value)
    }
  })
  await tune.scrollIntoViewIfNeeded()
  const slider = await tune.boundingBox()
  const moveTo = t => p.mouse.move(slider.x + t * slider.width, slider.y + slider.height / 2, { steps: 4 })
  await moveTo(1 / 3)
  await p.mouse.down()
  await moveTo(.8)
  assert.notEqual(await tune.getAttribute('aria-valuetext'), '110 Hz')
  await p.keyboard.press('Escape')
  assert.equal(await tune.getAttribute('aria-valuetext'), '110 Hz')
  await p.keyboard.down('Shift')
  await moveTo(.7)
  await p.keyboard.up('Shift')
  await p.mouse.up()
  assert.equal(await p.evaluate(() => window.writes), 0)
  assert.ok(await tune.evaluate(n => n === document.activeElement))
  assert.equal(await tune.getAttribute('aria-valuetext'), '110 Hz')
  assert.deepEqual(await rack(), preset)
  assert.ok(await app.getByRole('button', { name: 'Undo' }).isDisabled())
  await p.keyboard.press('ArrowRight')
  assert.ok((await rack()).sound.modules[0].params.hz > 110)
  await press('Undo')
  for (const wave of ['SIN', 'SAW', 'PUL', 'TRI']) {
    await press(wave)
    assert.equal((await rack()).sound.cables.find(c => c.to === 'tone.in').from, 'source.' + wave.toLowerCase())
  }
  for (const m of preset.sound.modules) for (const key of Object.keys(m.params)) {
    const addr = m.id + '.' + key
    const range = app.getByRole('slider', { name: addr, exact: true })
    await range.press('Shift+ArrowRight')
    const setting = async () => (await rack()).sound.modules.find(item => item.id === m.id).params[key]
    assert.ok(await setting() > m.params[key])
    await press('Reset ' + addr)
    assert.equal(await setting(), m.params[key])
  }
  const hit = app.locator('[data-param="tone.fold"]')
  await hit.scrollIntoViewIfNeeded()
  const box = await hit.boundingBox()
  await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2)
  await p.mouse.down()
  await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2 - 28, { steps: 4 })
  await p.mouse.up()
  assert.equal((await rack()).sound.modules[2].params.fold, .48)
  await press('Undo')
  await press('Edit in free rack')
  await press('Duplicate')
  await app.getByRole('slider', { name: 'osc1.hz' }).press('ArrowUp')
  const copy = await rack()
  assert.equal(copy.sound.modules[0].params.hz, 110)
  assert.ok(copy.sound.modules[1].params.hz > 110)
  await press('→')
  assert.equal((await rack()).sound.modules[0].id, 'osc1')
  await app.locator('select').selectOption('osc1.pul')
  const [download] = await Promise.all([p.waitForEvent('download'), press('Save JSON')])
  const path = await download.path()
  const snapshot = JSON.parse(await readFile(path))
  assert.deepEqual(snapshot, await rack())
  await press('Remove')
  assert.equal((await rack()).sound.monitor, null)
  for (let i = 0; i < 3; i++) await press('Remove')
  assert.deepEqual((await rack()).sound, { modules: [], cables: [], monitor: null })
  await press('Add AR')
  await app.locator('input[type=file]').setInputFiles(path)
  await app.getByText('Patch opened.', { exact: true }).waitFor()
  assert.deepEqual(await rack(), snapshot)
  await p.reload()
  await app.locator('[data-instance=osc1]').waitFor()
  for (const invalid of [Buffer.from('{'), Buffer.alloc(32769)]) {
    await upload(invalid)
    await app.getByText(/Patch unchanged/).waitFor()
    assert.deepEqual(await rack(), snapshot)
  }
  await p.emulateMedia({ media: 'print' })
  assert.equal(await p.locator("header[data-header]:visible").count(), 0)
  assert.match(await app.locator('.pg-sheet').innerText(), /osc1.pul/)
  assert.ok((await p.pdf({ printBackground: true })).length > 5000)
  await p.emulateMedia({ media: 'screen' })
  await upload(Buffer.from(JSON.stringify(lesson.patch)))
  await app.getByText('Patch opened.', { exact: true }).waitFor()
  assert.deepEqual(await rack(), preset)
  await p.route('**/engine.wasm', route => route.abort(), { times: 1 })
  await press('Start audio')
  await press('Retry audio')
  await app.locator('canvas[data-frame]').waitFor()
  await p.keyboard.press('Escape')
  await press('Start audio')
  await press('Stop')
  await press('Start audio')
  await app.getByText(/^running/).waitFor()
  await p.goBack()
  await p.goForward()
  await app.getByText('Start audio').waitFor()
  await p.close()
  const unsupported = await browser.newPage()
  await unsupported.addInitScript(() => { window.AudioContext = undefined })
  await unsupported.goto(url)
  await unsupported.getByText('Start audio', { exact: true }).click()
  await unsupported.getByText('Retry audio').waitFor()
  await unsupported.close()
  const staticPage = await browser.newPage({ javaScriptEnabled: false })
  await staticPage.goto(url)
  assert.equal(await staticPage.locator('.pg-index li:visible').count(), families.size)
  assert.equal(await staticPage.locator('.pg-index input:visible').count(), 0)
  for (const id of ['lesson', 'sheet', 'patch-book', 'modules', 'hardware', 'software'])
    assert.equal(await staticPage.locator('#' + id).count(), 1)
  assert.match(await staticPage.locator('.pg').innerText(), /110 Hz/)
  assert.equal(await staticPage.locator('.pg-face').count(), 3)
  console.log('Home, controls, duplication, monitor, files, print, recovery, history and static lesson passed')
} finally { await browser.close() }
