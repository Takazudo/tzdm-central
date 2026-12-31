import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { compilePhysicalRack } from '@tzdm/engine/compile-v3'
import { initial, voice, observe, replay } from './audio.mjs'
import { faultInjection, lifecycle } from './plugs.mjs'
import { capacityRack, paintTiming } from './placement.mjs'

const port = (p, id) => p.locator('#world [data-port="' + id + '"]')
const param = (p, id) => p.locator('#world [data-param="' + id + '"]')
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
  await p.locator('#world [data-instance=mix]').waitFor()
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
function compare(wasm, { rate, events, windows, edits }, blocks) {
  const expected = new Float32Array(windows.at(-1).frame + windows.at(-1).samples.length)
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
      expected.set(monitor.subarray(0, n), frame)
      if (packet) for (let i = 0; i < n; i++) {
        const at = frame + i - packet.frame
        assert.equal(packet.raw[at], raw[i])
        assert.equal(packet.samples[at], monitor[i])
        pairs++
      }
      frame += n
    }
  }
  const scopeLosses = []
  for (const w of windows) {
    assert.equal(w.raw.length, w.samples.length)
    assert(w.frame >= frame && (w.frame - frame) % w.samples.length === 0)
    if (w.frame > frame) scopeLosses.push({ frame, missing: w.frame - frame,
      gapMs: (w.frame - frame) * 1000 / rate })
    gaps += (w.frame - frame) / w.samples.length
    render(w.frame)
    render(w.frame + w.samples.length, w)
  }
  api.tzdm_destroy(h)
  assert.equal(event, events.length)
  assert(frame > events.at(-1).frame + rate / 10)
  const monitorFrames = verifyMonitor(blocks, expected)
  assert.equal(monitorFrames, pairs + gaps * windows[0].samples.length)
  return { rate, pairs, scopeGaps: gaps, scopeLosses, monitorFrames, frames: events.map(e => e.frame) }
}

// Read Chromium's unconnected analyser output in the test process. The
// production node still connects directly to its original destination.
// Snapshot overlapping buffers against the context clock. A single origin
// must align every sample with the no-switch render, even when the UI drops
// a scope packet. Never trim, stitch by waveform, or re-align a later block.
function captureMonitor() {
  window.AudioWorkletNode = class extends AudioWorkletNode {
    constructor(context, ...args) {
      super(context, ...args)
      const tap = context.createAnalyser()
      tap.fftSize = 32768
      this.connect(tap)
      const blocks = []
      function sample() {
        const data = new Float32Array(tap.fftSize)
        const time = context.currentTime
        tap.getFloatTimeDomainData(data)
        if (context.currentTime === time)
          blocks.push({ end: Math.round(time * context.sampleRate), data })
      }
      const timer = setInterval(sample, 250 * tap.fftSize / context.sampleRate)
      window.finishMonitor = () => {
        clearInterval(timer)
        sample()
        return blocks
      }
    }
  }
}

