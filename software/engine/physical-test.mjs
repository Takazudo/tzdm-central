import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { createInstance } from '../contracts/rack-v2.mjs'
import { connect, descriptor, openPatch } from '../contracts/rack-v3.mjs'
import { migrateStudy } from '../contracts/patch.mjs'
import { lesson } from '../contracts/lesson.mjs'
import { voiceLesson } from '../contracts/voice-lesson.mjs'
import { compileRack } from './compile-v2.mjs'
import { compilePhysicalRack as compile } from './compile-v3.mjs'

const vector = name => JSON.parse(readFileSync(new URL('../contracts/test/vectors-v3/' + name + '.json', import.meta.url)))
const voice = vector('r02')

// Feed the C++ trace driver the same bytes sent to the production Wasm.
// Require equal statuses, builder images, raw doubles and monitor floats.
function replay(api, trace, exercise) {
  const requests = [], results = []
  const e = api.tzdm_create(48000), ptr = api.tzdm_plan_buffer(e)
  const image = new Uint8Array(api.memory.buffer, ptr, 3088)
  function record(op, status, ...args) {
    const cmd = new Float64Array(7)
    cmd.set([op.charCodeAt(0), status, ...args])
    requests.push(Buffer.from(cmd.buffer))
  }
  const execute = {
    plan(op, bytes, status = 0, length = 3088, ...edge) {
      record(op, status, length, ...edge)
      requests.push(Buffer.from(bytes))
      image.set(bytes)
      let result
      if (op === 'B') result = api.tzdm_validate_physical(ptr, length)
      if (op === 'M') result = api.tzdm_stage_physical_remap(e, ptr, length)
      if (op === 'X') result = api.tzdm_stage_physical_reset(e, ptr, length)
      if (op === 'C') {
        result = api.tzdm_connect_physical(ptr, length, ...edge)
        results.push(Buffer.from(image))
      }
      assert.equal(result, status, op)
      if (op !== 'C' || status) assert.deepEqual(image, bytes)
      return image
    },
    select(generation, addresses, status = 0) {
      const pointer = api.tzdm_probe_buffer(e)
      const targets = new Uint32Array(api.memory.buffer, pointer, 8)
      targets.fill(0)
      targets.set(addresses.slice(0, 8))
      record('D', status, generation, addresses.length)
      requests.push(Buffer.from(new Uint8Array(targets.buffer, pointer, 32)))
      assert.equal(api.tzdm_select_probes(e, generation, pointer, addresses.length), status)
    },
    read() {
      record('O', 0)
      const data = Buffer.from(new Uint8Array(api.memory.buffer, api.tzdm_probe_results(e), 40 * 8))
      results.push(data)
      return Array.from({ length: 8 }, (_, i) => {
        const pos = i * 40
        return { frame: Number(data.readBigUInt64LE(pos)), min: data.readDoubleLE(pos + 8),
          max: data.readDoubleLE(pos + 16), last: data.readDoubleLE(pos + 24),
          flags: data.readUInt32LE(pos + 32), frames: data.readUInt32LE(pos + 36) }
      })
    },
    event(op, status, ...args) {
      record(op, status, ...args)
      const name = { T: 'preview', A: 'cancel_preview', K: 'set', P: 'panic', U: 'resume' }[op]
      assert.equal(api['tzdm_' + name](e, ...args) ?? 0, status)
    },
    note(generation, offset = 0) {
      record('N', 0, generation, offset, 0, 60, 100)
      assert.equal(api.tzdm_note_on(e, generation, offset, 0, 60, 100), 0)
    },
    render(count) {
      record('R', 0, count)
      assert.equal(api.tzdm_render(e, count), 0)
      const raw = new Float64Array(api.memory.buffer, api.tzdm_volts(e), count)
      results.push(Buffer.from(new Uint8Array(raw.buffer, raw.byteOffset, raw.byteLength)),
        Buffer.from(new Uint8Array(raw.buffer, api.tzdm_monitor(e), count * 4)))
      return raw.slice()
    },
  }
  exercise(execute, e)
  api.tzdm_destroy(e)
  const expected = Buffer.concat(results)
  const native = execFileSync(trace, [], { input: Buffer.concat(requests), maxBuffer: expected.length + 1024 })
  assert(native.equals(expected), 'native and Wasm physical traces differ')
}

