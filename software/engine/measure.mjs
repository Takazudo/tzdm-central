// Local diagnostic only. Pass production builds from both revisions to run
// under the same Node process. Scheduling outliers are part of the report.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { voiceLesson } from '../contracts/voice-lesson.mjs'
import { compileRack } from './compile-v2.mjs'

const rate = 48000, block = 128
const plan = compileRack(voiceLesson.patch, 1)
function measure(module, probes) {
  const api = new WebAssembly.Instance(module).exports
  const e = api.tzdm_create(rate), next = api.tzdm_create(rate)
  const data = api.memory.buffer
  const ptr = api.tzdm_plan_buffer(e)
  new Uint8Array(data, ptr, plan.length).set(plan)
  assert.equal(api.tzdm_stage(e, ptr), 0)
  assert.equal(api.tzdm_render(e, 1), 0)
  assert.equal(api.tzdm_note_on(e, 1, 0, 0, 60, 100), 0)
  if (probes) {
    const scratch = api.tzdm_probe_buffer(e)
    new Uint32Array(data, scratch, 8).set([2, 270, 258, 265, 9, 268, 17, 41])
    assert.equal(api.tzdm_select_probes(e, 1, scratch, 8), 0)
  }
  const times = new Float64Array(10000)
  for (let i = 0; i < 1000; ++i) api.tzdm_render(e, block)
  for (let i = 0; i < times.length; ++i) {
    const start = performance.now()
    const code = api.tzdm_render(e, block)
    times[i] = (performance.now() - start) * 1000
    assert.equal(code, 0)
  }
  times.sort()
  assert.equal(api.memory.buffer, data)
  console.log({ probes, memory: data.byteLength, stride: next - e, rate, block,
    p50us: times[5000], p95us: times[9500], maxUs: times.at(-1),
    overPeriod: times.filter(t => t > block * 1e6 / rate).length })
  api.tzdm_destroy(next)
  api.tzdm_destroy(e)
}

if (process.argv.length < 3) throw new Error('Pass one or more production Wasm files')
for (const file of process.argv.slice(2)) {
  const module = new WebAssembly.Module(readFileSync(file))
  measure(module, 0)
  if (WebAssembly.Module.exports(module).some(e => e.name === 'tzdm_select_probes')) measure(module, 8)
}