function verifyMonitor(blocks, expected) {
  const first = expected.findIndex(v => v !== 0)
  assert(first > 0)
  const onset = blocks.find(b => b.data.some(v => v !== 0))
  assert(onset, 'No browser monitor signal')
  const origin = onset.end - onset.data.length + onset.data.findIndex(v => v !== 0) - first
  let observed = 0
  for (const { end, data } of blocks) {
    const start = end - origin - data.length
    assert(start <= observed, 'Missing analyser samples at ' + observed)
    for (let i = Math.max(0, -start); i < data.length && start + i < expected.length; i++) {
      assert.equal(data[i], expected[start + i], 'monitor frame ' + (start + i))
      observed = Math.max(observed, start + i + 1)
    }
  }
  assert.equal(observed, expected.length)
  return observed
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
      // Capacity spans ten worklets. Keep late messages with their original
      // context, even after the next worklet has started.
      const run = window.capacityRun
      const stream = run ? run.attach(this.context, args[2]?.processorOptions?.session) : window
      stream.probeDrops = 0
      stream.probeLosses = []
      window.selections = 0
      this.port.addEventListener('message', ({ data }) => {
        if (run && data.type === 'applied') {
          const { frame, generation, abi, physical } = data
          stream.receipts.push({ frame, generation, abi, physical })
          run.sample('applied', this.context)
        }
        if (run && (data.type === 'probes' || data.type === 'selectProbes')) {
          run.probe(stream, data)
        } else if (data.type === 'probes' && data.dropped > stream.probeDrops) {
          const missing = data.dropped - stream.probeDrops
          stream.probeLosses.push({ nextFrame: data.frame, missing, gapMs: missing * data.frames * 1000 / data.sampleRate })
          stream.probeDrops = data.dropped
        }
        if (data.type === 'selectProbes') ++window.selections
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
  assert.equal(await p.locator('#world .traced').getAttribute('data-cable'), 'cable-5')
  assert.equal(await p.locator('#world .counterpart').getAttribute('data-port'), 'mix.cv1')
  await capture(p, 'V-held-diagram')
  const jack = await selected.elementHandle()
  await p.click('#rack')
  await playSequence(p, wasm, '100 switches', true)
  assert(await jack.evaluate(n => {
    n.focus()
    return n.isConnected && n.closest('[inert]') !== null && document.activeElement !== n
  }), 'Retained Diagram must be inert when Rack owns the stage')
  assert.equal(await p.evaluate(() => selections), 1, 'view changes restarted the selected probes')
  await p.click('#diagram')
  assert(await jack.evaluate(n => n === document.activeElement))
  await jack.dispose()
  await selected.press('Shift+F10')
  await action(p, 'Follow mix.cv1').click()
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'mix.cv1')
  await p.click('#inspect')
  await action(p, 'Show in Rack').click()
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'mix.cv1')
  await p.click('#power')
  await p.waitForFunction(() => contexts[0].state === 'closed')
}

async function playSequence(p, wasm, label, switching, interval = 0) {
  const start = performance.now()
  for (let i = 0; i < 100; i++) {
    if (i === 28) { await key(p, 72).focus(); await p.keyboard.down('Enter') }
    if (i === 65) await p.keyboard.up('Enter')
    if (!switching && i === 28) await port(p, 'split.a-out-2').focus()
    await p.keyboard.press(switching ? 'v' : 'q')
    const expected = switching && i % 2 === 0 ? 'diagram' : 'rack'
    assert.equal(await p.locator('#views [aria-pressed=true]').getAttribute('id'), expected)
    assert.equal(await p.locator(':focus').getAttribute('data-port'), 'split.a-out-2')
    assert.equal(await key(p, 60).getAttribute('aria-pressed'), 'true')
    const remaining = start + (i + 1) * interval - performance.now()
    if (remaining > 0) await p.waitForTimeout(remaining)
  }
  await p.keyboard.up('Space')
  const invocation = crypto.randomUUID()
  try {
    await p.waitForFunction(invocation => {
      const released = trace.events.at(-1)?.type === 'noteOff' && !trace.peak &&
        trace.windows.at(-1).frame > trace.events.at(-1).frame + trace.rate / 10
      if (released) return released

      // Attempt replacement first. Even this assignment can fail or be ignored.
      try {
        const sample = window.lastReleasePoll = { invocation, status: 'capture unavailable' }
        const browserMs = performance.now()
        const event = trace.events.at(-1)
        const { peak, rate, windows } = trace
        const frame = windows?.at(-1)?.frame
        const threshold = Number.isFinite(event?.frame) && Number.isFinite(rate) ? event.frame + rate / 10 : null
        const comparable = Number.isFinite(frame) && Number.isFinite(threshold)
        const number = value => {
          if (value == null) return 'missing'
          if (typeof value !== 'number') return 'invalid ' + typeof value
          return Number.isFinite(value) ? value : String(value)
        }
        const noteOff = event?.type === 'noteOff'
        Object.assign(sample, {
          browserMs, eventType: event?.type ?? 'missing', eventId: number(event?.id),
          generation: number(event?.generation), eventFrame: number(event?.frame),
          peak: number(peak), peakType: typeof peak,
          peakState: peak == null ? 'missing' : typeof peak !== 'number' ? 'invalid' :
            !Number.isFinite(peak) ? 'nonfinite' : peak === 0 ? 'zero' : 'nonzero',
          rate: number(rate),
          retained: number(windows?.length), lastRetainedFrame: number(frame), threshold: number(threshold),
          margin: comparable ? number(frame - threshold) : null, equal: comparable ? frame === threshold : null,
          noteOff, peakFalsy: !peak, afterThreshold: comparable ? frame > threshold : null,
          lastTermEvaluated: !noteOff ? 'noteOff' : peak ? 'peakFalsy' : 'afterThreshold',
          status: 'recorded false poll',
        })
      } catch { /* A diagnostic read must never change the predicate result. */ }
      return released
    }, invocation)
  } catch (error) {
    if (error?.name === 'TimeoutError') {
      let evidence
      try {
        evidence = await p.evaluate(invocation => {
          const sample = window.lastReleasePoll
          const readAtMs = performance.now()
          if (!sample || sample.invocation !== invocation)
            return { readAtMs, status: sample ? 'different invocation' : 'no sample' }
          // Matching the invocation does not prove a later slot write succeeded.
          return { ...sample, readAtMs, freshness: 'unverified · a later false poll may have failed to store' }
        }, invocation)
      } catch { evidence = { status: 'page read unavailable' } }
      try {
        console.error('V release timeout', { label, switching, interval, invocation, ...evidence })
      } catch {
        try { console.log('V release timeout · logging unavailable', label, invocation) } catch { /* best effort */ }
      }
    }
    throw error
  }
  assert.deepEqual(await p.evaluate(() => [contexts.length, worklets, writes, trace.edits]), [1, 1, 0, 1])
  const { recording, blocks, stats } = await p.evaluate(() => ({
    recording: trace, blocks: finishMonitor(),
    stats: { underruns: contexts[0].playbackStats?.underrunEvents, probeDrops, probeLosses,
      contexts: contexts.length, worklets, writes, plans: trace.edits, generation: trace.events.at(-1).generation },
  }))
  const result = compare(wasm, recording, blocks)
  console.log('V', label, '· offline replay', { ...result, ...stats })
  // The analyser must account for every output frame, including all gaps
  // in the single-credit scope stream. Also reject any device underrun.
  assert.equal(stats.underruns, 0, label + ' playback underruns')
}