function routes({ plan }) {
  // The codes of ABI 2. receiver-test.mjs covers all twelve tuples on ABI 3.
  const registry = descriptor.registry.filter(e => e.code <= 8)
  const modules = registry.flatMap(({ variant, model, code }) =>
    ['a', 'b'].map(id => createInstance(id + code, variant.model, model.revision)))
  const rack = openPatch(JSON.stringify({ format: 'tzdm.rack', version: 2,
    sound: { modules, cables: [], monitor: null } })).rack
  const outputs = Object.entries(descriptor.sources).map(([key, spec]) => [key, spec.address])
  const inputs = []
  for (const [i, m] of modules.entries()) {
    const { slots } = registry[Math.floor(i / 2)]
    slots.outputs.forEach((port, j) => { if (port) outputs.push([m.id + '.' + port, 1 + i * 8 + j]) })
    slots.inputs.forEach((port, j) => { if (port) inputs.push([m.id + '.' + port, i, j]) })
  }
  let pairs = 0, self = 0
  const empty = compile(rack, 1)
  for (const [from, address] of outputs) for (const [to, node, input] of inputs) {
    const next = connect(rack, from, to)
    const image = compile(next, 1)
    assert.deepEqual(compile(connect(rack, to, from), 1), image)
    assert.deepEqual(plan('C', empty, 0, 3088, address, node, input), image)
    plan('B', image)
    const [other, otherNode, otherInput] = inputs.find(([key]) => key !== to)
    const [source, otherAddress] = outputs.find(([key]) => key !== from)
    const invalid = structuredClone(next)
    invalid.sound.cables.push({ id: 'bad', from, to: other })
    assert.throws(() => compile(invalid, 1), { code: 'OCCUPIED_OUT' })
    invalid.sound.cables[1] = { id: 'bad', from: source, to }
    assert.throws(() => compile(invalid, 1), { code: 'OCCUPIED_IN' })
    plan('C', image, 1, 3088, otherAddress, node, input)
    plan('C', image, 1, 3088, address, otherNode, otherInput)
    const branch = image.slice()
    new DataView(branch.buffer).setUint32(16 + 96 * otherNode + 52 + 4 * otherInput, address, true)
    plan('B', branch, 1)
    ++pairs
    if (from.startsWith(modules[node].id + '.')) ++self
  }
  assert.deepEqual([pairs, self], [924, 48])
  console.log('PASS physical JS/native/Wasm', pairs, 'pairs, both starts,', self, 'self, occupied OUT/IN refused')
}

