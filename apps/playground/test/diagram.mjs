import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { compilePhysicalRack } from '@tzdm/engine/compile-v3'
import { initial, voice, observe, replay } from './audio.mjs'
import { faultInjection, lifecycle } from './plugs.mjs'
import { capacityRack, paintTiming } from './placement.mjs'

const port = (p, id) => p.locator('[data-port="' + id + '"]')
const param = (p, id) => p.locator('[data-param="' + id + '"]')
const key = (p, n) => p.locator('[data-note="' + n + '"]')
const saved = p => p.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v3')))
const writes = (p, n) => p.waitForFunction(n => window.writes === n, n)
const action = (p, name) => p.locator('#items').getByRole('button', { name, exact: typeof name === 'string' })
const menu = async (p, name) => { await p.click('#menu'); await action(p, name).click() }
const centre = async node => {
  const r = await node.boundingBox()
  return { x: r.x + r.width / 2, y: r.y + r.height / 2 }
}
async function down(p, node) {
  const a = await centre(node)
  await p.mouse.move(a.x, a.y)
  await p.mouse.down()
  return a
}
async function drag(p, from, to) {
  await down(p, port(p, from))
  const b = await centre(port(p, to))
  await p.mouse.move(b.x, b.y, { steps: 6 })
  await p.mouse.up()
}
async function lesson2(p) {
  await p.click('#lessons')
  await action(p, /^02/).click()
  await p.locator('[data-instance=mix]').waitFor()
}
async function hold(p) {
  await p.click('#power')
  await p.waitForFunction(() => !document.querySelector('[data-note="60"]').disabled)
  await key(p, 60).focus()
  await p.keyboard.down('Space')
  await p.waitForFunction(() => trace.peak > 0)
}

// The browser runs the production worklet. Replay only its actual note
// receipts at their original frames in a second engine with no view changes.
function compare(wasm, { rate, events, windows, edits }) {
  assert.equal(edits, 1)
  assert.deepEqual(events.map(e => [e.type, e.note, e.generation]), [
    ['applied', undefined, 1], ['noteOn', 60, 1], ['noteOn', 72, 1], ['noteOff', 72, 1], ['noteOff', 60, 1],
  ])
  const api = new WebAssembly.Instance(wasm).exports
  const h = api.tzdm_create(rate)
  const ptr = api.tzdm_plan_buffer(h), plan = compilePhysicalRack(voice, 1)
  new Uint8Array(api.memory.buffer, ptr, plan.length).set(plan)
  assert.equal(api.tzdm_stage_physical_remap(h, ptr, plan.length), 0)
  const raw = new Float64Array(api.memory.buffer, api.tzdm_volts(h), 2048)
  const monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(h), 2048)
  let frame = 0, event = 1, pairs = 0, gaps = 0
  function render(end, packet) {
    while (frame < end) {
      while (events[event]?.frame === frame) {
        const e = events[event++]
        assert.equal(e.code, 0)
        const on = e.type === 'noteOn'
        assert.equal(on ? api.tzdm_note_on(h, 1, 0, e.owner, e.note, e.velocity)
          : api.tzdm_note_off(h, 1, 0, e.owner, e.note), 0)
      }
      const n = Math.min(2048, end - frame, (events[event]?.frame ?? Infinity) - frame)
      assert(n > 0)
      assert.equal(api.tzdm_render(h, n), 0)
      if (packet) for (let i = 0; i < n; i++) {
        const at = frame + i - packet.frame
        assert.equal(packet.raw[at], raw[i])
        assert.equal(packet.samples[at], monitor[i])
        pairs++
      }
      frame += n
    }
  }
  for (const w of windows) {
    gaps += (w.frame - frame) / w.samples.length
    render(w.frame)
    render(w.frame + w.samples.length, w)
  }
  api.tzdm_destroy(h)
  assert.equal(event, events.length)
  assert(frame > events.at(-1).frame + rate / 10)
  console.log('V 100 switches · no-switch replay', { rate, pairs, gaps, frames: events.map(e => e.frame) })
}

function countAudio() {
  window.contexts = []
  window.worklets = 0
  window.AudioContext = class extends AudioContext {
    constructor(...args) { super(...args); contexts.push(this) }
  }
  window.AudioWorkletNode = class extends AudioWorkletNode {
    constructor(...args) {
      super(...args)
      ++window.worklets
      window.probeDrops = 0
      this.port.addEventListener('message', ({ data }) => {
        if (data.type === 'probes') window.probeDrops = data.dropped
      })
    }
  }
}