async function paced(p, wasm, capture, t) {
  // Matching input cadence and note ownership in fresh documents.
  // The control sends an unbound key. The original unpaced run stays above.
  for (const switching of [false, true]) {
    if (switching) await p.reload()
    await lesson2(p)
    await hold(p)
    await port(p, 'split.a-out-2').focus()
    const label = switching ? 'paced 100 switches' : 'paced no-switch control'
    await t.test(label, () => playSequence(p, wasm, label, switching, 38))
    await p.click('#power')
    await p.waitForFunction(() => contexts[0].state === 'closed')
  }
}

async function heldActivation(p) {
  await lesson2(p)
  await p.click('#power')
  await p.waitForFunction(() => !document.querySelector('[data-note="60"]').disabled)
  const j3 = port(p, 'split.a-out-2'), j4 = port(p, 'split.a-out-3')
  for (const keyName of ['Enter', 'Space']) {
    await j3.press('Enter')
    await p.locator('#sheet.choosing').waitFor()
    await p.click('#close')
    await p.keyboard.press('f')
    await key(p, 72).focus()
    await p.keyboard.press('Shift+Tab')
    assert.equal(await p.locator(':focus').getAttribute('data-note'), '60')
    await p.keyboard.down(keyName)
    await p.waitForFunction(() => trace.peak > 0)
    await p.click('#diagram')
    assert.equal(await p.locator(':focus').getAttribute('data-port'), 'split.a-out-2')
    await p.keyboard.down(keyName)
    const armed = await p.isVisible('#sheet')
    await p.keyboard.up(keyName)
    await p.waitForFunction(() => trace.events.at(-1)?.type === 'noteOff')
    await j4.tap()
    await p.waitForFunction(() => !document.querySelector('#sheet').hidden || window.writes)
    assert.deepEqual([armed, await p.isVisible('#sheet.choosing'), ...await p.evaluate(() => [writes, trace.edits])],
      [false, true, 0, 1], keyName + ' must not lift the previous end')
    await p.click('#close')
    await p.click('#rack')
  }
  // A fresh, intentional activation must still arm the original end.
  await j3.press('Enter')
  await action(p, 'Choose jack').press('Enter')
  await action(p, /split.a-out-3/).press('Enter')
  await writes(p, 1)
  assert.equal((await saved(p)).sound.cables.find(c => c.id === 'cable-5').from, 'split.a-out-3')
  assert.deepEqual(await p.evaluate(() => trace.events.map(e => e.type)),
    ['applied', 'noteOn', 'noteOff', 'noteOn', 'noteOff', 'applied'])
  await p.click('#power')
  console.log('V held Enter and Space across note → view → jack, then deliberate keyboard reroute')
}