export function testPhysical(api, trace) {
  replay(api, trace, routes)
  replay(api, trace, ({ plan, render, select, read }) => {
    const modules = Array.from({ length: 32 }, (_, i) => createInstance('m' + i, 'tzdm-b-mult', 1))
    const cables = modules.flatMap(({ id }, i) => [
      { from: id + '.a-out-1', to: 'm' + ((i + 1) % 32) + '.a-in' },
      { from: id + '.b-out-3', to: 'm' + ((i + 1) % 32) + '.b-in' },
    ])
    const rack = openPatch(JSON.stringify({ format: 'tzdm.rack', version: 2,
      sound: { modules, cables, monitor: 'm31.b-out-3' } })).rack
    plan('M', compile(rack, 1))
    render(1)
    select(1, [254, 355])
    render(2048)
    assert(read().slice(0, 2).every(r => r.flags === 1 && r.last === 0))
  })
  replay(api, trace, readings)
  replay(api, trace, audition)
  const plain = [], probed = []
  for (const result of [plain, probed]) replay(api, trace, (driver, e) => {
    driver.plan('X', compile(voice, 1))
    driver.render(1)
    driver.note(1)
    if (result === probed) driver.select(1, [2, 270, 258, 265, 9, 268, 17, 41])
    for (const frames of [1, 16, 64, 128, 192, 257, 512, 2048, 2048, 2048, 3]) {
      result.push(driver.render(frames), new Float32Array(api.memory.buffer, api.tzdm_monitor(e), frames).slice())
      if (result === probed) driver.read()
    }
  })
  assert.deepEqual(probed, plain)
  console.log('PASS native/Wasm probes, delayed IN, normal, gate hysteresis, audition and no-probe parity')
  assert.throws(() => compile(voiceLesson.patch, 1), { code: 'SHAPE' })
  assert.throws(() => compileRack(voice, 1))
  for (const code of ['DUPLICATE', 'OCCUPIED_OUT']) {
    const duplicate = structuredClone(voice)
    duplicate.sound.cables.push({ ...voice.sound.cables[0],
      id: code === 'DUPLICATE' ? voice.sound.cables[0].id : 'new' })
    assert.throws(() => compile(duplicate, 1), { code })
  }
  assert.deepEqual(compile(voice, 1), compileRack(voiceLesson.patch, 1))
  const moved = structuredClone(voice)
  moved.layout.diagram.positions[0].x++
  assert.deepEqual(compile(moved, 1), compile(voice, 1))
  for (const [from, to, code] of [['source.tri', 'filter.lp', 'DIRECTION'],
    ['tone.in', 'source.tri', 'DIRECTION'], ['bad.out', 'source.pitch', 'PORT']]) {
    const invalid = structuredClone(voice)
    invalid.sound.cables = [{ id: 'bad', from, to }]
    assert.throws(() => compile(invalid, 1), { code })
  }
  replay(api, trace, ({ plan, note, render }, e) => {
    const initial = compile(voice, 1)
    const abi1 = compileRack(migrateStudy(lesson.patch), 1)
    plan('B', abi1, 1)
    assert.equal(api.tzdm_validate(api.tzdm_plan_buffer(e)), 0)
    const bad = initial.slice()
    bad[0] = 3
    plan('X', bad, 1)
    for (const length of [0, 3087, 3089]) {
      for (const op of ['B', 'M', 'X']) plan(op, initial, 1, length)
    }
    plan('C', initial, 1, 3088, 2, 0, 0) // reserved OSC input
    for (const address of [0, 5, 15, 257, 261, 0xffffffff]) plan('C', initial, 1, 3088, address, 2, 1)
    plan('M', initial)
    plan('X', compile(voice, 2), 4)
    note(1, 1)
    render(0)
    assert.equal(api.tzdm_generation(e), 0)
    render(128)
    plan('M', initial, 3)
    for (const from of ['source.tri', '@test.gate']) {
      const legacy = structuredClone(voiceLesson.patch)
      legacy.sound.cables.push({ from, to: 'split.b-in' })
      const image = compileRack(legacy, 2)
      plan('B', image, 1)
      assert.equal(api.tzdm_validate(api.tzdm_plan_buffer(e)), 0)
      plan('M', image, 1)
      plan('X', image, 1)
    }
    assert(render(128).some(Boolean))
    assert.equal(api.tzdm_generation(e), 1)
    plan('M', compile(voice, 2))
    assert(render(128).some(Boolean))
    plan('X', compile(voice, 3))
    assert(render(128).every(v => !v))
    plan('X', compile(vector('feedback'), 4))
    render(128)
  })
}