async function continuity(p, wasm, capture) {
  await lesson2(p)
  await hold(p)
  await port(p, 'split.a-out-2').focus()
  await capture(p, 'V-held-rack')
  await p.click('#diagram')
  const selected = port(p, 'split.a-out-2')
  await selected.locator('.live').waitFor()
  assert.match(await selected.innerText(), /J3[\s\S]*mix.cv1[\s\S]*\+8\.000 V · \d+ ms/)
  assert.equal(await p.locator('.traced').getAttribute('data-cable'), 'cable-5')
  assert.equal(await p.locator('.counterpart').getAttribute('data-port'), 'mix.cv1')
  await capture(p, 'V-held-diagram')
  await p.click('#rack')
  for (let i = 0; i < 100; i++) {
    if (i === 28) { await key(p, 72).focus(); await p.keyboard.down('Enter') }
    if (i === 65) await p.keyboard.up('Enter')
    await p.keyboard.press('v')
    assert.equal(await p.locator('#views [aria-pressed=true]').getAttribute('id'), i % 2 ? 'rack' : 'diagram')
    assert.equal(await p.locator(':focus').getAttribute('data-port'), 'split.a-out-2')
    assert.equal(await key(p, 60).getAttribute('aria-pressed'), 'true')
  }
  await p.keyboard.up('Space')
  await p.waitForFunction(() => trace.events.at(-1)?.type === 'noteOff' && !trace.peak &&
    trace.windows.at(-1).frame > trace.events.at(-1).frame + trace.rate / 10)
  assert.deepEqual(await p.evaluate(() => [contexts.length, worklets, writes, trace.edits]), [1, 1, 0, 1])
  compare(wasm, await p.evaluate(() => trace))
  console.log('V held playback underruns', await p.evaluate(() => contexts[0].playbackStats?.underrunEvents))
  await p.click('#diagram')
  await selected.press('Shift+F10')
  await action(p, 'Follow mix.cv1').click()
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'mix.cv1')
  await p.click('#inspect')
  await action(p, 'Show in Rack').click()
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'mix.cv1')
  await p.click('#power')
  await p.waitForFunction(() => contexts[0].state === 'closed')
}

async function pending(p, wasm, capture) {
  await p.evaluate(faultInjection)
  await lesson2(p)
  await p.click('#diagram')
  assert.match(await port(p, 'split.b-in').innerText(), /normal a-in/)
  await drag(p, 'split.b-out-2', 'split.b-in')
  await writes(p, 1)
  assert.equal(await p.locator('.cycle').count(), 1)
  assert.doesNotMatch(await port(p, 'split.b-in').innerText(), /normal/)
  const old = await saved(p)
  await hold(p)
  await drag(p, 'source.tri', 'source.saw')
  await p.waitForFunction(() => window.refusal && document.querySelector('#message').textContent.includes('Graph refused'))
  assert.deepEqual(await p.evaluate(() => [refusal.code, refusal.generation, writes]), [1, 2, 1])
  assert.deepEqual(await saved(p), old)
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'source.tri')
  await p.click('#rack')
  await drag(p, 'split.b-out-2', 'split.b-out-3')
  await p.waitForFunction(() => !!window.acknowledge)
  await p.click('#diagram')
  assert.equal(await p.locator('[data-cable=cable-9] [data-plug]').first().getAttribute('data-plug'), 'split.b-out-2')
  assert.match(await p.innerText('#message'), /Applying/)
  assert.deepEqual(await saved(p), old)
  await capture(p, 'V-pending')
  await p.evaluate(() => acknowledge())
  await writes(p, 2)
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'split.b-out-3')
  assert.equal((await saved(p)).sound.cables.at(-1).from, 'split.b-out-3')
  await param(p, 'tone.fold').press('ArrowUp')
  await writes(p, 3)
  assert.equal((await saved(p)).sound.modules[3].params.fold, .46)
  await p.click('#rack')
  await p.keyboard.press('Control+z')
  await writes(p, 4)
  await p.keyboard.press('Control+z')
  await writes(p, 5)
  assert.deepEqual((await saved(p)).sound, old.sound)
  assert.equal(await key(p, 60).getAttribute('aria-pressed'), 'true')
  assert.deepEqual(await p.evaluate(() => [trace.edits, trace.events.map(e => e.generation)]), [6, [1, 1, 3, 4, 5, 6]])
  await p.keyboard.up('Space')
  await p.waitForFunction(() => trace.events.at(-1).type === 'noteOff')
  console.log('V processor refusal, pending rack → diagram, edit and two Undos · 5 writes · 6 plans including refusal')
}

