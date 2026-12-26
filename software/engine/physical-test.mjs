import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { createInstance } from '../contracts/rack-v2.mjs'
import { connect, descriptor, openPatch } from '../contracts/rack-v3.mjs'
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
  const modules = descriptor.registry.flatMap(({ variant, model, code }) =>
    ['a', 'b'].map(id => createInstance(id + code, variant.model, model.revision)))
  const rack = openPatch(JSON.stringify({ format: 'tzdm.rack', version: 2,
    sound: { modules, cables: [], monitor: null } })).rack
  const outputs = Object.entries(descriptor.sources).map(([key, spec]) => [key, spec.address])
  const inputs = []
  for (const [i, m] of modules.entries()) {
    const { slots } = descriptor.registry[Math.floor(i / 2)]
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
  assert.throws(() => compile(voiceLesson.patch, 1), { code: 'SHAPE' })
  assert.throws(() => compileRack(voice, 1))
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
