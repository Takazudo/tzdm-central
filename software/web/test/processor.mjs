import { testPressure } from './pressure.mjs'
import { testVoiceProcessor } from './voice.mjs'
import assert from 'node:assert/strict'
import { lesson } from '../../contracts/lesson.mjs'
import { migrateStudy } from '../../contracts/patch.mjs'
import { compileRack } from '../../engine/compile.mjs'

// Run the production processor with a synchronous, structured-cloning port
// and compare its samples with a separate engine driven one frame at a time.
let Processor
globalThis.AudioWorkletProcessor = class {
  messages = []
  port = { postMessage: data => this.messages.push(structuredClone(data)), close: () => {} }
}
globalThis.registerProcessor = (name, implementation) => {
  assert.equal(name, 'tzdm-rack')
  Processor = implementation
}
await import('../worklet.mjs')

export function processor(module, rate, options) {
  globalThis.sampleRate = rate
  return new Processor({ processorOptions: { module, ...options } })
}

export function testProcessor(module) {
  for (const rate of [44100, 48000, 96000]) {
    const rack = migrateStudy(lesson.patch)
    const p = processor(module, rate)
    let sequence = 0
    const send = data => p.port.onmessage({ data })
    const api = new WebAssembly.Instance(module).exports
    const engine = api.tzdm_create(rate)
    const point = new Float32Array(api.memory.buffer, api.tzdm_monitor(engine), 1)
    const trace = []
    const calls = []
    const buffers = [p.monitor, p.plan, p.packet.samples, p.delivery.samples]
    const exports = p.api
    p.api = { ...exports, tzdm_render(handle, frames) {
      calls.push(frames)
      return exports.tzdm_render(handle, frames)
    } }
    function stage(generation) {
      const plan = compileRack(rack, generation)
      const ptr = api.tzdm_plan_buffer(engine)
      new Uint8Array(api.memory.buffer, ptr, plan.length).set(plan)
      assert.equal(api.tzdm_stage(engine, ptr), 0)
      send({ type: 'edit', generation, plan })
      assert.equal(p.generation, api.tzdm_generation(engine))
    }
    function render(length) {
      const out = new Float32Array(length).fill(NaN)
      calls.length = 0
      assert.ok(p.process([], [[out]]))
      const blocks = []
      for (let i = 0; i < length; i += 2048) blocks.push(Math.min(2048, length - i))
      assert.deepEqual(calls, blocks)
      for (const sample of out) {
        assert.equal(api.tzdm_render(engine, 1), 0)
        assert.equal(sample, point[0], 'frame ' + trace.length)
        assert.ok(Number.isFinite(sample) && Math.abs(sample) <= 0.25)
        trace.push(sample)
      }
      assert.equal(p.generation, api.tzdm_generation(engine))
      return out
    }
    function control(offset, value) {
      send({ type: 'control', id: ++sequence, generation: 1, node: 0, slot: 0, offset, value })
      assert.equal(p.messages.pop().code, 0)
      assert.equal(api.tzdm_set(engine, 1, offset, 0, 0, value), 0)
    }
    function checkScope(frame) {
      const packet = p.messages.findLast(m => m.type === 'scope')
      assert.equal(packet.frame, frame)
      assert.deepEqual([...packet.samples], trace.slice(frame, frame + Math.ceil(rate / 24)))
      assert.equal(packet.peak, Math.max(...packet.samples.map(Math.abs)))
      send({ type: 'credit' })
    }

    stage(1)
    render(0)
    assert.deepEqual(p.messages, [])
    for (const n of [1, 16, 64, 128, 192, 257, 512, 3]) render(n)
    assert.deepEqual(p.messages, [{ type: 'applied', generation: 1, abi: 1, frame: 0 }])
    assert.ok(trace.some(x => x !== 0))
    for (const offset of [4098, 2048, 0, 2047, 4096, 2048, 5111]) control(offset, 150 + offset % 120)
    render(0)
    render(4099)
    checkScope(0)
    assert.equal(p.messages.length, 2) // no credit during the long request

    const before = trace.length
    const window = Math.ceil(rate / 24)
    const next = Math.floor(before / window) * window
    rack.sound.cables[1].to = 'tone.bias-cv'
    rack.sound.modules.reverse()
    stage(2)
    assert.equal(api.tzdm_set(engine, 2, 5111 - 4099, 2, 0, 221), 0)
    render(window - before % window)
    checkScope(next)
    render(window)
    checkScope(next + window)
    rack.sound.cables.pop()
    stage(3)
    render(257)

    // A complete image with an impossible monitor must leave the live graph intact.
    const plan = compileRack(rack, 4)
    plan[12] = 255
    send({ type: 'edit', generation: 4, plan })
    assert.deepEqual(p.messages.pop(), { type: 'rejected', generation: 4, code: 1 })
    render(512)
    assert.equal(p.generation, 3)
    rack.sound.monitor = null
    stage(5)
    assert.ok(render(4099).every(x => x === 0))
    rack.sound.monitor = 'motion.env'
    stage(6)
    assert.ok(render(128).some(x => x > 0))
    assert.equal(p.monitor, buffers[0])
    assert.equal(p.plan, buffers[1])
    assert.deepEqual(new Set([p.packet.samples, p.delivery.samples]), new Set(buffers.slice(2)))
    for (let id = 0; id <= 128; ++id) {
      send({ type: 'control', id: ++sequence, generation: 6, node: 2, slot: 0, offset: 10000, value: 200 })
      assert.equal(p.messages.pop().code, id === 128 ? 2 : 0)
    }
    // Corrupt the final chunk. No partial sound or acknowledgement escapes.
    stage(7)
    assert.equal(p.api.tzdm_set(p.engine, 7, 0, 2, 0, 200), 2) // still full after remap
    let chunks = 0
    p.api.tzdm_render = (handle, frames) => {
      const result = exports.tzdm_render(handle, frames)
      if (++chunks === 3) p.monitor[2] = NaN
      return result
    }
    const bad = new Float32Array(4099).fill(1)
    const count = p.messages.length
    assert.equal(p.process([], [[bad]]), false)
    assert.ok(bad.every(x => x === 0))
    assert.deepEqual(p.messages.slice(count).map(m => m.type), ['fatal'])
    send({ type: 'close' })
    assert.equal(p.engine, 0)
    api.tzdm_destroy(engine)
    console.log('Offline processor vs single-frame Wasm:', rate, 'Hz,', trace.length, 'samples exact')
  }
  testVoiceProcessor(module, processor)
  if (process.env.ZIG) testPressure(module, processor)
}