async function rejectedPan(p, from) {
  const to = from === 'rack' ? 'diagram' : 'rack'
  await p.evaluate(faultInjection, true)
  await lesson2(p)
  const transform = () => p.locator('#world').evaluate(n => n.style.transform)
  await p.click('#' + to)
  await p.click('#fit')
  await p.click('#out')
  const other = await transform()
  await p.click('#' + from)
  await p.click('#scale')
  await p.click('#in')
  await p.click('#in')
  await hold(p)
  await port(p, 'source.tri').focus()
  const original = await transform()
  const undo = await p.getAttribute('#undo', 'title')
  await down(p, port(p, 'source.tri'))
  await p.mouse.move(1438, 330, { steps: 4 })
  await p.waitForFunction(previous => document.querySelector('#world').style.transform !== previous, original)
  const b = await centre(port(p, 'source.saw'))
  await p.mouse.move(b.x, b.y)
  await p.mouse.up()
  await p.waitForFunction(() => !!window.rejectEdit)
  assert.notEqual(await transform(), original)
  await p.click('#' + to)
  assert.equal(await transform(), other)
  assert.match(await p.innerText('#message'), /Applying/)
  await p.evaluate(() => rejectEdit())
  await p.waitForFunction(() => document.querySelector('#message').textContent.includes('Graph refused'))
  const after = await transform()
  await p.click('#' + from)
  assert.deepEqual([after, await transform()], [other, original], from + ' edge-scroll rollback')
  assert.equal(await p.getAttribute('#undo', 'title'), undo)
  assert.equal(await saved(p), null)
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'source.tri')
  assert.equal(await key(p, 60).getAttribute('aria-pressed'), 'true')
  await p.keyboard.up('Space')
  await p.waitForFunction(() => trace.events.at(-1)?.type === 'noteOff')
  assert.deepEqual(await p.evaluate(() => [refusal.generation, refusal.code, writes, trace.edits, trace.events.map(e => e.generation)]),
    [2, 1, 0, 2, [1, 1, 1]])
  await p.click('#power')
  console.log('V delayed generation 2 refusal restored ' + from + ' only')
}
async function rackRefusal(p) { await rejectedPan(p, 'rack') }
async function diagramRefusal(p) { await rejectedPan(p, 'diagram') }

async function titleFocus(p) {
  await p.click('#diagram')
  for (const [width, height] of [[1440, 990], [320, 640], [844, 390]]) {
    await p.setViewportSize({ width, height })
    await p.click('#fit')
    await p.focus('#stage')
    const head = p.locator('#world [data-instance=source] .node-head')
    for (let i = 0; i < 5; i++) await p.keyboard.press('Tab')
    assert(await head.evaluate(n => n === document.activeElement))
    for (const k of ['Enter', 'Enter', 'ArrowRight', 'Enter']) await p.keyboard.press(k)
    await p.locator('#sheet').waitFor({ state: 'hidden' })
    assert(await head.evaluate(n => {
      const r = n.getBoundingClientRect()
      return n === document.activeElement && n.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2))
    }), 'Lost node title at ' + width)
    await p.keyboard.press('Enter')
    await action(p, 'Move').waitFor()
    await p.keyboard.press('Escape')
    assert(await head.evaluate(n => n === document.activeElement))
  }
  assert.equal(await p.evaluate(() => writes), 3)
  console.log('V Tab, keyboard move, reopen and dismiss retain node focus at all three sizes')
}

