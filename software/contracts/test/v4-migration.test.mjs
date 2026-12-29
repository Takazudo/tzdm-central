import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import * as old from '../rack-v3.mjs'
import { createCodec, guestKeys, openPatch } from '../rack-v4.mjs'
import { voiceLesson } from '../voice-lesson.mjs'
import { faults, studies } from './fixtures.mjs'

const codec = createCodec()
const vector = name => readFileSync(new URL('vectors-v3/' + name, import.meta.url))
const cases = JSON.parse(vector('cases.json'))
const error = code => ({ name: 'PatchError', code })

function compare(input, expected) {
  const before = Buffer.from(input)
  const opened = codec.dryRun(input)
  assert.equal(opened.mode, 'physical')
  assert.deepEqual(Buffer.from(codec.exportOriginal(opened)), before)
  assert.deepEqual(Buffer.from(input), before)
  assert.deepEqual(codec.dryRun(input), opened)
  const { groups, midi, ...projected } = structuredClone(opened.rack)
  assert.deepEqual([groups, midi], [[], []])
  projected.version = 3
  for (const m of projected.sound.modules) {
    delete m.faceRevision
    delete m.registryRevision
    delete m.planRevision
  }
  assert.deepEqual(Buffer.from(old.encodeRack(projected)), expected)
  assert.throws(() => old.validateRack(opened.rack))
  assert.throws(() => { opened.rack.sound.modules.pop() })
  const bytes = codec.encode(opened.rack)
  assert.deepEqual(codec.encode(codec.decode(bytes)), bytes)
  assert.deepEqual(codec.encode(codec.dryRun(bytes).rack), bytes)
  const changed = structuredClone(opened.rack)
  changed.layout.cameras.rack.zoom = 2
  assert.throws(() => codec.exportOriginal(opened, changed), error('LOSSY'))
}

test('frozen raw study and rack oracles, all v3 diagnostics and unchanged original exports', () => {
  assert.equal(openPatch, old.openPatch)
  for (const { text, hex, file, code, path, conflicts } of cases) {
    const input = hex ? Buffer.from(hex, 'hex') : Buffer.from(text)
    if (code) {
      assert.throws(() => openPatch(input), { ...error(code), path })
      // The v3 negative "version 4" fixture is a recognized but incomplete v4 rack.
      if (text === '{"format":"tzdm.rack","version":4}') assert.throws(() => codec.dryRun(input), error('SHAPE'))
      else assert.throws(() => codec.dryRun(input), { ...error(code), path })
    } else if (conflicts) {
      assert.deepEqual(codec.dryRun(input).conflicts, conflicts)
      assert.equal(codec.exportOriginal(codec.dryRun(input)), text)
    } else {
      compare(input, vector(file))
      compare(vector(file), vector(file))
    }
  }
  for (const { patch } of studies()) {
    const text = JSON.stringify(patch, null, 2) + '\r\n'
    compare(text, Buffer.from(old.encodeRack(openPatch(text).rack)))
  }
  for (const patch of faults()) {
    const text = JSON.stringify(patch)
    assert.throws(() => codec.dryRun(text), error(patch.format === 'tzdm.patch' && patch.version === 1 ? 'LEGACY' : 'VERSION'))
  }
  for (const version of [1, 2]) {
    const text = JSON.stringify({ format: 'tzdm.rack', version, sound: { modules: [], cables: [], monitor: null } })
    compare(text, Buffer.from(old.encodeRack(openPatch(text).rack)))
  }
  for (const text of [cases[0].text, cases[1].text, cases[2].text, vector('r02.json').toString()]) {
    const cap = JSON.parse(text).version === 3 ? 131072 : 32768
    assert.equal(codec.exportOriginal(codec.dryRun(text.padEnd(cap))), text.padEnd(cap))
    assert.throws(() => codec.dryRun(text.padEnd(cap + 1)), error('SIZE'))
  }
})

