import { testEditorBrowser } from './session.mjs'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createServer } from 'node:http'
import { once } from 'node:events'
import { join } from 'node:path'
import { chromium } from 'playwright'
import { testBrowserPressure } from './pressure.mjs'
import { compareWindows } from './voice.mjs'
import { testReceiverBrowser } from './receivers.mjs'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { lesson } from '../../contracts/lesson.mjs'
import { migrateStudy } from '../../contracts/patch.mjs'
import { compilePhysicalRack } from '../../engine/compile-v3.mjs'
import { openPatch } from '../../contracts/rack-v3.mjs'
import { compileRack } from '../../engine/compile.mjs'

export async function testBrowser(directory, module, wide) {
  // Only the two built assets and the host's reviewed imports are served.
  const files = new Map()
  for (const name of ['editor/session', 'editor/commands', 'web/session', 'contracts/lesson',
    'web/rack', 'contracts/models', 'contracts/variants', 'contracts/patch',
    'contracts/rack-v3', 'contracts/v3/document', 'contracts/v3/layout', 'contracts/v3/wire',
    'contracts/v3/commands', 'contracts/v3/legacy', 'engine/compile-v3',
    'contracts/rack-v2', 'contracts/registry-v2', 'contracts/registry-v3', 'contracts/receivers',
    'engine/compile-receivers', 'engine/wide-image', 'engine/compile', 'engine/compile-v2'])
    files.set('/' + name + '.mjs', readFileSync(new URL('../../' + name + '.mjs', import.meta.url)))
  for (const asset of ['worklet.js', 'engine.wasm', ...(wide ? ['wide.wasm'] : [])])
    files.set('/playground-audio/' + asset, readFileSync(join(directory, asset)))
  const requests = []
  let fault = 'missing'
  const server = createServer((req, res) => {
    const path = req.url
    requests.push(path)
    if (path === '/') {
      res.writeHead(200, {
        'Content-Type': 'text/html',
        'Content-Security-Policy': "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'",
      })
      return res.end('<!doctype html><title>Audio test</title><button>Start</button>')
    }
    if (!files.has(path) || (fault === 'missing' && path.endsWith('.wasm'))) return res.writeHead(404).end()
    const mime = path.endsWith('.wasm') ? 'application/wasm' : 'text/javascript'
    res.writeHead(200, { 'Content-Type': fault && path.endsWith(fault) ? 'text/plain' : mime })
    res.end(files.get(path))
  })
  server.listen(0, '127.0.0.1')
  await once(server, 'listening')
  let browser
  try {
    browser = await chromium.launch({ executablePath: process.env.CHROME })
    const page = await browser.newPage()
    const errors = []
    page.on('pageerror', error => errors.push(error.message))
    const url = 'http://127.0.0.1:' + server.address().port
    await page.addInitScript(() => {
      window.violations = []
      document.addEventListener('securitypolicyviolation', e => violations.push(e.violatedDirective))
    })
    await page.goto(url)
    const initial = migrateStudy(lesson.patch)
    await page.evaluate(async rack => {
      const { mountRack } = await import('/web/rack.mjs')
      window.audio = mountRack(rack, { sampleRate: 48000 })
      window.scopes = []
      audio.onScope(packet => {
        scopes.push({ ...packet, samples: [...packet.samples], raw: [...packet.raw], generation: audio.state.generation })
        if (scopes.length > 80) scopes.splice(1, 1)
      })
      document.querySelector('button').onclick = () => audio.start().catch(e => { window.failure = e.message })
    }, initial)
    assert.equal(requests.some(path => path.startsWith('/playground-audio/')), false)
    await page.click('button')
    await page.waitForFunction(() => window.failure)
    assert.match(await page.evaluate(() => failure), /404/)
    for (fault of ['.wasm', '.js']) {
      await page.evaluate(() => { window.failure = null })
      await page.click('button')
      await page.waitForFunction(() => window.failure)
      assert.equal(await page.evaluate(() => audio.state.phase), 'error')
      if (fault === '.wasm') assert.match(await page.evaluate(() => failure), /application\/wasm/)
    }
    fault = null
    await page.click('button')
    await page.waitForFunction(() => scopes.length || audio.state.phase === 'error')
    const info = await page.evaluate(() => ({
      phase: audio.state.phase, error: audio.state.error, requested: audio.state.requestedRate,
      actual: audio.state.sampleRate, isolated: crossOriginIsolated, first: scopes[0],
    }))
    assert.equal(info.phase, 'running', info.error)
    assert.equal(info.isolated, false)
    assert.equal(info.first.frame, 0)
    assert.ok(info.first.peak > 0 && info.first.peak <= 0.25)
    // Check the graph's first complete real scope against a fresh offline instance.
    const api = new WebAssembly.Instance(module).exports
    const engine = api.tzdm_create(info.actual)
    const ptr = api.tzdm_plan_buffer(engine)
    new Uint8Array(api.memory.buffer, ptr, api.tzdm_plan_bytes()).set(compileRack(initial, 1))
    assert.equal(api.tzdm_stage(engine, ptr), 0)
    const raw = new Float64Array(api.memory.buffer, api.tzdm_volts(engine), 2048)
    const monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(engine), 2048)
    for (let i = 0; i < info.first.samples.length; i += 2048) {
      const count = Math.min(2048, info.first.samples.length - i)
      assert.equal(api.tzdm_render(engine, count), 0)
      assert.deepEqual(info.first.raw.slice(i, i + count), [...raw.slice(0, count)])
      assert.deepEqual(info.first.samples.slice(i, i + count), [...monitor.slice(0, count)])
    }
    api.tzdm_destroy(engine)
    const assets = requests.filter(p => p.startsWith('/playground-audio/')).length
    await page.evaluate(async () => {
      await audio.schedule('source', 'hz', 220, 257)
      const original = audio.state.active
      const reroute = structuredClone(original)
      reroute.sound.cables[1].to = 'tone.bias-cv'
      const pending = audio.commit(reroute, original)
      if (audio.state.active !== original || audio.state.undo.length) throw new Error('Premature adoption')
      await pending
    })
    await page.waitForFunction(() => scopes.filter(p => p.generation === 2).length >= 2)
    assert.ok(await page.evaluate(() => scopes.at(-1).peak > 0))
    for (const [generation, change] of [[3, 'unplug'], [4, 'mute'], [5, 'restore']]) {
      await page.evaluate(async change => {
        const rack = structuredClone(audio.state.active)
        if (change === 'unplug') rack.sound.cables.pop()
        if (change === 'mute') rack.sound.monitor = null
        if (change === 'restore') return audio.undo()
        await audio.commit(rack)
      }, change)
      await page.waitForFunction(g => scopes.filter(p => p.generation === g).length >= 2, generation)
      const peak = await page.evaluate(() => scopes.at(-1).peak)
      if (change === 'mute') assert.equal(peak, 0)
      else assert.ok(peak > 0 && peak <= 0.25)
    }
    assert.equal(requests.filter(p => p.startsWith('/playground-audio/')).length, assets)
    await page.keyboard.press('Escape')
    assert.equal(await page.evaluate(() => audio.state.phase), 'stopped')
    const final = await page.evaluate(() => {
      audio.dispose()
      return { phase: audio.state.phase, windows: scopes.length }
    })
    assert.equal(final.phase, 'stopped')
    if (process.env.ZIG) {
      await testVoice(page, module, requests)
      await testBrowserPressure(page, module)
      await testPhysicalBrowser(page, module)
      await testEditorBrowser(page, module, requests)
      await testReceiverBrowser(page, wide)
    }
    assert.deepEqual(await page.evaluate(() => violations), [])
    assert.deepEqual(errors, [])
    console.log('Running Chromium', browser.version(), 'AudioWorklet, requested/actual Hz',
      info.requested, info.actual, 'first window exact,', final.windows, 'scope windows, peak', info.first.peak)
  } finally {
    await browser?.close()
    server.close()
    server.closeAllConnections()
  }
}