async function audition(p, wasm, capture) {
  await p.click('#diagram')
  await p.click('#power')
  await p.waitForFunction(() => window.trace?.peak > 0)
  const patches = [initial]
  for (const target of ['source.hz', 'tone.fold']) {
    const index = await p.evaluate(() => trace.events.length)
    const a = await down(p, param(p, target))
    for (let i = 1; i <= 8; i++) {
      await p.mouse.move(a.x, a.y - i * 3)
      await p.waitForTimeout(125)
    }
    assert.equal(await p.evaluate(() => writes), patches.length - 1)
    const stats = replay(wasm, await p.evaluate(() => trace), patches, index)
    console.log('V before release', target, stats)
    await capture(p, 'V-' + target)
    await p.mouse.up()
    await writes(p, patches.length)
    patches.push(await saved(p))
  }
  const a = await down(p, param(p, 'tone.fold'))
  await p.mouse.move(a.x, a.y + 42, { steps: 5 })
  await p.keyboard.press('v')
  await p.mouse.up()
  await p.waitForSelector('#rack[aria-pressed=true]')
  await p.waitForFunction(() => trace.events.at(-1)?.type === 'cancelPreview')
  assert.equal(await p.locator(':focus').getAttribute('data-param'), 'tone.fold')
  assert.deepEqual(await p.evaluate(() => [trace.events.at(-1).code, trace.edits, writes]), [0, 3, 2])
  assert.deepEqual(await saved(p), patches[2])
  await p.click('#diagram')
  const hz = param(p, 'source.hz')
  await hz.press('Enter')
  await p.fill('#items input', '500 Hz')
  await p.keyboard.press('Enter')
  assert.match(await p.innerText('#problem'), /55 to 440/)
  await p.fill('#items input', '195 Hz')
  await p.keyboard.press('Enter')
  await writes(p, 3)
  await hz.press('Shift+ArrowUp')
  await writes(p, 4)
  assert(Math.abs(Number(await hz.getAttribute('aria-valuenow')) - 195 * 8 ** .001) < .00001)
  await hz.press('Delete')
  await writes(p, 5)
  assert.equal(await hz.getAttribute('aria-valuenow'), '110')
  await port(p, 'source.tri').focus()
  await port(p, 'source.tri').locator('.live').waitFor()
  await p.evaluate(() => { window.dropProbe = true })
  await p.waitForFunction(() => window.lostProbe && !document.querySelector('.volts.live'))
  await p.click('#panic')
  await p.waitForFunction(() => !trace.peak && document.querySelector('#panic').textContent === 'Resume')
}