const [v4, v3, v1] = guestKeys
const empty = { [v4]: null, [v3]: null, [v1]: null }
test('explicit fan-out preview and confirmation retain the old rack including both kinds of conflict', () => {
  const patch = structuredClone(voiceLesson.patch)
  patch.sound.cables.push({ from: 'motion.env', to: 'tone.fold-cv' }, { from: '@test.gate', to: 'tone.bias-cv' })
  const text = JSON.stringify(patch)
  const opened = codec.dryRun(text)
  const guest = { ...empty, [v1]: text }
  assert.deepEqual(opened, old.openPatch(text))
  assert.equal(opened.mode, 'legacy')
  assert.throws(() => codec.encode(opened.rack))
  const split = { split: ['motion.env', '@test.gate'], remove: [], hp: 44 }
  assert.throws(() => codec.previewConversion(text, { ...split, split: [] }), error('CONVERSION'))
  assert.throws(() => codec.previewConversion(text, { ...split, hp: 43 }), error('CAPACITY'))
  const preview = codec.previewConversion(text, split)
  assert.deepEqual(preview.report.budget.hp, { before: 40, after: 44, limit: 44 })
  assert.equal(preview.report.limitV, 10)
  assert.deepEqual(preview.report.timing.map(t => t.afterSamples), [2, 2, 2, 2])
  assert.equal(preview.report.added.length, 2)
  const copy = preview.confirm()
  assert.equal(copy.version, 4)
  assert.throws(() => codec.exportOriginal(opened, copy), error('LOSSY'))
  const remove = { split: [], remove: ['cable-9', 'cable-10'], hp: 40 }
  const removed = codec.previewConversion(text, remove)
  assert.equal(removed.report.removed.length, 2)
  assert.equal(removed.confirm().sound.cables.length, 8)
  assert.throws(() => codec.guestWrite(guest, guest, copy), error('CONVERSION'))
  assert.throws(() => codec.guestWrite(guest, guest, copy, remove), error('CONVERSION'))
  assert.deepEqual(codec.guestWrite(guest, guest, copy, split), { key: v4, value: codec.save(copy) })
  assert.equal(guest[v1], codec.exportOriginal(opened))
})

test('restore stops on unreadable keys and denied writes leave acknowledgements and origin intact', () => {
  assert.deepEqual(guestKeys, ['tzdm.playground.v4', 'tzdm.playground.v3', 'tzdm.playground.v1'])
  assert.equal(codec.restoreGuest(empty), null)
  const values = { ...empty, [v1]: cases[0].text }
  assert.equal(codec.restoreGuest(values).key, v1)
  values[v3] = vector('r02.json').toString()
  const { key, opened } = codec.restoreGuest(values)
  assert.equal(key, v3)
  assert.equal(codec.guestWrite(values, values, opened.rack), null)
  const next = structuredClone(opened.rack)
  next.layout.cameras.rack.zoom = 2
  const intent = codec.guestWrite(values, values, next)
  assert.equal(intent.key, v4)
  const current = { ...values, [v4]: intent.value }
  assert.deepEqual(codec.restoreGuest(current).opened.rack, next)
  assert.throws(() => codec.guestWrite(values, current, next), error('STALE'))
  const state = { active: opened, history: [opened.rack], values }
  const before = structuredClone(state)
  for (const bad of [{ ...values, [v4]: 'bad' }, { ...values, [v3]: '' }, { ...values, [v4]: values[v3] },
    { ...values, [v4]: undefined }, { ...values, [v3]: values[v1] }, { ...values, [v4]: intent.value + 'x' }]) {
    assert.throws(() => { state.active = codec.restoreGuest(bad).opened })
    assert.throws(() => { state.values = codec.guestWrite(bad, bad, next) })
    assert.deepEqual(state, before)
  }
  next.sound.modules[0].params.hz = NaN
  assert.throws(() => { state.values = codec.guestWrite(values, values, next) }, error('RANGE'))
  assert.deepEqual(state, before)
})
