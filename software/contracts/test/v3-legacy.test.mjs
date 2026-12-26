import assert from 'node:assert/strict'
import test from 'node:test'
import { lesson } from '../lesson.mjs'
import * as old from '../rack-v2.mjs'
import { voiceLesson } from '../voice-lesson.mjs'
import { encodeRack, exportOriginal, openPatch, previewConversion, saveRack } from '../rack-v3.mjs'
import { faults, studies } from './fixtures.mjs'

const error = code => ({ name: 'PatchError', code })
const open = patch => openPatch(JSON.stringify(patch))
const fold = id => old.createInstance(id, 'tzdm-fold', 1)
const empty = version => ({ format: 'tzdm.rack', version, sound: { modules: [], cables: [], monitor: null } })

function roundTrip(rack) {
  const bytes = encodeRack(rack)
  const next = openPatch(bytes).rack
  assert.deepEqual(next, rack)
  assert.deepEqual(encodeRack(next), bytes)
  assert.deepEqual(encodeRack(openPatch(encodeRack(next)).rack), bytes)
}

test('G1 · all 12 studies, both rack versions, empty and published lessons retain exact pins and sound', () => {
  for (const patch of [lesson.patch, ...Array.from(studies(), s => s.patch), old.migrateStudy(lesson.patch),
    voiceLesson.patch, empty(1), empty(2)]) {
    const text = JSON.stringify(patch, null, '\t') + '\r\n'
    const expected = old.openPatch(text)
    const opened = openPatch(new TextEncoder().encode(text))
    assert.deepEqual(opened.source, { format: patch.format, version: patch.version })
    assert.equal(opened.mode, 'physical')
    assert.equal(exportOriginal(opened), text)
    const { rack } = opened
    const sound = { ...rack.sound, cables: rack.sound.cables.map(({ from, to }) => ({ from, to })) }
    assert.deepEqual(sound, expected.sound)
    const { placements } = rack.layout.rack
    assert.deepEqual(placements.map(p => p.id), expected.sound.modules.map(m => m.id))
    assert.deepEqual(placements.map(p => p.left), expected.version === 2 && placements.length
      ? [0, 8, 14, 16, 22, 30] : [0, 8, 14].slice(0, placements.length))
    roundTrip(rack)
    assert.throws(() => old.openPatch(saveRack(rack)))
  }
  for (const patch of faults()) {
    const known = patch.format === 'tzdm.patch' && patch.version === 1
    assert.throws(() => open(patch), error(known ? 'LEGACY' : 'VERSION'))
  }
})

test('partial legacy view, both opaque kinds, reordered instances, feedback and ID collisions', () => {
  const patch = old.migrateStudy(lesson.patch)
  patch.sound.modules.reverse()
  patch.sound.modules.push(fold('cable-1'))
  patch.sound.cables.push({ from: 'tone.out', to: 'cable-1.in' }, { from: 'cable-1.out', to: 'tone.bias-cv' })
  patch.view = { panX: -2.5, panY: 16384, zoom: 0.125, positions: [{ id: 'source', x: 0, y: 0 }] }
  patch.bindings = [{ kind: 'macro', id: 'm', target: 'tone.bias' }, { kind: 'device', id: 'd', target: 'source.hz' }]
  const opened = open(patch)
  const { rack } = opened
  assert.equal(rack.sound.cables[0].id, 'cable-2')
  assert.deepEqual(rack.bindings, { legacy: patch.bindings, macros: [] })
  assert.deepEqual(rack.layout.cameras.diagram, { panX: -2.5, panY: 16384, zoom: 0.125 })
  assert.deepEqual(rack.layout.cameras.rack, { panX: 0, panY: 0, zoom: 1 })
  const positions = rack.layout.diagram.positions
  assert.deepEqual(positions, [
    { id: 'cable-1', x: 360, y: 0 }, { id: 'motion', x: 0, y: 320 },
    { id: 'source', x: 0, y: 0 }, { id: 'tone', x: 360, y: 320 },
  ])
  assert.deepEqual(rack.sound.modules, patch.sound.modules)
  assert.equal(exportOriginal(opened), JSON.stringify(patch))
  patch.sound.modules.reverse()
  patch.sound.cables.reverse()
  assert.deepEqual(open(patch).rack.layout.diagram.positions, positions)
  roundTrip(rack)
  const changed = structuredClone(rack)
  changed.sound.monitor = null
  changed.bindings.legacy.pop()
  changed.layout.cameras.rack.zoom = 2
  assert.throws(() => exportOriginal(opened, changed), {
    ...error('LOSSY'), details: { mode: 'physical', differences: ['sound', 'bindings', 'layout'] },
  })
})

function fanout() {
  const patch = structuredClone(voiceLesson.patch)
  patch.sound.cables.push({ from: 'motion.env', to: 'tone.fold-cv' }, { from: '@test.gate', to: 'tone.bias-cv' })
  patch.bindings = [{ kind: 'macro', id: 'old', target: 'tone.bias' }]
  patch.view = { panX: 0, panY: -44, zoom: 4, positions: [{ id: 'split', x: 99, y: -10 }] }
  return JSON.stringify(patch, null, 1) + '\n'
}

