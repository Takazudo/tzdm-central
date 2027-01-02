import assert from 'node:assert/strict'
import { createInstance, descriptorFor } from '../../contracts/registry-v3.mjs'
import { saveRack } from '../../contracts/rack-v3.mjs'
import { compileReceiverRack, receiverRuntime } from '../../engine/compile-receivers.mjs'

// One patch with all 14 inputs, made from the same tuples that a user can add.
function patch() {
  const add = (id, model, revision, params) => {
    const m = createInstance(id, 'tzdm-' + model, revision)
    return { ...m, params: { ...m.params, ...params } }
  }
  const modules = [
    add('drive', 'osc', 3, { hz: 97, pw: .3 }),
    add('source', 'osc', 3, { hz: 220, 'fm-depth': .5, 'pwm-depth': -.6, 'sync-mode': 1 }),
    add('motion', 'ar', 3, { rise: .02, fall: .03 }),
    add('filter', 'vcf', 2, { freq: .6, 'res-depth': .8, gain: .2, 'gain-depth': .9 }),
    add('old', 'osc', 2, { hz: 55 }),
    add('split', 'b-mult', 1),
    add('mix', 'mix4', 2, { level1: .3, level2: .5, level3: .2, level4: .4, depth: .5, depth2: -.5, depth3: 1, depth4: .7,
      master: .6, 'master-depth': .4 }),
  ]
  const cables = [
    ['drive.sin', 'source.fm'], ['drive.tri', 'source.pwm'], ['drive.pul', 'source.sync'], ['@test.pitch', 'source.pitch'],
    ['old.pul', 'motion.sig'], ['old.sin', 'motion.rise-cv'], ['old.tri', 'motion.fall-cv'],
    ['source.saw', 'filter.in'], ['drive.saw', 'filter.res-cv'], ['motion.env', 'split.a-in'], ['split.a-out-1', 'filter.gain-cv'],
    ['filter.lp', 'mix.in1'], ['filter.out', 'mix.in2'], ['source.sin', 'mix.in3'], ['source.tri', 'mix.in4'],
    ['split.a-out-2', 'mix.cv2'], ['split.a-out-3', 'mix.cv3'], ['split.b-out-1', 'mix.cv4'], ['source.pul', 'mix.master-cv'],
  ].map(([from, to], i) => ({ id: 'cable-' + (i + 1), from, to }))
  let left = 0
  const placements = modules.map(({ id, model, revision }) => {
    const p = { id, row: 'row-1', left, locked: false }
    left += descriptorFor(model, revision).variant.hp
    return p
  })
  const camera = { panX: 0, panY: 0, zoom: 1 }
  return JSON.parse(saveRack({
    format: 'tzdm.rack', version: 3, sound: { modules, cables, monitor: 'mix.out' }, bindings: { macros: [], legacy: [] },
    layout: { cameras: { rack: camera, diagram: camera }, diagram: { positions: modules.map(({ id }, i) => ({ id, x: i * 360, y: 0 })) },
      rack: { rows: [{ id: 'row-1', u: 3, hp: 84 }], placements } },
  }))
}

function reference(module, rate) {
  const api = new WebAssembly.Instance(module).exports, e = api.tzdm_create(rate)
  const ptr = api.tzdm_wide_buffer(e)
  return {
    api, e,
    stage(rack, generation) {
      const image = compileReceiverRack(rack, generation)
      new Uint8Array(api.memory.buffer, ptr, image.length).set(image)
      assert.equal(api.tzdm_stage_wide_remap(e, ptr, image.length), 0)
      return image
    },
    render(n) {
      assert.equal(api.tzdm_render(e, n), 0)
      return { raw: [...new Float64Array(api.memory.buffer, api.tzdm_volts(e), n)],
        monitor: [...new Float32Array(api.memory.buffer, api.tzdm_monitor(e), n)] }
    },
  }
}