async function testVoice(page, module, requests) {
  const assets = () => requests.filter(path => path.startsWith('/playground-audio/')).length
  const before = assets()
  await page.evaluate(async rack => {
    const { mountRack } = await import('/web/rack.mjs')
    window.audio = mountRack(rack, { notes: true }) // use the context's own rate
    window.scopes = []
    window.failure = null
    audio.onScope(({ frame, raw, samples, peak }) => {
      scopes.push({ frame, raw: [...raw], samples: [...samples], peak })
    })
    window.originalContext = AudioContext
    window.AudioContext = undefined
  }, voiceLesson.patch)
  assert.equal(assets(), before)
  await page.click('button')
  await page.waitForFunction(() => window.failure)
  assert.equal(await page.evaluate(() => audio.state.phase), 'error')
  assert.equal(assets(), before)
  await page.evaluate(() => { window.AudioContext = originalContext })
  await page.click('button')
  await page.waitForFunction(() => scopes.length >= 2)
  const { rate, packets, actions, windows, race } = await page.evaluate(async () => {
    const rate = audio.state.sampleRate
    const frames = ms => Math.round(rate * ms / 1000)
    const actions = [], windows = {}
    const snapshot = () => ({
      type: 'edit', revision: audio.state.generation, frame: audio.state.appliedFrame, rack: audio.state.active,
    })
    actions.push(snapshot())
    async function until(frame) {
      const end = performance.now() + 5000
      while (scopes.at(-1).frame < frame) {
        if (performance.now() > end) throw new Error('Missing scope at ' + frame)
        await new Promise(resolve => setTimeout(resolve, 10))
      }
    }
    // Reserve the log entry before awaiting. An edit acknowledgement can
    // arrive after the key-up that targets its staged generation.
    async function command(type, ...args) {
      const action = { type, args }
      actions.push(action)
      const { frame } = await audio[type](...args)
      action.frame = frame - (args.at(-1) ?? 0)
      return frame
    }
    async function edit(change) {
      const action = {}
      actions.push(action)
      const next = structuredClone(audio.state.active)
      if (change) {
        change(next.sound)
        await audio.commit(next)
      } else await audio.undo()
      Object.assign(action, snapshot())
      return action.frame
    }
    const [on, off] = await Promise.all([
      command('noteOn', 0, 60, 127, frames(120)), command('noteOff', 0, 60, frames(250)),
    ])
    await until(off + frames(180))
    windows.before = [0, on]
    windows.held = [on + frames(60), off]
    windows.fall = [off + 5, off + frames(65)]
    windows.after = [off + frames(110), scopes.at(-1).frame]

    const held = await command('noteOn', 1, 72, 90, 0)
    await until(held + frames(80))
    const [swap, up] = await Promise.all([
      edit(sound => sound.modules.reverse()), command('noteOff', 1, 72, 127),
    ])
    if (up < swap + 127) throw new Error('Lost release across swap')
    await until(up + frames(180))
    windows.reordered = [up, up + frames(65)]
    windows.released = [up + frames(110), scopes.at(-1).frame]

    await command('noteOn', 0, 60, 100, 0)
    await until(scopes.at(-1).frame + frames(150))
    const future = frames(120)
    await Promise.all([
      command('noteOn', 4, 72, 127, future),
      command('schedule', 'filter', 'depth', -0.5, future),
      ...Array.from({ length: 126 }, (_, i) => command('cc1', i, future)),
      ...Array.from({ length: 16 }, (_, i) => command('noteOff', i, 60, future)),
    ])
    // The callback may run between the two messages. Only a rendered edit
    // may enter history. Replay exactly that outcome in the reference.
    const before = audio.state
    const index = actions.length
    const [result, muted] = await Promise.allSettled([
      edit(sound => sound.modules.reverse()), command('panic'),
    ])
    if (muted.status !== 'fulfilled' || !audio.state.muted) throw new Error('Panic not acknowledged')
    const panic = muted.value
    if (result.status === 'rejected') {
      if (result.reason.name !== 'AbortError' || audio.state.active !== before.active ||
          audio.state.undo !== before.undo) throw result.reason
      actions.splice(index, 1)
    } else if (result.value >= panic) throw new Error('Adopted an unrendered edit')
    const resume = await command('resume')
    await until(resume + frames(210))
    windows.panic = [panic, scopes.at(-1).frame]
    const again = await command('noteOn', 3, 72, 127, 0)
    await until(again + frames(130))
    const unplug = await edit(sound => { sound.cables = sound.cables.filter(c => c.from !== '@test.gate') })
    await until(unplug + frames(100))
    const undo = await edit()
    await until(undo + frames(100))
    windows.again = [again + frames(60), unplug]
    windows.unplug = [unplug, scopes.at(-1).frame]
    return { rate, packets: scopes, actions, windows, race: result.status }
  })
  const count = compareWindows(module, rate, actions, packets)
  const peaks = {}
  for (const [name, [start, end]] of Object.entries(windows)) {
    const raw = packets.flatMap(p => p.raw.slice(Math.max(0, start - p.frame), Math.max(0, end - p.frame)))
    assert.ok(raw.length, 'missing ' + name)
    peaks[name] = raw.reduce((peak, v) => Math.max(peak, Math.abs(v)), 0)
    if (['held', 'fall', 'reordered', 'again'].includes(name)) assert.ok(peaks[name] > 0.05, name)
    else assert.equal(peaks[name], 0, name)
  }
  assert.equal(assets(), before + 2)
  for (const event of ['stop', 'lost', 'blur', 'popstate', 'Escape', 'dispose']) {
    if (event === 'Escape') await page.keyboard.press('Escape')
    else if (event === 'lost') {
      // Drop a key-up on the sender's side of a real MessagePort. The next
      // command must fail closed rather than allowing an orphan gate.
      const errors = await page.evaluate(async () => {
        const post = MessagePort.prototype.postMessage
        MessagePort.prototype.postMessage = function (data, ...args) {
          if (data?.type !== 'noteOff') return post.call(this, data, ...args)
        }
        try {
          const result = await Promise.allSettled([audio.noteOff(0, 60), audio.cc1(127)])
          return result.map(r => r.reason?.message)
        } finally {
          MessagePort.prototype.postMessage = post
        }
      })
      assert.deepEqual(errors, ['Missing rack command', 'Missing rack command'])
    } else await page.evaluate(type => {
      if (type === 'dispose' || type === 'stop') audio[type]()
      else window.dispatchEvent(new Event(type))
    }, event)
    assert.equal(await page.evaluate(() => audio.state.phase), event === 'lost' ? 'error' : 'stopped')
    if (event === 'dispose') break
    await page.evaluate(() => { scopes.length = 0 })
    await page.click('button')
    await page.waitForFunction(() => scopes.length >= 2)
    assert.ok(await page.evaluate(() => scopes[0].frame === 0 && scopes.every(p => p.raw.every(v => v === 0))))
    await page.evaluate(() => audio.noteOn(0, 60))
    await page.waitForFunction(() => scopes.at(-1).peak > 0)
  }
  console.log('Chromium R02 AudioWorklet', rate, 'Hz,', packets.length, 'windows,', count,
    'raw/monitor pairs exact, edit at panic', race, 'raw peaks V', JSON.stringify(peaks))
}