async function layouts(p, wasm, capture) {
  await lesson2(p)
  await hold(p)
  await p.click('#scale')
  await p.locator('#stage').press('ArrowLeft')
  const transform = () => p.locator('#world').evaluate(n => n.style.transform)
  const original = await transform()
  await p.click('#diagram')
  await p.click('#scale')
  const head = p.locator('[data-instance=tone] .node-head')
  const origin = await down(p, head)
  await p.mouse.move(origin.x - 24, origin.y + 30, { steps: 7 })
  assert.equal(await p.locator('.ghost').count(), 1)
  assert.equal(await p.evaluate(() => writes), 0)
  await p.mouse.up()
  await writes(p, 1)
  const moved = await saved(p)
  const position = rack => rack.layout.diagram.positions.find(n => n.id === 'tone')
  assert.deepEqual(position(moved), { id: 'tone', x: 336, y: 350 })
  assert.deepEqual(moved.layout.rack, voice.layout.rack)
  assert.deepEqual(moved.sound, voice.sound)
  await head.press('Enter')
  await action(p, 'Move').press('Enter')
  await p.keyboard.press('ArrowRight')
  await p.keyboard.press('Shift+ArrowUp')
  await p.keyboard.press('Enter')
  await writes(p, 2)
  assert.deepEqual(position(await saved(p)), { id: 'tone', x: 346, y: 349 })
  await p.keyboard.press('Control+z')
  await writes(p, 3)
  assert.deepEqual(position(await saved(p)), position(moved))
  assert.equal(await p.evaluate(() => trace.edits), 1)
  assert.equal(await key(p, 60).getAttribute('aria-pressed'), 'true')
  await p.click('#out')
  const diagram = await transform()
  await p.click('#rack')
  await p.locator('[data-instance=tone]:focus').waitFor()
  assert.equal(await transform(), original)
  await p.click('#diagram')
  await p.locator('[data-instance=tone] .node-head:focus').waitFor()
  assert.equal(await transform(), diagram)
  await p.keyboard.up('Space')
  await p.click('#power')
  await param(p, 'tone.fold').press('Enter')
  await action(p, 'Macro binding').click()
  await action(p, /Macro 1/).click()
  await p.click('#monitor')
  await action(p, 'tone.out').click()
  await writes(p, 5)
  const bound = await saved(p)
  await head.click()
  await action(p, 'Remove…').click()
  assert.match(await p.innerText('#items'), /Deactivate tone.fold/)
  assert.match(await p.innerText('#items'), /Silence monitor/)
  await action(p, 'Remove module').click()
  await writes(p, 6)
  const removed = await saved(p)
  assert.equal(removed.sound.monitor, null)
  assert.equal(removed.bindings.macros[0].orphan, 'tone.fold')
  assert(!removed.layout.diagram.positions.some(n => n.id === 'tone'))
  await p.click('#rack')
  await p.keyboard.press('Control+z')
  await writes(p, 7)
  assert.deepEqual((await saved(p)).layout.diagram, bound.layout.diagram)
  await p.click('#diagram')
  await menu(p, 'Hide cables')
  await p.emulateMedia({ media: 'print' })
  assert.match(await p.innerText('#print'), /motion.env → split.a-in/)
  await p.emulateMedia({ media: 'screen' })
  const download = p.waitForEvent('download')
  await menu(p, 'Download JSON')
  const bytes = await readFile(await (await download).path())
  const file = JSON.parse(bytes)
  assert.deepEqual(file.bindings, bound.bindings)
  assert.deepEqual(file.sound, bound.sound)
  await p.reload()
  await menu(p, 'Open JSON')
  await p.setInputFiles('#file', { name: 'both.json', buffer: bytes, mimeType: 'application/json' })
  await p.locator('#sheet').waitFor({ state: 'hidden' })
  assert.equal(await transform(), original)
  await p.click('#diagram')
  assert.equal(await transform(), diagram)
  assert.equal(await p.evaluate(() => writes), 0)
  await menu(p, 'Add module')
  await p.fill('#items input', 'fold')
  await action(p, /tzdm-fold/).click()
  await p.keyboard.press('Enter')
  await writes(p, 1)
  const node = p.locator('[data-instance=module-1] .node-head')
  await node.press('Enter')
  await action(p, 'Duplicate').click()
  await p.keyboard.press('Enter')
  await writes(p, 2)
  await param(p, 'module-2.fold').press('ArrowUp')
  await writes(p, 3)
  const added = await saved(p)
  assert.notDeepEqual(added.sound.modules.at(-1).params, added.sound.modules.at(-2).params)
  await node.press('Enter')
  await action(p, 'Lock placement').click()
  await writes(p, 4)
  await node.press('Enter')
  assert(await action(p, 'Move').isDisabled())
  await capture(p, 'V-position-lock')
  console.log('V two camera round trip, independent pointer and keyboard moves, monitor, binding, removal, add, duplicate and lock')
}