async function pending(p, wasm, capture) {
  await p.evaluate(faultInjection)
  await lesson2(p)
  await p.click('#diagram')
  assert.match(await port(p, 'split.b-in').innerText(), /normal a-in/)
  await drag(p, 'split.b-out-2', 'split.b-in')
  await writes(p, 1)
  assert.equal(await p.locator('#world .cycle').count(), 1)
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
  assert.equal(await p.locator('#world [data-cable=cable-9] [data-plug]').first().getAttribute('data-plug'), 'split.b-out-2')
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
  const head = p.locator('#world [data-instance=tone] .node-head')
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
  await p.locator('#world [data-instance=tone]:focus').waitFor()
  assert.equal(await transform(), original)
  await p.click('#diagram')
  await p.locator('#world [data-instance=tone] .node-head:focus').waitFor()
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
  await p.goto(new URL('./', p.url()).href)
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
  await p.waitForFunction(() => document.querySelector('#message').textContent.includes('Unsaved'))
  assert.equal(await p.evaluate(() => writes), 0)
  await menu(p, 'Save locally')
  await action(p, 'Replace local rack').click()
  await writes(p, 1)
  const node = p.locator('#world [data-instance=module-1] .node-head')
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

// Runs in the existing trace-reset evaluation. The worklet receipt frame is
// relative to its graph. Neither currentTime nor a later scope frame is that
// timestamp. Counter differences only bound intervals on one AudioContext.
function beginCapacity(index) {
  window.trace = null
  const streams = [], playback = []
  let owner
  window.capacityRun = {
    streams, playback,
    attach(context, session) {
      owner ??= context
      const stream = { worklet: worklets, context: contexts.indexOf(context) + 1, session, receipts: [],
        rate: context.sampleRate, serial: 0, probeErrors: [] }
      streams.push(stream)
      return stream
    },
    probe(stream, data) {
      const { type, session, generation, serial, dropped, frame, frames, sampleRate } = data
      const selection = type === 'selectProbes' ? data.id : data.selection
      const active = stream.selection
      const reject = reason => {
        const observed = { session, generation, selection, serial, dropped, frame, frames, sampleRate }
        // Keep invalid numbers visible through JSON, without copying packet payloads.
        for (const [key, value] of Object.entries(observed)) {
          if (!Number.isFinite(value)) observed[key] = typeof value === 'number' ? String(value) : typeof value
        }
        stream.probeErrors.push({ reason, type, observed, expectedSerial: stream.serial + 1,
          active: active && { ...active } })
      }
      if (!Number.isSafeInteger(stream.session) || stream.session < 1) return reject('invalid owner session')
      if (type === 'probes' && session !== stream.session) return reject('wrong session')
      if (stream.receipts.length !== 1 || generation !== 1 || generation !== stream.receipts[0].generation)
        return reject('wrong generation')
      if (!Number.isSafeInteger(selection) || selection < 1) return reject('invalid selection')
      // Only a successful command on this port starts a new loss baseline.
      // The FIFO packet serial continues across selections on the worklet.
      if (type === 'selectProbes') {
        if (data.code !== 0 || (active && selection <= active.id)) return reject('invalid selection receipt')
        stream.selection = { id: selection, dropped: 0 }
        return
      }
      if (selection !== active?.id) return reject('wrong selection')
      if (!Number.isSafeInteger(serial) || serial < 1) return reject('invalid serial')
      if (serial <= stream.serial) return reject('duplicate or decreasing serial')
      if (serial !== stream.serial + 1) return reject('serial gap')
      if (!Number.isSafeInteger(dropped) || dropped < 0) return reject('invalid dropped count')
      if (dropped < active.dropped) return reject('decreasing dropped count')
      if (!Number.isSafeInteger(frame) || frame < 0 || sampleRate !== stream.rate ||
          frames !== Math.ceil(stream.rate / 24)) return reject('invalid probe window')
      const missing = dropped - active.dropped
      stream.serial = serial
      active.dropped = dropped
      if (missing) {
        stream.probeLosses.push({ session, generation, selection, serial, nextFrame: frame, missing,
          gapMs: missing * frames * 1000 / sampleRate })
        stream.probeDrops += missing
      }
    },
    sample(phase, context = owner) {
      const previous = playback.at(-1)
      const point = { phase, context: contexts.indexOf(context) + 1, state: context.state,
        browserMs: performance.now(), contextSeconds: context.currentTime, underrunDuration: null,
        retained: trace.windows.length,
        lastScopeFrame: trace.windows.at(-1)?.frame ?? null, delta: null }
      playback.push(point)
      try {
        const stats = context.playbackStats
        const value = stats?.underrunEvents
        if (value == null) point.error = 'unavailable'
        else if (!Number.isSafeInteger(value) || value < 0) point.error = 'invalid'
        else point.underruns = value
        const duration = stats?.underrunDuration
        if (duration != null) {
          if (!Number.isFinite(duration) || duration < 0) point.error ??= 'invalid underrun duration'
          else point.underrunDuration = duration
        }
      } catch (error) { point.error = 'unreadable: ' + error.name }
      if (context !== owner || context !== contexts[index]) point.error = 'wrong context'
      if (!previous || previous.context !== point.context || previous.error || point.error) return
      if (point.underruns < previous.underruns) point.error = 'decreased'
      else if (point.underrunDuration !== null && previous.underrunDuration !== null &&
          point.underrunDuration < previous.underrunDuration) point.error = 'decreased underrun duration'
      else point.delta = point.underruns - previous.underruns
    },
  }
}

function capacityStats() {
  const { streams, playback } = window.capacityRun
  window.capacityRun.sample('preStop')
  const { rate, windows, events, edits } = trace
  const size = windows[0].samples.length
  const losses = []
  let end = 0
  for (const { frame } of windows) {
    if (frame > end) losses.push({ frame: end, missing: frame - end, gapMs: (frame - end) * 1000 / rate })
    end = frame + size
  }
  return { streams, playback, edits, rate, applied: events.filter(e => e.type === 'applied').length,
    audio: document.querySelector('#audio').textContent,
    scope: { retained: windows.length, lastFrame: end - size, gaps: end / size - windows.length, losses } }
}

async function capacity(p, wasm, capture) {
  await menu(p, 'Open JSON')
  await p.setInputFiles('#file', { name: 'full.json', buffer: Buffer.from(JSON.stringify(capacityRack())), mimeType: 'application/json' })
  await p.locator('#world [data-instance=unit-31]').waitFor()
  await p.click('#diagram')
  await p.click('#fit')
  assert.equal(await p.locator('#world .face').count(), 32)
  assert.equal(await p.locator('#world [data-cable]').count(), 64)
  assert(await p.evaluate(() => [...document.querySelectorAll('#world .face')].every(n => {
    const r = n.getBoundingClientRect()
    return r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight
  })))
  await capture(p, 'V-capacity')
  const records = []
  let paintError
  try {
    for (let i = 0; i < 10; i++) {
      const record = { ordinal: i + 1 }
      records.push(record)
      await p.evaluate(beginCapacity, i)
      await p.click('#power')
      await p.waitForFunction(i => {
        if (!(contexts.length === i + 1 && window.trace?.windows.length >= 2)) return false
        window.capacityRun.sample('twoWindows')
        return true
      }, i)
      if (!i) {
        const head = p.locator('#world [data-instance=unit-14] .node-head')
        const a = await down(p, head)
        await p.mouse.move(a.x - 12, a.y)
        await p.waitForSelector('.ghost')
        // Node wall time includes trace setup and teardown. The broader
        // twoWindows → afterCancel counter interval also includes the drag.
        record.paintTiming = { startMs: performance.now() }
        try {
          await paintTiming(p, { x: a.x, y: a.y - 5 }, 'V')
        } catch (error) {
          paintError = error
          record.paintTiming.error = error.message
        } finally { record.paintTiming.endMs = performance.now() }
        await p.press('#cancel', 'Enter')
        await p.mouse.up()
        record.writes = await p.evaluate(() => { window.capacityRun.sample('afterCancel'); return writes })
      }
      Object.assign(record, await p.evaluate(capacityStats))
      await p.click('#power')
      const closed = await p.waitForFunction(() => {
        if (!contexts.every(c => c.state === 'closed')) return false
        const run = window.capacityRun
        run.sample('postClose')
        // Freeze the result at the successful close predicate, so reading
        // the primitive handle cannot resample counters or live arrays.
        return JSON.stringify({ playback: run.playback, streams: run.streams,
          closed: contexts.length, distinct: new Set(contexts).size })
      })
      Object.assign(record, JSON.parse(await closed.jsonValue()))
      await closed.dispose()
    }
  } finally {
    for (const record of records) console.log('V 32/64 session', JSON.stringify(record))
  }
  if (paintError) throw paintError
  assert.equal(records[0].writes, 0)
  const sessions = new Set()
  for (const { ordinal, closed, distinct, streams, edits, applied, audio, rate, playback } of records) {
    assert.equal(closed, ordinal)
    assert.equal(distinct, ordinal)
    assert.equal(streams.length, 1)
    const [{ context, session, worklet, receipts }] = streams
    assert.equal(context, ordinal)
    assert.equal(worklet, ordinal)
    assert(Number.isSafeInteger(session) && session > 0)
    sessions.add(session)
    assert.equal(edits, 1)
    assert.equal(applied, 1)
    assert.deepEqual(receipts, [{ frame: 0, generation: 1, abi: 2, physical: true }])
    assert.deepEqual(streams[0].probeErrors, [], 'Diagram session ' + session + ' invalid probe observations')
    assert.equal(audio, rate + ' Hz')
    assert.deepEqual(playback.map(p => p.phase), ['applied', 'twoWindows',
      ...(ordinal === 1 ? ['afterCancel'] : []), 'preStop', 'postClose'])
    for (const point of playback) {
      const label = 'Diagram session ' + session + ' ' + point.phase
      assert.equal(point.context, context, label)
      assert.equal(point.error, undefined, label + ' invalid playback counter')
      assert.equal(point.underruns, 0, label + ' playback underruns')
    }
  }
  assert.equal(sessions.size, 10)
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
      [...document.querySelectorAll('#panic,#power,#menu,#views button,#world [data-port],#world [data-param]')].every(visible)
  })
  for (const second of [false, true]) {
    if (second) await lesson2(p)
    await p.click('#rack')
    const references = () => p.evaluate(() => [...document.querySelectorAll('#world .face [data-ref]')].map(n =>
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
      await p.focus('#world [data-param="source.hz"]')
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
  const head = p.locator('#world [data-instance=mix] .node-head')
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

export async function diagramTests(browser, url, wasm, capture, t) {
  const errors = []
  const cases = [lifecycle, continuity, paced, heldActivation, rackRefusal, diagramRefusal, titleFocus, pending, audition, layouts, recovery, capacity, matrix]
  for (const [run, dark] of [...cases.map(run => [run, false]), [matrix, true]]) {
    const p = await browser.newPage({ viewport: { width: 1440, height: 990 }, hasTouch: true, locale: 'en-US',
      colorScheme: dark ? 'dark' : 'light', deviceScaleFactor: dark ? 2 : 1 })
    p.setDefaultTimeout(6000)
    p.on('pageerror', e => errors.push(e.message))
    await p.addInitScript(observe)
    await p.addInitScript(countAudio)
    if (run === continuity || run === paced) await p.addInitScript(captureMonitor)
    await p.goto(url + '?lesson=01')
    if (run === lifecycle) {
      await p.click('#diagram')
      await lifecycle(p, (page, name) => capture(page, 'V-' + name))
    } else if (run === continuity || run === paced) {
      // Keep each playback gate independently visible, including failures.
      // A failing subtest still fails the suite and CI.
      await t.test(run.name, child => run(p, wasm, capture, child))
    } else await run(p, wasm, capture)
    await p.close()
    assert.deepEqual(errors, [])
  }
}