// Explicit Start on the same local CSP page. Replay the actual receipts in
// a separate, unprobed Wasm instance. No display, storage or pointer editor.
async function testPhysicalBrowser(page, module) {
  const rack = structuredClone(openPatch(JSON.stringify(voiceLesson.patch)).rack)
  rack.sound.monitor = 'tone.out'
  await page.evaluate(async rack => {
    const { mountRack } = await import('/web/rack.mjs')
    const { physicalRuntime } = await import('/engine/compile-v3.mjs')
    window.audio = mountRack(rack, { physical: physicalRuntime, sampleRate: 48000 })
    window.scopes = []
    window.probes = []
    audio.onScope(({ frame, raw, samples }) => scopes.push({ frame, raw: [...raw], samples: [...samples] }))
    audio.onProbes(data => probes.push(data))
    document.querySelector('button').onclick = () => audio.start()
  }, rack)
  await page.click('button')
  await page.waitForFunction(() => audio.state.phase === 'running')
  const { windows, probes, receipts, edit, rate } = await page.evaluate(async () => {
    const { active, undo, sampleRate: rate } = audio.state
    const receipts = []
    const until = async frame => {
      const end = performance.now() + 10000
      while (!scopes.length || scopes.at(-1).frame < frame) {
        if (performance.now() > end) throw new Error('Missing live scope')
        await new Promise(resolve => setTimeout(resolve, 10))
      }
    }
    await audio.selectProbes(['source.tri', 'tone.in', 'tone.out', 'split.b-in', 'motion.sig'])
    for (const [instance, key, values] of [['source', 'hz', [110, 330]], ['tone', 'fold', [0.1, 0.8]]]) {
      const gesture = audio.beginAudition(instance, key)
      for (const value of values) {
        const receipt = await gesture.preview(value)
        receipts.push(receipt)
        await until(receipt.frame + rate / 2)
        if (audio.state.active !== active || audio.state.undo !== undo) throw new Error('Early adoption')
      }
      if (key === 'hz') receipts.push(await gesture.cancel())
      else await gesture.commit(0.6)
    }
    if (audio.state.undo.length !== 1 || audio.state.active.sound.modules[3].params.fold !== 0.6)
      throw new Error('Missing final edit')
    const edit = audio.state.appliedFrame
    await until(edit + 2048)
    audio.dispose()
    return { windows: scopes, probes, receipts, edit, rate }
  })
  assert.equal(rate, 48000)
  assert(probes.length >= 4)
  assert(probes.every(p => p.generation === 1 && p.frames === 2000 && p.frame + p.frames <= edit))
  const api = new WebAssembly.Instance(module).exports, e = api.tzdm_create(rate)
  const ptr = api.tzdm_plan_buffer(e)
  function stage(generation) {
    new Uint8Array(api.memory.buffer, ptr, 3088).set(compilePhysicalRack(rack, generation))
    assert.equal(api.tzdm_stage_physical_remap(e, ptr, 3088), 0)
  }
  stage(1)
  assert.equal(api.tzdm_render(e, 1), 0)
  for (const [i, { frame, value }] of receipts.entries()) {
    assert(frame > 0 && frame < edit)
    assert.equal(api.tzdm_set(e, 1, frame - 1, i < 3 ? 0 : 3, 0, value ?? 220), 0)
  }
  const raw = new Float64Array(windows.at(-1).frame + 2000)
  const monitor = new Float32Array(raw.length)
  function copy(frame, n) {
    raw.set(new Float64Array(api.memory.buffer, api.tzdm_volts(e), n), frame)
    monitor.set(new Float32Array(api.memory.buffer, api.tzdm_monitor(e), n), frame)
  }
  copy(0, 1)
  for (let frame = 1; frame < raw.length;) {
    if (frame === edit) {
      rack.sound.modules[3].params.fold = 0.6
      stage(2)
    }
    const n = Math.min(2048, (frame < edit ? edit : raw.length) - frame)
    assert.equal(api.tzdm_render(e, n), 0)
    copy(frame, n)
    frame += n
  }
  api.tzdm_destroy(e)
  for (const w of windows) {
    assert.deepEqual(w.raw, [...raw.subarray(w.frame, w.frame + 2000)])
    assert.deepEqual(w.samples, [...monitor.subarray(w.frame, w.frame + 2000)])
  }
  for (const p of probes) {
    const volts = raw.subarray(p.frame, p.frame + p.frames)
    const tone = p.readings[2]
    assert.deepEqual([tone.min, tone.max, tone.last], [Math.min(...volts), Math.max(...volts), volts.at(-1)])
  }
  console.log('PASS Chromium physical at', rate, 'Hz, TUNE/FOLD receipt frames', receipts.map(r => r.frame),
    'commit', edit, 'exact raw/monitor pairs', windows.length * 2000, 'probe windows', probes.length)
}
