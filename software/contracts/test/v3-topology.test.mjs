import assert from 'node:assert/strict'
import test from 'node:test'
import { createInstance, registry, sources, testVoltages } from '../rack-v2.mjs'
import { registry as extended } from '../registry-v3.mjs'
import { voiceLesson } from '../voice-lesson.mjs'
import {
  connect, descriptor, duplicateInstance, inputConnection, movePlacement, movePlug,
  openPatch, removeInstance, saveRack, unplug,
} from '../rack-v3.mjs'

const open = patch => openPatch(JSON.stringify(patch)).rack
const voice = open(voiceLesson.patch)
const error = code => ({ name: 'PatchError', code })

test('G2 · 42 OUT × 22 IN, both starts, every tuple twice including self and all four test sockets', () => {
  const modules = [], outputs = Object.keys(sources), inputs = []
  for (const { code, model, variant } of registry) {
    for (const prefix of ['first', 'second']) {
      const id = prefix + code
      modules.push(createInstance(id, variant.model, model.revision))
      for (const [key, spec] of Object.entries(model.ports)) {
        const addresses = spec.direction === 'out' ? outputs : inputs
        addresses.push(id + '.' + key)
      }
    }
  }
  const rack = open({ format: 'tzdm.rack', version: 2, sound: { modules, cables: [], monitor: 'first4.tri' } })
  assert.deepEqual([outputs.length, inputs.length], [42, 22])
  for (const from of outputs) {
    for (const to of inputs) {
      const forward = connect(rack, from, to)
      const reverse = connect(rack, to, from)
      assert.deepEqual(forward.sound.cables, [{ id: 'cable-1', from, to }])
      assert.deepEqual(reverse, forward)
      assert.equal(forward.sound.monitor, rack.sound.monitor)
      assert.equal(forward.sound.modules.length, 16)
    }
    const used = connect(rack, from, inputs[0])
    assert.throws(() => connect(used, inputs[1], from), error('OCCUPIED_OUT'))
    assert.throws(() => connect(rack, from, outputs[0]), error('DIRECTION'))
  }
  for (const to of inputs) {
    const used = connect(rack, outputs[0], to)
    assert.throws(() => connect(used, outputs[1], to), error('OCCUPIED_IN'))
    assert.throws(() => connect(rack, to, inputs[0]), error('DIRECTION'))
  }
  assert.deepEqual(rack.sound.cables, [])
})

test('physical exports keep every sparse host slot and remove legacy fan-out permissions', () => {
  for (const [i, { code, slots, model, variant }] of descriptor.registry.entries()) {
    assert.equal(code, extended[i].code)
    assert.deepEqual(slots, extended[i].slots)
    assert.equal(variant.id, extended[i].variant.id)
    for (const [id, spec] of Object.entries(model.ports)) {
      if (spec.direction === 'in') assert.equal(spec.writers, 1)
      else {
        assert.equal(spec.fanOut, false)
        assert.equal(extended[i].model.ports[id].fanOut, true)
      }
    }
  }
  for (const [id, spec] of Object.entries(descriptor.sources)) {
    assert.equal(spec.fanOut, false)
    assert.equal(spec.address, sources[id].address)
  }
})

test('moving either plug retains the edge, occupied or stale refusals leave the source unchanged', () => {
  const before = saveRack(voice)
  const id = 'cable-6'
  const moved = movePlug(voice, id, 'source.tri', 'source.saw')
  const both = movePlug(moved, id, 'tone.in', 'tone.fold-cv')
  assert.deepEqual(both.sound.cables[5], { id, from: 'source.saw', to: 'tone.fold-cv' })
  assert.equal(both.sound.cables.length, 8)
  assert.equal(movePlug(both, id, 'source.saw', 'source.saw'), both)
  assert.throws(() => movePlug(moved, id, 'source.tri', 'source.sin'), error('STALE'))
  assert.throws(() => movePlug(voice, 'absent', 'source.tri', 'source.sin'), error('STALE'))
  assert.throws(() => movePlug(voice, id, 'source.tri', 'motion.env'), error('OCCUPIED_OUT'))
  assert.throws(() => movePlug(voice, id, 'tone.in', 'mix.in1'), error('OCCUPIED_IN'))
  assert.throws(() => movePlug(voice, id, 'tone.in', 'source.pul'), error('DIRECTION'))
  assert.throws(() => unplug(voice, id, 'source.saw'), error('STALE'))
  for (const bad of ['source.triangle', 'motion.eoc', 'split.a-out-4', 'filter.hp', 'tone.out.extra',
    'mix.constructor', 'mix.in2', 'gone.tri', '@test.note', ['@test.pitch'], 257, null]) {
    assert.throws(() => connect(voice, bad, 'tone.bias-cv'), error('PORT'))
  }
  const cut = unplug(voice, id, 'tone.in')
  const reconnected = connect(cut, 'tone.in', 'source.tri', [voice])
  assert.equal(reconnected.sound.cables.at(-1).id, 'cable-9')
  assert.equal(saveRack(voice), before)
})

