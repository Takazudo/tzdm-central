import { chromium } from 'playwright'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { lesson } from '../software/contracts/lesson.mjs'
import { migrateStudy } from '../software/contracts/patch.mjs'
import { voiceLesson } from '../software/contracts/voice-lesson.mjs'
import { descriptorFor } from '../software/contracts/rack-v2.mjs'
import { compareWindows } from '../software/web/test/voice.mjs'
import { variants } from '../software/contracts/variants.mjs'

// Observe the real route's processor receipts. The offline reference uses the
// same bytes served by the Worker and the actual context rate, never a timer.
function observeVoice() {
  const send = MessagePort.prototype.postMessage
  const commands = new Map()
  MessagePort.prototype.postMessage = function (data, ...args) {
    if (data?.type === 'noteOn' || data?.type === 'noteOff') commands.set(data.id, data)
    return send.call(this, data, ...args)
  }
  window.AudioWorkletNode = class extends AudioWorkletNode {
    constructor(context, name, options) {
      super(context, name, options)
      const trace = window.trace = { rate: context.sampleRate, actions: [], packets: [] }
      this.port.addEventListener('message', ({ data }) => {
        const { type, frame, id, generation, code } = data
        if (type === 'scope' && trace.packets.length < 96)
          trace.packets.push({ ...data, samples: [...data.samples], raw: [...data.raw] })
        if (type === 'applied') trace.actions.push({ type: 'edit', frame, revision: generation })
        if (type === 'noteOn' || type === 'noteOff') {
          const { owner, note, velocity } = commands.get(id)
          trace.actions.push({ type, frame, code, args: type === 'noteOn' ? [owner, note, velocity, 0] : [owner, note, 0] })
          commands.delete(id)
        }
      })
    }
  }
}

async function measureVoice(page) {
  const { error, counts } = await page.evaluate(({ panels, modules, cables, bindings }) => {
    const deltas = [document.documentElement.scrollWidth - innerWidth]
    function centre(node) {
      const r = node.getBoundingClientRect()
      return [r.x + r.width / 2, r.y + r.height / 2]
    }
    function compare([x, y], [a, b]) {
      deltas.push(Math.hypot(x - a, y - b))
    }
    const row = document.querySelector('.pg-row').getBoundingClientRect()
    const scale = row.height / 128.5
    const port = id => document.querySelector('[data-port="' + id + '"]')
    let left = 0, parts = 0
    for (const m of modules) {
      const face = document.querySelector('[data-instance="' + m.id + '"]')
      const panel = panels.find(p => p.id === m.variant)
      const box = face.getBoundingClientRect()
      compare([box.left, box.top], [row.left + left * scale, row.top])
      compare([box.width, box.height], [panel.w * scale, row.height])
      for (const [key, binding] of Object.entries(bindings[m.id])) {
        if (binding.kind === 'toggle') continue
        const id = m.id + '.' + key
        const hit = port(id) ?? face.querySelector('[data-param="' + id + '"]')
        const part = panel.parts.find(p => p.ref === binding.ref)
        const art = face.querySelector('[data-part="' + part.ref + '"]')
        const origin = [box.x + part.x * scale, box.y + part.y * scale]
        compare(centre(hit), origin)
        const matrix = art.getScreenCTM()
        compare([matrix.e, matrix.f], origin)
        if (part.kind === 'slider') {
          const range = document.querySelector('input[aria-label="' + id + '"]')
          compare(centre(art.querySelector('path')), [origin[0], origin[1] + (.5 - range.valueAsNumber) * 30 * scale])
        } else if (part.kind === 'trimmer') {
          const line = art.querySelector('path').getScreenCTM()
          const t = Number(document.querySelector('input[aria-label="' + id + '"]').getAttribute('aria-valuetext'))
          deltas.push(Math.abs(Math.atan2(line.b, line.a) * 180 / Math.PI - t * 140))
        }
        parts++
      }
      left += panel.w
    }
    compare([row.width, row.height], [200.9 * scale, 128.5 * scale])
    for (const { from, to } of cables) {
      const circles = document.querySelectorAll('.pg-wires [data-to="' + to + '"] circle')
      compare(centre(circles[0]), centre(port(from)))
      compare(centre(circles[2]), centre(port(to)))
    }
    return { error: Math.max(...deltas), counts: [parts, document.querySelectorAll('.pg-wires g').length] }
  }, { panels, ...voice.sound, bindings: Object.fromEntries(voice.sound.modules.map(m =>
    [m.id, descriptorFor(m.model, m.revision).variant.panel.bindings])) })
  assert.deepEqual(counts, [38, 8])
  assert.ok(error <= 2, 'R02 alignment or overflow ' + error)
  return error
}

