import assert from 'node:assert/strict'
import { compilePhysicalRack } from '@tzdm/engine/compile-v3'
import { reduce } from '@tzdm/editor/commands'
import { examples } from '../src/lessons.mjs'

// The browser drives the production port. Each comparison here uses a fresh
// independent Wasm instance, with no assumption about render quantum size.
function render(wasm, rack, rate, length, events = []) {
  const api = new WebAssembly.Instance(wasm).exports
  const h = api.tzdm_create(rate)
  const plan = compilePhysicalRack(rack, 1)
  const ptr = api.tzdm_plan_buffer(h)
  new Uint8Array(api.memory.buffer, ptr, plan.length).set(plan)
  assert.equal(api.tzdm_stage_physical_remap(h, ptr, plan.length), 0)
  for (const e of events) {
    const code = e.type === 'cc1' ? api.tzdm_cc1(h, 1, e.frame, e.value)
      : e.type === 'noteOn' ? api.tzdm_note_on(h, 1, e.frame, e.owner, e.note, e.velocity)
      : api.tzdm_note_off(h, 1, e.frame, e.owner, e.note)
    assert.equal(code, 0)
  }
  const raw = [], samples = []
  for (let start = 0; start < length; start += 257) {
    const n = Math.min(length - start, 257)
    assert.equal(api.tzdm_render(h, n), 0)
    raw.push(...new Float64Array(api.memory.buffer, api.tzdm_volts(h), n))
    samples.push(...new Float32Array(api.memory.buffer, api.tzdm_monitor(h), n))
  }
  api.tzdm_panic(h)
  assert.equal(api.tzdm_render(h, 128), 0)
  assert(new Float32Array(api.memory.buffer, api.tzdm_monitor(h), 128).every(v => v === 0))
  api.tzdm_destroy(h)
  assert(raw.every((v, i) => Number.isFinite(v) && samples[i] === Math.fround(Math.max(-.25, Math.min(.25, v * .04)))))
  return { raw, samples }
}

export function receivers(wasm) {
  const rate = 48000
  const lab = reduce(examples[0].rack, { type: 'add', code: 1, row: 'row-1', left: 60, x: 1100, y: 0 })
  const carrier = reduce(lab, { type: 'set', id: 'module-1', key: 'hz', value: 197 })
  const signal = (address, routes, events) => {
    let rack = reduce(carrier, { type: 'monitor', address })
    for (const [start, end] of routes) rack = reduce(rack, { type: 'connect', start, end })
    return render(wasm, rack, rate, 4096, events).raw
  }
  const sine = signal('source.sin', [])
  assert(Math.min(...sine) < -4 && Math.max(...sine) > 4)
  for (const [input, output, receiver] of [
    ['tone.fold-cv', 'tone.out', 'tone.in'], ['tone.bias-cv', 'tone.out', 'tone.in'],
    ['filter.freq-cv', 'filter.lp', 'filter.in'], ['mix.cv1', 'mix.out', 'mix.in1'],
    ['source.pitch', 'source.tri'], ['motion.sig', 'motion.env'],
  ]) {
    const base = receiver ? [['module-1.tri', receiver]] : []
    const without = signal(output, base)
    const modulated = signal(output, [...base, ['source.sin', input]])
    assert(modulated.some((x, i) => x !== without[i]), input)
    if (input === 'motion.sig') {
      assert(without.every(v => v === 0))
      let high = false
      for (let i = 1; i < sine.length - 1; i++) {
        if (sine[i - 1] >= 2) high = true
        if (sine[i - 1] <= 1.2) high = false
        const delta = modulated[i + 1] - modulated[i]
        assert(high ? delta > 0 || modulated[i] === 8 : delta < 0 || modulated[i] === 0)
      }
    }
  }
  const a = [['source.sin', 'split.a-in']]
  const normal = signal('split.b-out-1', a)
  assert.deepEqual(normal, [0, ...sine.slice(0, -1)])
  assert(signal('split.b-out-1', [...a, ['@test.gate', 'split.b-in']]).every(v => v === 0))
  const env = signal('mix.out', [['source.sin', 'motion.sig'], ['motion.env', 'mix.in1']])
  assert(env.some(v => v > 0))
  const gate = signal('mix.out', [['@test.gate', 'mix.in1']], [
    { type: 'noteOn', frame: 2, owner: 0, note: 60, velocity: 127 },
    { type: 'noteOff', frame: 200, owner: 0, note: 60 },
  ])
  assert.deepEqual(gate.slice(0, 5), [0, 0, 0, 2.5, 2.5])
  assert(gate.slice(201).every(v => v === 0))
}

export function verifyExample(wasm, trace) {
  const { rate, events, windows } = trace
  assert.deepEqual(events.map(e => [e.type, e.generation, e.frame]), [['applied', 1, 0]])
  const rack = examples[1].rack
  const length = windows.at(-1).frame + windows.at(-1).raw.length
  const current = render(wasm, rack, rate, length)
  const unplugged = reduce(rack, { type: 'unplug', id: 'cable-1', oldEnd: 'source.sin' })
  const control = render(wasm, unplugged, rate, length)
  let pairs = 0, changes = 0
  for (const { frame, raw, samples } of windows) {
    assert.equal(raw.length, samples.length)
    for (let j = 0; j < samples.length; j++) {
      const i = frame + j
      assert.equal(raw[j], current.raw[i])
      assert.equal(samples[j], current.samples[i])
      if (samples[j] !== control.samples[i]) changes++
      pairs++
    }
  }
  assert(changes && pairs && current.samples.some(v => v !== 0))
  console.log('J example vs disconnected SIN', { rate, pairs, changes })
}