function readings({ plan, select, read, note, render, event }) {
  plan('M', compile(voice, 1))
  select(1, [2], 4)
  render(1)
  select(1, [2, 270, 258, 265, 9, 268, 17, 41])
  for (const invalid of [[0], [5], [261], [263], [357], [0xffffffff], [2, 2]]) select(1, invalid, 1)
  select(1, Array(9).fill(2), 2)
  select(2, [], 3)
  note(1)
  render(1)
  const first = read()
  assert.deepEqual(first[1], { frame: 1, frames: 1, min: -5, max: -5, last: -5, flags: 1 })
  assert.equal(first[2].last, 5)
  assert.equal(first[3].last, 0)
  assert.equal(first[3].flags, 9)
  assert.equal(first[7].flags, 0) // monitored, no physical consumer
  render(0)
  assert.deepEqual(read(), first)
  render(1)
  const second = read()
  assert.equal(second[1].last, first[0].last)
  assert.equal(second[3].last, 5)
  assert.equal(second[3].flags, 25)
  render(2048)
  const held = read()
  assert.equal(held[5].flags, 4)
  assert.equal(held[5].last, held[6].last)
  assert.equal(held[5].last, 8)
  assert.equal(held[0].frame, 3)
  assert.equal(held[0].frames, 2048)
  assert(held[0].min < -4.9 && held[0].max > 4.9)
  const withZero = connect(voice, '@test.cc1', 'split.b-in')
  plan('X', compile(withZero, 2))
  render(1)
  assert(read().every(r => !r.frames))
  select(2, [267, 268, 20, 271])
  note(2)
  render(2048)
  const zero = read()
  assert.equal(zero[0].last, 8)
  assert.equal(zero[1].flags, 1)
  assert.equal(zero[1].last, 0)
  assert.equal(zero[2].last, 0)
  assert.equal(zero[3].flags, 2)
  // A connected rising audio signal drives ASR SIG across both thresholds.
  const cross = structuredClone(voice)
  cross.sound.cables[1].from = 'source.sin'
  cross.sound.cables[0].from = 'source.saw'
  cross.sound.cables[5].from = '@test.gate'
  plan('X', compile(cross, 3))
  render(1)
  select(3, [1, 265, 3, 262, 258, 270])
  note(3)
  let high = false, edges = 0, previous
  for (let i = 0; i < 1024; i++) {
    render(1)
    const snapshot = read()
    if (previous) for (const index of [0, 2, 4]) assert.equal(snapshot[index + 1].last, previous[index].last)
    const sig = snapshot[1]
    const was = high
    if (sig.last >= 2) high = true
    if (sig.last <= 1.2) high = false
    if (was !== high) ++edges
    assert.equal(!!(sig.flags & 16), high)
    previous = snapshot
  }
  assert(edges > 1)
  event('P', 0)
  render(128)
  assert.equal(read()[4].last, 0)
}

function audition({ plan, event, render }) {
  const source = structuredClone(vector('r01'))
  source.sound.monitor = 'source.tri'
  const start = compile(source, 1)
  plan('M', start)
  render(1)
  event('T', 3, 2, 0, 0, 330)
  event('T', 1, 1, 0, 1, 110)
  event('T', 1, 1, 0, 0, 441)
  event('T', 0, 1, 0, 0, 330)
  render(0)
  event('T', 4, 1, 0, 0, 220)
  event('A', 4, 1)
  plan('M', compile(source, 2), 4)
  const heard = render(2048)
  event('T', 4, 1, 2, 0, 0.5)
  event('A', 0, 1)
  const restored = render(2048)
  const slope = data => Math.abs(data[2047] - data[2046]) * 48000 / 20
  assert(Math.abs(slope(heard) - 330) < 1)
  assert(Math.abs(slope(restored) - 110) < 1)
  event('A', 1, 1)
  event('T', 0, 1, 0, 0, 220)
  render(128)
  for (let i = 0; i < 128; i++) event('K', 0, 1, 8192, 0, 0, 330)
  event('T', 2, 1, 0, 0, 330)
  event('A', 2, 1)
  event('P', 0)
  event('U', 0, 1)
  assert(Math.abs(slope(render(2048)) - 110) < 1)
}
