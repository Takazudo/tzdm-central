// Local timing diagnostics, deliberately outside CI assertions. Include OS
// scheduling outliers. Use the same compiler and flags as the engine tests.
import assert from 'node:assert/strict'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { cpus, tmpdir } from 'node:os'
import { join } from 'node:path'
import { buildWide } from './wide-build.mjs'
import { encodeWide } from './compile-wide.mjs'

const rate = 48000, block = 128
const dir = mkdtempSync(join(tmpdir(), 'tzdm-budget-'))

function measure(api, modules, connections, probes, features) {
  const e = api.tzdm_create(rate)
  const bytes = encodeWide(api, e, { modules, connections, monitor: 1, generation: 1, features })
  const ptr = api.tzdm_wide_buffer(e), mem = api.memory.buffer
  const header = new Uint32Array(mem, ptr, 8)
  const selections = api.tzdm_probe_buffer(e)
  new Uint32Array(mem, selections, 8).set(probes)
  // Measure validated remap, swap and steady rendering separately. Every
  // timed render block consumes a full queue including the release reserve.
  const stage = new Float64Array(1000), swap = new Float64Array(1000)
  const render = new Float64Array(10000)
  for (let i = 0; i < stage.length; ++i) {
    header[2] = i + 1
    const start = performance.now()
    const status = api.tzdm_stage_wide_remap(e, ptr, bytes.length)
    const middle = performance.now()
    const result = api.tzdm_render(e, block)
    stage[i] = (middle - start) * 1000
    swap[i] = (performance.now() - middle) * 1000
    assert.equal(status, 0)
    assert.equal(result, 0)
  }
  const g = stage.length
  assert.equal(api.tzdm_select_probes(e, g, selections, 8), 0)
  for (let i = -1000; i < render.length; ++i) {
    for (let k = 0; k < 128; ++k) assert.equal(api.tzdm_cc1(e, g, k, k), 0)
    for (let k = 0; k < 16; ++k) assert.equal(api.tzdm_note_off(e, g, 127, k, 60), 0)
    const start = performance.now()
    const result = api.tzdm_render(e, block)
    const us = (performance.now() - start) * 1000
    if (i >= 0) render[i] = us
    assert.equal(result, 0)
  }
  assert.equal(api.memory.buffer, mem)
  const stats = samples => {
    samples.sort()
    return { p50us: samples[samples.length / 2], p95us: samples[samples.length * 0.95],
      maxUs: samples.at(-1), overPeriod: samples.filter(x => x > block * 1e6 / rate).length }
  }
  console.log({ nodes: modules.length, edges: connections.length, features,
    stage: stats(stage), swap: stats(swap), render: stats(render) })
  api.tzdm_destroy(e)
}

try {
  console.log(process.version, cpus()[0].model, rate, block)
  const load = fixtures => {
    const path = join(dir, 'budget.wasm')
    buildWide('wasm', path, fixtures)
    return new WebAssembly.Instance(new WebAssembly.Module(readFileSync(path))).exports
  }
  const api = load(false)
  for (const filters of [26, 32]) {
    const modules = Array.from({ length: 32 }, (_, i) => i < filters
      ? { id: 'n' + i, model: 7, params: [0.5, 0.8, 0.2] } : { id: 'n' + i, model: 6 })
    const outs = [260, 259, 258, 257, ...modules.flatMap(({ model }, i) =>
      Array.from({ length: model === 6 ? 6 : 1 }, (_, slot) => 1 + i * 8 + slot))]
    const cables = outs.slice(0, 64).map((from, i) => [from, 261 + 12 * Math.floor(i / 2) + i % 2])
    measure(api, modules, cables, outs.slice(0, 8), 0)
  }
  const modules = Array.from({ length: 32 }, (_, i) => ({ id: 'n' + i, model: i ? 0xf004 : 0xf001 }))
  const chain = Array.from({ length: 63 }, (_, i) => [899 - 2 * i, i ? 902 - 2 * i : 260])
  measure(load(true), modules, [[261, 776], ...chain.reverse()], [260, 900, 898, 896, 894, 776, 261, 1], 1)
} finally {
  rmSync(dir, { recursive: true, force: true })
}