const voice = voiceLesson.patch
const binary = await readFile('doc/dist/playground-audio/engine.wasm')
const wasm = await WebAssembly.compile(binary)
const panels = JSON.parse(await readFile('doc/src/components/panels.json'))
const families = new Set(panels.map(p => p.module))
const oneU = panels.filter(p => p.units === 1)
const browser = await chromium.launch({ executablePath: process.env.CHROME })
const url = 'http://127.0.0.1:8831/docs/playground/'
const preset = migrateStudy(lesson.patch)
try {
  const served = await fetch(new URL('/playground-audio/engine.wasm', url))
  assert.deepEqual(Buffer.from(await served.arrayBuffer()), binary)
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
      const undersized = await page.locator('.pg button:not(.pg-hit), .pg select, .pg-control input[type=range]').evaluateAll(nodes =>
        nodes.filter(node => {
          const { width, height } = node.getBoundingClientRect()
          return width && height && Math.min(width, height) < 44
        }).map(node => node.textContent || node.ariaLabel || node.tagName))
      assert.deepEqual(undersized, [], 'Touch controls outside the scaled panels')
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
    await page.addInitScript(observeVoice)
    await page.goto(url)
    await page.evaluate(() => document.fonts.ready)
    if (process.env.PLAYGROUND_CAPTURES) await page.screenshot({ path: process.env.PLAYGROUND_CAPTURES + '/' + width + '-' + colorScheme + '-opening.png' })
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
      const status = voice.sound.modules.some(m => m.variant === p.id) ? 'Playable here' : 'Reference'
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
    async function heldUnplug(tip, touch, voice) {
      const screenshot = await page.screenshot({ scale: 'css',
        path: process.env.PLAYGROUND_CAPTURES &&
          `${process.env.PLAYGROUND_CAPTURES}/${width}-${colorScheme}-${voice ? 'voice-' : ''}${touch ? 'touch' : 'mouse'}.png` })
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
      if (await target.evaluate(node => node.classList.contains('pg-unplug'))) await heldUnplug(b, touch, from === 'split.a-in')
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
    // Switch the real island, reusing the same page, transport and storage.
    await click('02 · One envelope, two jobs')
    await at('[data-instance=mix]').waitFor()
    assert.deepEqual(await saved(), voice)
    assert.equal(await at('.pg-face').count(), 6)
    assert.equal(await at('.pg-rail [data-port]').count(), 4)
    assert.equal(await at('.pg-control').count(), 13)
    assert.match(await at('.pg-editor').innerText(), /MODE · ASR · Linear/)
    const capture = async name => {
      if (process.env.PLAYGROUND_CAPTURES) {
        await page.evaluate(() => document.fonts.ready)
        await page.screenshot({ path: process.env.PLAYGROUND_CAPTURES + '/' + width + '-' + colorScheme + '-' + name + '.png' })
      }
    }
    const voiceErrors = [await measureVoice(page)]
    const scrolling = () => at('.pg-scroll').evaluate(n => n.scrollWidth > n.clientWidth)
    assert.equal(await scrolling(), width === 390)
    await click('+')
    for (const w of [799, 801, width]) {
      await page.setViewportSize({ ...viewport, width: w })
      voiceErrors.push(await measureVoice(page))
    }
    await at('.pg-stage').evaluate(n => n.scrollIntoView({ block: 'center' }))
    const touch = (type, point) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: point ? [point] : [] })
    if (width === 390) {
      // Swipe the bare rail, outside the jack and control hit areas.
      const rail = await at('.pg-scroll').boundingBox()
      const y = rail.y + 8
      await touch('touchStart', { x: rail.x + 280, y })
      for (const x of [230, 160, 100, 50]) await touch('touchMove', { x: rail.x + x, y })
      await touch('touchEnd')
      await page.waitForFunction(() => document.querySelector('.pg-scroll').scrollLeft > 40)
      voiceErrors.push(await measureVoice(page))
    }
    await click('Fit')
    assert.equal(await scrolling(), false)
    voiceErrors.push(await measureVoice(page))
    await at('.pg-stage').evaluate(n => n.scrollIntoView({ block: 'center' }))
    await capture('voice-fit')
    await click('Start audio')
    await at('canvas[data-frame]').waitFor()
    const rate = await page.evaluate(() => trace.rate)
    assert.match(await at('.pg-transport').innerText(), new RegExp(rate + ' Hz'))
    const windowAfter = async (seconds, sounding) => {
      const first = Number(await at('canvas').getAttribute('data-frame'))
      await page.waitForFunction(min => Number(document.querySelector('.pg canvas').dataset.frame) >= min,
        first + Math.ceil(seconds * rate))
      const peak = Number(await at('canvas').getAttribute('data-peak'))
      assert.ok(sounding ? peak >= .002 && peak <= .25 : peak === 0, 'unexpected monitor peak ' + peak)
    }
    const key = button('Note 60')
    const hold = async () => { await key.focus(); await page.keyboard.down('Space') }
    await windowAfter(.05, false)
    await hold()
    await windowAfter(.14, true)
    await page.locator('.pg').evaluate(n => n.scrollIntoView({ block: 'start' }))
    await capture('held')
    await page.keyboard.up('Space')
    await windowAfter(.23, false)
    await capture('released')
    const { actions, packets } = await page.evaluate(() => window.trace)
    assert.deepEqual(actions.map(a => a.type), ['edit', 'noteOn', 'noteOff'])
    assert.deepEqual(actions.slice(1).map(a => a.code), [0, 0])
    actions[0].rack = voice
    const pairs = compareWindows(wasm, rate, actions, packets)
    const [, on, off] = actions.map(a => a.frame)
    function rawPeak(start, end) {
      const peaks = packets.flatMap(p => p.raw.slice(Math.max(0, start - p.frame), Math.max(0, end - p.frame)))
      assert.ok(peaks.length, 'missing scope samples at ' + start)
      return peaks.reduce((peak, value) => Math.max(peak, Math.abs(value)), 0)
    }
    assert.equal(rawPeak(0, on), 0)
    assert.ok(rawPeak(on + Math.ceil(rate * .045), off) >= .05)
    assert.ok(rawPeak(off + 5, off + Math.floor(rate * .07)) >= .05)
    assert.equal(rawPeak(off + Math.ceil(rate * .11), Infinity), 0)
    console.log(width, colorScheme, 'voice max CSS px', Math.max(...voiceErrors), rate, 'Hz, note frames', on, off, pairs, 'raw/monitor pairs exact')
    const high = button('Note 72')
    const point = await centre(high)
    await touch('touchStart', point)
    await windowAfter(.14, true)
    await touch('touchCancel')
    await windowAfter(.23, false)
    // Independent pointer and keyboard owners, including a same-note overlap.
    await hold()
    const low = await centre(key)
    await page.mouse.move(low.x, low.y)
    await page.mouse.down()
    await page.keyboard.up('Space')
    await windowAfter(.23, true)
    await page.mouse.up()
    await windowAfter(.23, false)
    const monitor = at('select')
    await monitor.selectOption('filter.lp')
    await windowAfter(.18, true)
    await monitor.selectOption('mix.out')
    await windowAfter(.18, false)
    await hold()
    await windowAfter(.14, true)
    // Synchronous release on the same JS turn as a posted edit, both
    // accepted and refused. No render acknowledgement can have arrived.
    for (const refuse of [false, true]) {
      const n = await edits()
      const previous = await saved()
      await page.evaluate(refuse => {
        window.refuse = refuse
        document.querySelector('[data-param="filter.res"]').dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight' }))
        window.dispatchEvent(new KeyboardEvent('keyup', { key: ' ', code: 'Space' }))
      }, refuse)
      await page.keyboard.up('Space')
      await windowAfter(.23, false)
      assert.equal(await edits(), n + 1)
      if (refuse) {
        assert.deepEqual(await saved(), previous)
        await page.getByText(/Patch unchanged.*Graph refused/).waitFor()
      } else {
        assert.notDeepEqual(await saved(), previous)
        await click('Undo')
        await windowAfter(.1, false)
        await hold()
        await windowAfter(.14, true)
      }
    }
    await hold()
    await click('Panic')
    await button('Resume').waitFor()
    await windowAfter(.12, false)
    await click('Resume')
    await page.keyboard.up('Space')
    await windowAfter(.18, false)
    // Real jack changes, including the adapter and two identical OUT legends.
    const cableCount = n => page.waitForFunction(n => document.querySelectorAll('.pg-wires g').length === n, n)
    await hold()
    await windowAfter(.14, true)
    await port('motion.sig').press('Delete')
    await cableCount(7)
    await windowAfter(.18, false)
    await click('Undo')
    await cableCount(8)
    await windowAfter(.18, false)
    await page.keyboard.up('Space')
    await drag('split.a-in', button('Unplug'), width === 390)
    await cableCount(7)
    await click('Undo')
    await cableCount(8)
    await port('motion.sig').press('Delete')
    await cableCount(7)
    await port('motion.sig').press('Enter')
    await port('@test.gate').press('Space')
    await cableCount(8)
    await port('mix.cv1').press('Delete')
    await cableCount(7)
    const count = await edits()
    await drag('split.a-out-3', port('mix.cv1'), true, true)
    assert.equal(await edits(), count)
    await drag('split.a-out-3', port('mix.cv1'), width === 390)
    await cableCount(8)
    assert.equal(await edits(), count + 1)
    assert.deepEqual((await saved()).sound.cables.at(-1), { from: 'split.a-out-3', to: 'mix.cv1' })
    await port('mix.cv1').press('Delete')
    await cableCount(7)
    await port('mix.cv1').tap()
    await port('split.a-out-2').tap()
    await cableCount(8)
    assert.deepEqual((await saved()).sound.cables.at(-1), { from: 'split.a-out-2', to: 'mix.cv1' })
    await click('Lock cables')
    assert.ok(await port('@test.gate').isDisabled())
    await click('Unlock cables')
    await hold()
    await windowAfter(.14, true)
    await click('Reset patch')
    await page.keyboard.up('Space')
    assert.deepEqual(await saved(), voice)
    assert.equal(await key.getAttribute('aria-pressed'), 'false')
    assert.deepEqual(await page.evaluate(() => window.violations), [])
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
  // Opening and editing an old rack preserves its version and opaque metadata.
  const legacy = { ...preset, bindings: [{ id: 'tune', kind: 'macro', target: 'source.hz' }],
    view: { panX: 1, panY: 2, zoom: 1.25, positions: [{ id: 'source', x: 2, y: 3 }] } }
  await upload(Buffer.from(JSON.stringify(legacy)))
  await app.getByText('Patch opened.', { exact: true }).waitFor()
  await press('Edit in free rack')
  await press('Add AR')
  assert.equal((await rack()).version, 1)
  await press('Add AR ASR')
  const upgraded = await rack()
  assert.equal(upgraded.version, 2)
  assert.deepEqual(upgraded.view, legacy.view)
  assert.deepEqual(upgraded.bindings, legacy.bindings)
  assert.deepEqual(upgraded.sound.modules.slice(-2).map(m => m.fixed.mode), ['loop', 'asr'])
  await press('Undo')
  assert.equal((await rack()).version, 1)
  await press('02 · One envelope, two jobs')
  assert.deepEqual(await rack(), voice)
  await p.reload()
  await app.locator('[data-instance=mix]').waitFor()
  assert.deepEqual(await rack(), voice)
  const note = app.getByRole('button', { name: 'Note 72', exact: true })
  assert.ok(await note.isDisabled())
  for (const m of voice.sound.modules.slice(-2)) for (const [key, initial] of Object.entries(m.params)) {
    const addr = m.id + '.' + key
    await app.locator('[data-param="' + addr + '"]').press(initial === 1 ? 'ArrowDown' : 'ArrowUp')
    assert.notEqual((await rack()).sound.modules.find(n => n.id === m.id).params[key], initial)
    await measureVoice(p)
    await press('Undo')
  }
  // The shared art has centre detents and a 38 mm cutout around a
  // 30 mm stroke. Check the zero line and both ends in rendered SVG.
  for (const [addr, fraction] of [['mix.depth', .5], ['filter.depth', .5], ['tone.depth', .5],
      ['mix.level1', 1], ['mix.master', 0]]) {
    await app.getByRole('slider', { name: addr }).evaluate((n, value) => {
      n.value = value
      n.dispatchEvent(new Event('change'))
    }, fraction)
    await measureVoice(p)
    await press('Undo')
  }
  const pressNote = async () => {
    await note.focus()
    await p.keyboard.down('Enter')
    await p.waitForFunction(() => Number(document.querySelector('.pg canvas').dataset.peak) > .002)
  }
  await press('Start audio')
  await app.locator('canvas[data-frame]').waitFor()
  await pressNote()
  const [heldFile] = await Promise.all([p.waitForEvent('download'), press('Save JSON')])
  const data = await readFile(await heldFile.path())
  assert.deepEqual(JSON.parse(data), voice)
  assert.deepEqual(await rack(), voice)
  await upload(Buffer.from(JSON.stringify({ ...voice, held: [72] })))
  await app.getByText(/Patch unchanged/).waitFor()
  assert.equal(await note.getAttribute('aria-pressed'), 'true')
  await upload(data)
  await app.getByText('Patch opened.', { exact: true }).waitFor()
  assert.equal(await note.getAttribute('aria-pressed'), 'false')
  await p.waitForFunction(() => document.querySelector('.pg canvas').dataset.peak === '0')
  await p.keyboard.up('Enter')
  await pressNote()
  await p.evaluate(() => window.dispatchEvent(new Event('blur')))
  await p.keyboard.up('Enter')
  assert.ok(await note.isDisabled())
  await press('Start audio')
  await app.locator('canvas[data-frame]').waitFor()
  assert.equal(await app.locator('canvas').getAttribute('data-peak'), '0')
  await pressNote()
  await press('Edit in free rack')
  await press('→')
  await app.getByText('Moved source', { exact: true }).waitFor()
  assert.equal(await note.getAttribute('aria-pressed'), 'true')
  await press('Remove')
  await app.getByText(/Removed motion/).waitFor()
  await p.waitForFunction(() => document.querySelector('.pg canvas').dataset.peak === '0')
  await p.keyboard.up('Enter')
  await press('Undo')
  await app.getByText('Undid last edit.', { exact: true }).waitFor()
  await press('CC1 127')
  await app.getByText('Sent CC1 127', { exact: true }).waitFor()
  await press('CC1 0')
  await press('Reset patch')
  await app.getByRole('slider', { name: 'mix.master' }).press('ArrowDown')
  await press('Hide cables')
  await p.emulateMedia({ media: 'print' })
  await app.locator('.pg-wires g').first().waitFor()
  assert.equal(await app.locator('.pg-wires g').count(), 8)
  const paper = await app.locator('.pg-sheet').innerText()
  for (const { from, to } of voice.sound.cables) assert.ok(paper.includes(from + ' → ' + to))
  for (const m of voice.sound.modules) assert.ok(paper.includes(' · ' + m.id + ' · '))
  for (const label of ['40 HP', 'master 0.99', 'mode asr', 'depth 0.625', 'Monitor · mix.out', 'MIX4 CV 1 J6', 'B-MULT OUT J3'])
    assert.ok(paper.includes(label), label)
  const pdf = await p.pdf({ format: 'A4', printBackground: true,
    path: process.env.PLAYGROUND_CAPTURES && process.env.PLAYGROUND_CAPTURES + '/voice-sheet.pdf' })
  assert.ok(pdf.length > 5000)
  await p.emulateMedia({ media: 'screen' })
  await app.locator('.pg-wires g').first().waitFor({ state: 'detached' })
  await press('Start audio')
  await app.locator('canvas[data-frame]').waitFor()
  await pressNote()
  await press('01 · Folding a triangle')
  await p.keyboard.up('Enter')
  assert.deepEqual(await rack(), preset)
  assert.equal(await app.locator('.pg-face').count(), 3)
  assert.equal(await app.locator('canvas[data-frame]').count(), 0)
  console.log('Voice revision upgrade, controls, held save/import, blur, restart, reorder, deletion, undo and 40 HP print passed')
  await p.close()
  const unsupported = await browser.newPage()
  await unsupported.addInitScript(() => { window.AudioContext = undefined })
  await unsupported.goto(url)
  await unsupported.getByRole('button', { name: 'Start audio', exact: true }).click()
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
  assert.equal(await staticPage.locator('.pg .pv-hardware:visible').count(), 3)
  assert.equal(await staticPage.locator('.pg img[src]').count(), 3)
  assert.equal(await staticPage.getByText('Reading only.', { exact: true }).count(), 1)
  console.log('Home, controls, duplication, monitor, files, print, recovery, history and static lesson passed')
} finally { await browser.close() }