test('B-MULT B follows A until a connected zero signal breaks the normal', () => {
  const input = 'split.b-in'
  assert.deepEqual(inputConnection(voice, input), { connected: false, normal: 'split.a-in', from: 'motion.env' })
  assert.equal(testVoltages(60, false, 0, 0)['@test.cc1'], 0)
  const patched = connect(voice, input, '@test.cc1')
  assert.deepEqual(inputConnection(patched, input), { connected: true, from: '@test.cc1' })
  assert.deepEqual(inputConnection(unplug(voice, 'cable-3', 'motion.env'), input),
    { connected: false, normal: 'split.a-in', from: null })
  assert.deepEqual(inputConnection(voice, 'tone.fold-cv'), { connected: false, from: null, normalV: 0 })
  assert.deepEqual(unplug(patched, 'cable-9', input), voice)
})

test('layout moves preserve sound order and the other projection, invalid and locked moves fail', () => {
  const moved = movePlacement(voice, 'tone', 'row-1', 40)
  assert.deepEqual(moved.sound, voice.sound)
  assert.deepEqual(moved.layout.diagram, voice.layout.diagram)
  assert.equal(moved.layout.rack.placements[3].left, 40)
  assert.throws(() => movePlacement(moved, 'tone', 'row-1', 39), error('OVERLAP'))
  assert.throws(() => movePlacement(moved, 'tone', 'row-1', 79), error('RANGE'))
  const copy = structuredClone(moved)
  copy.layout.rack.placements[3].locked = true
  copy.layout.diagram.positions[0].x = -45
  copy.layout.cameras.diagram.zoom = 8
  assert.deepEqual(open(copy).sound, voice.sound)
  assert.equal(open(copy).layout.cameras.rack.zoom, 1)
  assert.throws(() => movePlacement(copy, 'tone', 'row-1', 16), error('LOCKED'))
  assert.throws(() => removeInstance(copy, 'tone'), error('LOCKED'))
})

test('duplicate reserves history and orphan IDs, removal silences the tap and disables both binding kinds', () => {
  const here = { row: 'row-1', left: 40, x: -100, y: 25 }
  const draft = structuredClone(duplicateInstance(voice, 'tone', here))
  draft.sound.monitor = 'module-1.out'
  draft.bindings.legacy.push({ kind: 'device', id: 'old', target: 'module-1.depth' })
  draft.bindings.macros.push({ slot: 8, target: 'module-1.bias' }, { slot: 1, target: 'tone.fold' })
  const bound = connect(draft, 'module-1.in', 'source.pul')
  const removed = removeInstance(bound, 'module-1')
  assert.equal(removed.sound.monitor, null)
  assert.deepEqual(removed.sound.cables, voice.sound.cables)
  assert.deepEqual(removed.layout, voice.layout)
  assert.deepEqual(removed.bindings, {
    legacy: [{ kind: 'device', id: 'old', target: null, orphan: 'module-1.depth' }],
    macros: [{ slot: 8, target: null, orphan: 'module-1.bias' }, { slot: 1, target: 'tone.fold' }],
  })
  assert.deepEqual(open(removed), removed)
  const next = duplicateInstance(removed, 'tone', here)
  assert.equal(next.sound.modules.at(-1).id, 'module-2')
  assert.deepEqual(next.sound.modules.at(-1).params, voice.sound.modules[3].params)
  assert.deepEqual(next.bindings, removed.bindings)
  assert.deepEqual(next.sound.cables, removed.sound.cables)
  assert.equal(duplicateInstance(voice, 'tone', here, [bound, next]).sound.modules.at(-1).id, 'module-3')
  assert.equal(bound.bindings.macros[0].target, 'module-1.bias')
  assert.deepEqual(open(bound), bound)
})