async function capacity(p, wasm, capture) {
  await menu(p, 'Open JSON')
  await p.setInputFiles('#file', { name: 'full.json', buffer: Buffer.from(JSON.stringify(capacityRack())), mimeType: 'application/json' })
  await p.locator('[data-instance=unit-31]').waitFor()
  await p.click('#diagram')
  await p.click('#fit')
  assert.equal(await p.locator('.face').count(), 32)
  assert.equal(await p.locator('[data-cable]').count(), 64)
  assert(await p.evaluate(() => [...document.querySelectorAll('.face')].every(n => {
    const r = n.getBoundingClientRect()
    return r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight
  })))
  await capture(p, 'V-capacity')
  let underruns = 0, gaps = 0, receipts = 0, probeDrops = 0
  for (let i = 0; i < 10; i++) {
    await p.evaluate(() => { window.trace = null })
    await p.click('#power')
    await p.waitForFunction(i => contexts.length === i + 1 && window.trace?.windows.length >= 2, i)
    if (!i) {
      const head = p.locator('[data-instance=unit-14] .node-head')
      const a = await down(p, head)
      await p.mouse.move(a.x - 12, a.y)
      await p.waitForSelector('.ghost')
      await paintTiming(p, { x: a.x, y: a.y - 5 }, 'V')
      await p.press('#cancel', 'Enter')
      await p.mouse.up()
      assert.equal(await p.evaluate(() => writes), 0)
    }
    const stats = await p.evaluate(() => ({
      probeDrops: window.probeDrops,
      underruns: contexts.at(-1).playbackStats?.underrunEvents ?? NaN,
      receipts: trace.events.filter(e => e.type === 'applied').length,
      gaps: trace.windows.at(-1).frame / trace.windows[0].samples.length - trace.windows.length + 1,
    }))
    underruns += stats.underruns
    receipts += stats.receipts
    gaps += stats.gaps
    probeDrops += stats.probeDrops
    await p.click('#power')
    await p.waitForFunction(() => contexts.every(c => c.state === 'closed'))
  }
  assert.equal(receipts, 10)
  console.log('V 32/64, 10 closed contexts', { receipts, gaps, probeDrops, underruns })
}

async function matrix(p, wasm, capture) {
  const cdp = await p.context().newCDPSession(p)
  const send = (type, ...touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints })
  const theme = await p.evaluate(() => matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')
  const compare = async () => p.evaluate(() => {
    const root = document.documentElement
    const visible = n => {
      const r = n.getBoundingClientRect()
      const hit = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2)
      return n.contains(hit) && r.left >= 0 && r.right <= innerWidth && r.top >= 0 && r.bottom <= innerHeight
    }
    return root.scrollWidth <= innerWidth && root.scrollHeight <= innerHeight &&
      [...document.querySelectorAll('#panic,#power,#menu,#views button,[data-port],[data-param]')].every(visible)
  })
  for (const second of [false, true]) {
    if (second) await lesson2(p)
    await p.click('#rack')
    const references = () => p.evaluate(() => [...document.querySelectorAll('.face [data-ref]')].map(n =>
      [n.closest('.face').dataset.instance, n.dataset.ref, n.dataset.state, n.dataset.port, n.dataset.param]).sort())
    const rackParts = await references()
    await p.click('#diagram')
    assert.deepEqual(await references(), rackParts)
    for (const [width, height] of [[1440, 990], [1024, 768], [844, 390], [320, 640], [390, 844]]) {
      const label = 'V-' + theme + '-' + width + '-' + (second ? '02' : '01')
      await p.setViewportSize({ width, height })
      await p.click('#fit')
      assert(await compare(), label)
      await capture(p, label)
      await p.focus('[data-param="source.hz"]')
      await p.keyboard.press('Shift+F10')
      assert.equal(await p.getAttribute('#items input', 'aria-label'), 'TUNE in Hz')
      await p.click('#close')
      assert.equal(await p.locator(':focus').getAttribute('data-param'), 'source.hz')
      const a = await centre(param(p, 'source.hz'))
      const b = { x: a.x + 40, y: a.y }
      await send('touchStart', a)
      await send('touchStart', a, b)
      await send('touchMove', a, { x: b.x + 40, y: b.y })
      await send('touchEnd')
      assert.equal(await p.evaluate(() => writes), 0)
      await p.click('#fit')
    }
    await p.click('#scale')
    await p.locator('#stage').press('f')
    const hit = param(p, 'tone.fold')
    const a = await centre(hit)
    await send('touchStart', a)
    await p.waitForSelector('#sheet input')
    await send('touchEnd')
    await p.tap('#close')
    assert.equal(await p.evaluate(() => writes), 0)
  }
  await p.click('#fit')
  await p.tap('#menu')
  await action(p, 'Controls & jacks').tap()
  await action(p, /^split .*split.a-out-2/).tap()
  await action(p, 'Follow mix.cv1').tap()
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'mix.cv1')
  await p.tap('#fit')
  const start = await centre(port(p, 'source.tri')), end = await centre(port(p, 'source.saw'))
  await send('touchStart', start)
  await send('touchMove', end)
  await p.waitForSelector('.tether')
  await p.mouse.move(end.x, end.y)
  await p.mouse.down()
  await p.mouse.up()
  assert.equal(await p.locator('.tether').count(), 1)
  await send('touchCancel')
  assert.equal(await p.evaluate(() => writes), 0)
  await port(p, 'source.tri').tap()
  await port(p, 'source.saw').tap()
  await writes(p, 1)
  assert.equal((await saved(p)).sound.cables[5].from, 'source.saw')
  await p.keyboard.press('Control+z')
  await writes(p, 2)
  await p.tap('#rack')
  assert.deepEqual((await saved(p)).sound, voice.sound)
  await p.tap('#diagram')
  const head = p.locator('[data-instance=mix] .node-head')
  const h = await centre(head)
  await send('touchStart', h)
  await send('touchMove', { x: h.x - 20, y: h.y + 38 })
  await send('touchEnd')
  await writes(p, 3)
  assert.deepEqual((await saved(p)).layout.rack, voice.layout.rack)
  const old = await saved(p)
  const value = await centre(param(p, 'tone.fold'))
  await send('touchStart', value)
  await send('touchMove', { x: value.x, y: value.y - 20 })
  await send('touchEnd')
  await writes(p, 4)
  assert((await saved(p)).sound.modules[3].params.fold > old.sound.modules[3].params.fold)
  console.log('V matrix', theme, 'two lessons, five sizes, exact parts, focus, pinch, long press, touch routing, placement and control')
}