// The production processor against a second engine, without a browser.
export function testReceiverProcessor(module, normal, processor) {
  const rack = patch()
  assert.throws(() => processor(normal, 48000, { physical: true, wide: true, session: 1 }))
  const p = processor(module, 48000, { physical: true, wide: true, session: 1 })
  const { api, e, stage, render } = reference(module, 48000)
  const send = data => p.port.onmessage({ data })
  let id = 0
  const command = (type, rest) => {
    send({ type, id: ++id, generation: p.generation, ...rest })
    return p.messages.at(-1).code
  }
  const run = n => {
    const out = new Float32Array(n)
    assert(p.process([], [[out]]))
    const raw = [], monitor = []
    for (let i = 0; i < n; i += 2048) {
      const part = render(Math.min(2048, n - i))
      raw.push(...part.raw)
      monitor.push(...part.monitor)
    }
    assert.deepEqual([...out], monitor)
    return Math.max(...raw.map(Math.abs))
  }
  const edit = (generation, rack) => send({ type: 'edit', generation, plan: stage(rack, generation) })
  edit(1, rack)
  run(128)
  assert.deepEqual(p.messages, [{ type: 'applied', generation: 1, abi: 3, physical: true, frame: 0 }])
  assert(run(4096) > .1)
  // SYNC takes whole positions only. Parameter slots above 3 exist only here.
  const mix = rack.sound.modules.length - 1
  for (const [node, slot, value, code] of [[1, 5, .5, 1], [1, 5, 2, 1], [1, 5, 0, 0], [mix, 9, -1, 0], [mix, 10, 0, 1]]) {
    assert.equal(command('control', { offset: 0, node, slot, value }), code)
    if (!code) assert.equal(api.tzdm_set(e, 1, 0, node, slot, value), 0)
  }
  run(2048)
  const plan = compileReceiverRack(rack, 2)
  plan[24] = 0
  send({ type: 'edit', generation: 2, plan })
  assert.deepEqual(p.messages.at(-1), { type: 'rejected', generation: 2, code: 1 })
  send({ type: 'edit', generation: 3, plan: compileReceiverRack(rack, 4) })
  assert.deepEqual(p.messages.at(-1), { type: 'rejected', generation: 3, code: 1 })
  rack.sound.cables = rack.sound.cables.filter(c => c.to !== 'source.sync')
  rack.sound.modules.reverse()
  edit(4, rack)
  run(4096)
  // Panic drops a staged edit, as with ABI 2.
  send({ type: 'edit', generation: 5, plan: compileReceiverRack(rack, 5) })
  assert.equal(command('panic', { generation: 4 }), 0)
  assert(p.messages.some(m => m.type === 'rejected' && m.generation === 5 && m.cancelled))
  send({ type: 'close' })
  api.tzdm_destroy(e)
  console.log('PASS receiver processor, 14 inputs, exact against a second engine')
}

// The same patch in a real AudioWorklet. Replay the receipts offline.
export async function testReceiverBrowser(page, module) {
  const rack = patch()
  await page.evaluate(async rack => {
    const { mountRack } = await import('/web/rack.mjs')
    const { receiverRuntime } = await import('/engine/compile-receivers.mjs')
    window.audio = mountRack(rack, { physical: receiverRuntime, sampleRate: 48000 })
    window.scopes = []
    window.probes = []
    window.failure = null
    audio.onScope(({ frame, raw, samples, peak }) => scopes.push({ frame, raw: [...raw], samples: [...samples], peak }))
    audio.onProbes(data => probes.push(data))
    document.querySelector('button').onclick = () => audio.start().catch(e => { window.failure = e.message })
  }, rack)
  await page.click('button')
  await page.waitForFunction(() => audio.state.phase === 'running' || failure)
  assert.equal(await page.evaluate(() => failure), null)
  const ids = ['source.fm', 'source.sync', 'motion.rise-cv', 'filter.gain-cv', 'filter.out', 'mix.in4', 'mix.cv4', 'mix.master-cv']
  const { receipts, edit, windows, probes, bad } = await page.evaluate(async ids => {
    const until = async frame => {
      const end = performance.now() + 10000
      while (!scopes.length || scopes.at(-1).frame < frame) {
        if (performance.now() > end) throw new Error('Missing live scope')
        await new Promise(resolve => setTimeout(resolve, 10))
      }
    }
    await audio.selectProbes(ids)
    const receipts = []
    const gesture = audio.beginAudition('source', 'sync-mode')
    const bad = await gesture.preview(.5).catch(e => e.name)
    for (const value of [0, 1]) {
      receipts.push(await gesture.preview(value))
      await until(receipts.at(-1).frame + 6000)
    }
    await gesture.commit(0)
    const edit = audio.state.appliedFrame
    await until(edit + 6000)
    audio.dispose()
    return { receipts, edit, windows: scopes, probes, bad }
  }, ids)
  assert.equal(bad, 'RangeError')
  const { api, e, stage, render } = reference(module, 48000)
  stage(rack, 1)
  const end = windows.at(-1).frame + 2000
  const raw = [], monitor = []
  const copy = n => {
    const out = render(n)
    raw.push(...out.raw)
    monitor.push(...out.monitor)
  }
  copy(1)
  for (const { frame, value } of receipts) assert.equal(api.tzdm_set(e, 1, frame - 1, 1, 5, value), 0)
  while (raw.length < end) {
    if (raw.length === edit) {
      rack.sound.modules[1].params['sync-mode'] = 0
      stage(rack, 2)
    }
    copy(Math.min(2048, (raw.length < edit ? edit : end) - raw.length))
  }
  api.tzdm_destroy(e)
  for (const w of windows) {
    assert.deepEqual(w.raw, raw.slice(w.frame, w.frame + 2000))
    assert.deepEqual(w.samples, monitor.slice(w.frame, w.frame + 2000))
  }
  assert(windows.some(w => w.peak > 0))
  assert(probes.length)
  const last = probes.at(-1).readings
  assert.deepEqual(last.map(r => [r.id, r.connected]), ids.map(id => [id, true]))
  for (const r of last) if (r.id !== 'mix.cv4') assert(r.max - r.min > .01, r.id)
  assert.equal(typeof last[1].high, 'boolean')
  assert.equal(receiverRuntime.abi, 3)
  console.log('PASS Chromium AudioWorklet, 14 inputs,', windows.length * 2000, 'exact raw/monitor pairs, commit', edit)
}