test('ordinary and strip fan-out stay frozen in legacy playback until explicit removal or real splits', () => {
  const original = fanout()
  const opened = openPatch(original)
  assert.equal(opened.mode, 'legacy')
  assert.deepEqual(opened.conflicts, [
    { from: '@test.gate', destinations: [{ id: 'cable-2', to: 'motion.sig' }, { id: 'cable-10', to: 'tone.bias-cv' }] },
    { from: 'motion.env', destinations: [{ id: 'cable-3', to: 'split.a-in' }, { id: 'cable-9', to: 'tone.fold-cv' }] },
  ])
  assert.deepEqual(opened.rack, old.openPatch(original))
  assert.throws(() => { opened.rack.sound.cables.pop() })
  assert.throws(() => saveRack(opened.rack))
  const remove = previewConversion(original, { remove: ['cable-9', 'cable-10'], split: [], hp: 40 })
  assert.equal(remove.report.removed.length, 2)
  assert.deepEqual(remove.report.timing, [])
  assert.deepEqual(remove.confirm().sound, open(voiceLesson.patch).rack.sound)

  const mixed = previewConversion(original, { remove: ['cable-10'], split: ['motion.env'], hp: 42 })
  assert.deepEqual(mixed.report.budget, {
    hp: { before: 40, after: 42, limit: 42 }, modules: { before: 6, after: 7, limit: 32 },
    cables: { before: 10, after: 10, limit: 64 },
  })
  const preview = previewConversion(original, { remove: [], split: ['motion.env', '@test.gate'], hp: 44 })
  const { report } = preview
  assert.deepEqual(report.bindings, { preserved: 1, disabled: 0 })
  assert.equal(report.limitV, 10)
  assert.equal(report.timing.length, 4)
  assert(report.timing.every(t => t.beforeSamples === 1 && t.afterSamples === 2))
  assert.equal(report.added.length, 2)
  assert.deepEqual(report.placements.slice(-2).map(p => p.left), [40, 42])
  assert.throws(() => { report.cables[0].from = 'bad' })
  const copy = preview.confirm()
  assert.deepEqual(copy.bindings.legacy, opened.rack.bindings)
  assert.deepEqual(copy.layout.diagram.positions.find(p => p.id === 'split'), opened.rack.view.positions[0])
  assert.equal(copy.sound.cables.length, 12)
  assert.deepEqual(copy.sound.cables.slice(-2), [
    { id: 'cable-11', from: '@test.gate', to: 'split-1.a-in' },
    { id: 'cable-12', from: 'motion.env', to: 'split-2.a-in' },
  ])
  roundTrip(copy)
  assert.equal(exportOriginal(opened), original)
  assert.throws(() => exportOriginal(opened, copy), error('LOSSY'))
})

function branched(version, count, edges) {
  const rack = empty(version)
  const modules = Array.from({ length: count }, (_, i) => fold(i ? 'n' + i : 'split-1'))
  const cables = modules.flatMap(m => ['in', 'fold-cv', 'bias-cv'].map(key =>
    ({ from: 'split-1.out', to: m.id + '.' + key }))).slice(0, edges)
  return old.saveRack({ ...rack, sound: { modules, cables, monitor: 'split-1.out' } })
}

test('a real cascade uses six outputs per module with per-route delays and collision-free identities', () => {
  const original = branched(1, 3, 7)
  const { report, confirm } = previewConversion(original, { split: ['split-1.out'], remove: [], hp: 22 })
  assert.deepEqual(report.added.map(m => m.id), ['split-2', 'split-3'])
  assert.deepEqual(report.timing.map(t => t.afterSamples), [2, 2, 2, 2, 2, 3, 3])
  assert.equal(report.cables.at(-1).from, 'split-2.a-out-1')
  assert.equal(report.cables.at(-1).to, 'split-3.a-in')
  assert.equal(confirm().sound.monitor, 'split-1.out')
  roundTrip(confirm())
})

test('failed HP, module and cable conversions preserve the exact original, including a full legacy rack', () => {
  for (const [count, edges, hp, limit] of [[3, 7, 21, 'hp'], [32, 2, 512, 'modules'],
    [22, 64, 512, 'cables'], [32, 64, 512, 'cables']]) {
    const original = branched(1, count, edges)
    const opened = openPatch(original)
    const before = structuredClone(opened)
    assert.throws(() => previewConversion(original, { split: ['split-1.out'], remove: [], hp }), e => {
      const usage = e.details.report.budget[limit]
      return e.code === 'CAPACITY' && usage.after > usage.limit
    })
    assert.equal(exportOriginal(opened), original)
    assert.deepEqual(opened, before)
  }
  for (const [remove, split] of [[[], []], [['cable-1'], []], [['missing'], []],
    [['cable-9', 'cable-9'], ['@test.gate']], [[], ['motion.env', 'motion.env']],
    [['cable-10'], ['@test.gate', 'motion.env']]]) {
    assert.throws(() => previewConversion(fanout(), { remove, split, hp: 84 }), error('CONVERSION'))
  }
  assert.throws(() => previewConversion('{"version":1}', {}), error('VERSION'))
  assert.throws(() => previewConversion(JSON.stringify(lesson.patch), {}), error('CONVERSION'))
})