async function recovery(p, wasm, capture) {
  await p.click('#diagram')
  await p.route('**/engine.wasm', route => route.fulfill({ status: 404 }), { times: 1 })
  await p.click('#power')
  await p.getByRole('button', { name: 'Retry' }).click()
  await p.getByRole('button', { name: 'Resume' }).click()
  await p.waitForFunction(() => trace.peak > 0)
  await param(p, 'tone.fold').press('Enter')
  assert.match(await p.innerText('#items'), /Saved setting · 0.28 travel[\s\S]*Modulation at tone.fold-cv/)
  await p.locator('#items .live').waitFor()
  await p.click('#close')
  await p.click('#power')
  await p.waitForFunction(() => contexts.every(c => c.state === 'closed'))
  await menu(p, 'Help')
  assert.equal(await p.getAttribute('#items a', 'href'), '/docs/playground/#patch-book')
  await p.click('#close')
  await p.goto('about:blank')
  await p.goBack()
  assert.equal(await p.innerText('#power'), 'Start')
  await p.addInitScript(() => {
    Object.defineProperty(window, 'localStorage', { get() { throw Error('denied') } })
  })
  await p.reload()
  await p.click('#diagram')
  await param(p, 'tone.fold').press('ArrowUp')
  assert.match(await p.innerText('#message'), /Unsaved/)
  const download = p.waitForEvent('download')
  await menu(p, 'Download JSON')
  const file = JSON.parse(await readFile(await (await download).path()))
  assert(file.sound.modules[2].params.fold > .28)
  await p.click('#close')
  // CDP visual page scale is distinct from the patch zoom.
  const cdp = await p.context().newCDPSession(p)
  await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 2 })
  assert.equal(await p.evaluate(() => visualViewport.scale), 2)
  await capture(p, 'V-page-scale-200')
  await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 })
}

export async function diagramTests(browser, url, wasm, capture) {
  const errors = []
  const cases = [lifecycle, continuity, pending, audition, layouts, recovery, capacity, matrix]
  for (const [run, dark] of [...cases.map(run => [run, false]), [matrix, true]]) {
    const p = await browser.newPage({ viewport: { width: 1440, height: 990 }, hasTouch: true, locale: 'en-US',
      colorScheme: dark ? 'dark' : 'light', deviceScaleFactor: dark ? 2 : 1 })
    p.setDefaultTimeout(6000)
    p.on('pageerror', e => errors.push(e.message))
    await p.addInitScript(observe)
    await p.addInitScript(countAudio)
    await p.goto(url)
    if (run === lifecycle) {
      await p.click('#diagram')
      await lifecycle(p, (page, name) => capture(page, 'V-' + name))
    } else await run(p, wasm, capture)
    await p.close()
    assert.deepEqual(errors, [])
  }
}
