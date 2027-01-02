// Offline accounting and reproducible loads. No registration or app imports of this file.
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { cpus } from 'node:os'
import { limits } from '../contracts/rack-v3.mjs'
import { createInstance, registry } from '../contracts/registry-v3.mjs'
import { compileReceiverRack, receiverRuntime } from '../engine/compile-receivers.mjs'
import { audit } from './audit.mjs'

// Append missing physical controls and ports after every existing reservation,
// including trailing holes. SCOPES IN/OUT pairs are electrically bidirectional.
export function positions() {
  return audit().map(({ id, code, parts }) => {
    const slots = registry.find(entry => entry.code === code)?.slots
    const holes = group => slots ? slots[group].filter(key => key === null).length : 0
    const count = (...kinds) => parts.filter(p => kinds.includes(p.jack?.direction ?? p.kind)).length
    return {
      id, inputs: count('in') + holes('inputs'), outputs: count('out') + holes('outputs'),
      params: count('knob', 'trimmer', 'slider', 'toggle', 'octave') + holes('params'),
      contacts: count('link'), buttons: count('button'), screens: count('screen'),
    }
  })
}

// Project the single-face example in contacts.md across independent screens.
// No history is allocated. Even a floating row can have a visible trace.
export function displayCost(screens, rate) {
  const packet = screens * 320 * 2 * Float32Array.BYTES_PER_ELEMENT
  return { packet, bytesPerSecond: packet * 24, samplesPerSecond: screens * rate,
    rawTenSeconds: screens * rate * 10 * Float32Array.BYTES_PER_ELEMENT }
}

export const loads = { mixed: [13, 14, 15, 16], osc3: [13], vcf2: [15] }

// Same order and permutation as receiver-test.mjs, via the actual v3 reader
// and compiler instead of packing socket addresses directly. Tap the first OUT.
export function capacityRack(codes) {
  const entries = Array.from({ length: limits.modules }, (_, i) =>
    registry.find(entry => entry.code === codes[i % codes.length]))
  const modules = entries.map(({ model, variant }, i) => {
    const instance = createInstance('n' + i, variant.model, model.revision)
    for (const [key, spec] of Object.entries(model.params)) instance.params[key] = spec.max
    return instance
  })
  const ports = group => entries.flatMap(({ slots }, i) =>
    slots[group].filter(Boolean).map(key => modules[i].id + '.' + key))
  const inputs = ports('inputs'), outputs = ports('outputs')
  const cables = Array.from({ length: limits.cables }, (_, i) =>
    ({ id: 'c' + i, from: outputs[i], to: inputs[(i * 37) % inputs.length] }))
  const camera = { panX: 0, panY: 0, zoom: 1 }
  const rack = {
    format: 'tzdm.rack', version: 3, sound: { modules, cables, monitor: outputs[0] },
    bindings: { macros: [], legacy: [] },
    layout: {
      cameras: { rack: camera, diagram: camera },
      diagram: { positions: modules.map(({ id }, i) => ({ id, x: (i % 8) * 360, y: Math.floor(i / 8) * 320 })) },
      rack: { rows: [{ id: 'row', u: 3, hp: 320 }],
        placements: modules.map(({ id }, i) => ({ id, row: 'row', left: i * 10, locked: false })) },
    },
  }
  const probes = outputs.slice(0, 8).map(id => receiverRuntime.probeAddress(modules, id))
  return { rack, probes }
}

// Use the site artifact directly. Match measure-wide.mjs intervals and counts,
// retaining scheduling outliers. Keep this diagnostic outside the test runner.
function measure(api, codes) {
  const { rack, probes } = capacityRack(codes)
  const image = compileReceiverRack(rack, 1)
  const rate = 48000, frames = 128
  const e = api.tzdm_create(rate)
  assert(e)
  try {
    const memory = api.memory.buffer, ptr = api.tzdm_wide_buffer(e)
    assert.equal(api.tzdm_wide_bytes(3, 2), image.length)
    new Uint8Array(memory, ptr, image.length).set(image)
    const header = new Uint32Array(memory, ptr, 8)
    assert.deepEqual([...header], [3, 5408, 1, 32, 1, 64, 2, 0])
    const stage = new Float64Array(1000), first = new Float64Array(1000)
    const steady = new Float64Array(10000)
    for (let i = 0; i < stage.length; ++i) {
      header[2] = i + 1
      const start = performance.now()
      const status = api.tzdm_stage_wide_remap(e, ptr, image.length)
      const middle = performance.now()
      const result = api.tzdm_render(e, frames)
      const end = performance.now()
      stage[i] = (middle - start) * 1000
      first[i] = (end - middle) * 1000
      assert.equal(status, 0)
      assert.equal(result, 0)
    }
    const generation = stage.length, selections = api.tzdm_probe_buffer(e)
    new Uint32Array(memory, selections, 8).set(probes)
    assert.equal(api.tzdm_select_probes(e, generation, selections, 8), 0)
    for (let i = -1000; i < steady.length; ++i) {
      for (let k = 0; k < 128; ++k) assert.equal(api.tzdm_cc1(e, generation, k, k), 0)
      for (let k = 0; k < 16; ++k) assert.equal(api.tzdm_note_off(e, generation, 127, k, 60), 0)
      const start = performance.now()
      const result = api.tzdm_render(e, frames)
      const us = (performance.now() - start) * 1000
      if (i >= 0) steady[i] = us
      assert.equal(result, 0)
    }
    assert.equal(api.memory.buffer, memory)
    const periodUs = frames * 1e6 / rate
    const stats = times => {
      times.sort()
      return { count: times.length, p50us: times[times.length / 2], p95us: times[times.length * 0.95],
        maxUs: times.at(-1), overPeriod: times.filter(us => us > periodUs).length }
    }
    return { rate, frames, periodUs, stage: stats(stage), first: stats(first), steady: stats(steady) }
  } finally {
    api.tzdm_destroy(e)
  }
}

if (import.meta.main) {
  if (process.argv.length !== 3) throw new Error('Usage: node software/model-audit/capacity.mjs PATH/TO/wide.wasm')
  const bytes = readFileSync(process.argv[2])
  const wasm = new WebAssembly.Module(bytes)
  assert.deepEqual(WebAssembly.Module.imports(wasm), [])
  const api = new WebAssembly.Instance(wasm).exports
  console.log(process.version, cpus()[0].model, 'SHA-256', createHash('sha256').update(bytes).digest('hex'))
  for (const [name, codes] of Object.entries(loads)) console.log(name, measure(api, codes))
}
