import assert from 'node:assert/strict'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { compileRack } from '../../engine/compile-v2.mjs'

// A fresh production Wasm instance. Drive its C API directly from recorded
// command receipts, including the actual stage and submission frames. Never
// infer time from a wall clock, the receipt order or the number of packets.
export function compareWindows(module, rate, actions, packets) {
  const api = new WebAssembly.Instance(module).exports
  const handle = api.tzdm_create(rate)
  assert.ok(handle)
  const ptr = api.tzdm_plan_buffer(handle)
  const plan = new Uint8Array(api.memory.buffer, ptr, api.tzdm_plan_bytes())
  const raw = new Float64Array(api.memory.buffer, api.tzdm_volts(handle), 2048)
  const monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(handle), 2048)
  let generation = 0, cursor = 0, index = 0, count = 0, filter
  function apply({ type, args, rack, revision }) {
    if (type === 'edit') {
      generation = revision
      filter = rack.sound.modules.findIndex(m => m.id === 'filter')
      plan.set(compileRack(rack, generation))
      assert.equal(api.tzdm_stage(handle, ptr), 0)
    } else if (type === 'schedule') {
      assert.deepEqual(args.slice(0, 2), ['filter', 'depth'])
      assert.equal(api.tzdm_set(handle, generation, args[3], filter, 2, args[2]), 0)
    } else if (type === 'panic') api.tzdm_panic(handle)
    else if (type === 'resume') assert.equal(api.tzdm_resume(handle, generation), 0)
    else {
      const fn = { noteOn: api.tzdm_note_on, noteOff: api.tzdm_note_off, cc1: api.tzdm_cc1 }
      assert.equal(fn[type](handle, generation, args.at(-1), ...args.slice(0, -1)), 0)
    }
  }
  function advance(end, packet) {
    assert.ok(end >= cursor)
    while (cursor < end) {
      while (actions[index]?.frame === cursor) apply(actions[index++])
      const n = Math.min(2048, end - cursor, (actions[index]?.frame ?? Infinity) - cursor)
      assert.ok(n > 0, 'action must be in submission order')
      assert.equal(api.tzdm_render(handle, n), 0)
      if (packet) {
        for (let i = 0; i < n; ++i) {
          const j = cursor + i - packet.frame
          assert.equal(packet.raw[j], raw[i], 'raw frame ' + (cursor + i))
          assert.equal(packet.samples[j], monitor[i], 'monitor frame ' + (cursor + i))
        }
        count += n
      }
      cursor += n
    }
  }
  for (const packet of packets) {
    assert.equal(packet.samples.length, Math.ceil(rate / 24))
    assert.equal(packet.raw.length, packet.samples.length)
    assert.equal(packet.peak, Math.max(...packet.samples.map(Math.abs)))
    advance(packet.frame)
    advance(packet.frame + packet.samples.length, packet)
  }
  assert.equal(index, actions.length)
  api.tzdm_destroy(handle)
  return count
}

const peak = samples => Math.max(...samples.map(Math.abs))

export function testVoiceProcessor(module, processor) {
  if (!process.env.ZIG) {
    console.log('SKIP R02 worklet parity. Set ZIG to Zig 0.14.1.')
    return
  }
  let pairs = 0
  for (const rate of [24000, 36000, 44100, 48000, 96000]) {
    const p = processor(module, rate)
    const rack = structuredClone(voiceLesson.patch)
    const actions = [], packets = []
    let id = 0, frame = 0, generation = 0
    const send = data => p.port.onmessage({ data: structuredClone(data) })
    function edit() {
      const plan = compileRack(rack, ++generation)
      send({ type: 'edit', generation, plan })
      actions.push({ frame, type: 'edit', revision: generation, rack: structuredClone(rack) })
    }
    function event(type, args, target = generation, expected = 0) {
      const [a, b, c] = args
      const fields = {
        noteOn: { owner: a, note: b, velocity: c }, noteOff: { owner: a, note: b },
        cc1: { value: a },
      }
      const data = { type, id: ++id, generation: target, offset: args.at(-1), ...fields[type] }
      send(data)
      const reply = p.messages.pop()
      assert.equal(reply.code, expected)
      if (!expected) {
        assert.equal(reply.frame, frame + (data.offset ?? 0))
        actions.push({ frame, type, args })
      }
      return data
    }
    function render(n) {
      const out = new Float32Array(n)
      assert.equal(p.process([], [[out]]), true)
      frame += n
      for (const message of p.messages.splice(0)) {
        if (message.type === 'scope') {
          packets.push(message)
          send({ type: 'credit' })
        } else assert.equal(message.type, 'applied')
      }
      return peak(out)
    }
    edit()
    render(0)
    assert.equal(p.generation, 0)
    render(1)
    const original = event('noteOn', [0, 60, 103, 0])
    event('noteOn', [1, 72, 80, 127])
    event('noteOff', [0, 60, 128])
    event('noteOn', [2, 48, 100, 2047])
    event('noteOff', [2, 48, 2048])
    event('noteOff', [1, 72, 4097])
    event('cc1', [120, 1])
    for (const n of [16, 64, 128, 192, 257, 512]) render(n)
    rack.sound.modules.reverse()
    edit()
    render(4099)
    event('noteOn', [0, 60, 111, 1], 1, 3)
    event('noteOn', [16, 60, 100, 1], 2, 1)
    event('cc1', [128, 1], 2, 1)
    send(original)
    assert.equal(p.messages.length, 0)
    for (let n = 0; n < rate * 0.15; n += 512) render(512)
    assert.equal(render(2048), 0)
    assert.ok(packets.some(packet => packet.peak > 0))
    // Route CC and velocity to real CV inputs. Test exact owner fallback
    // and same-frame ordering at the final MIX4 output.
    for (const cable of rack.sound.cables) {
      if (cable.to === 'filter.freq-cv') cable.from = '@test.cc1'
      if (cable.to === 'mix.cv1') cable.from = '@test.velocity'
    }
    edit()
    render(128)
    event('noteOn', [0, 60, 100, 0])
    event('cc1', [127, 1])
    event('noteOn', [15, 72, 50, 127])
    event('cc1', [0, 127])
    event('cc1', [100, 127])
    event('noteOff', [15, 72, 2048])
    event('noteOff', [0, 60, 4097])
    for (let i = 0; i < 10; ++i) render(1024)
    pairs += compareWindows(module, rate, actions, packets)
    send({ type: 'close' })
  }
  console.log('R02 offline worklet, five rates, raw/monitor pairs exact', pairs)
}
