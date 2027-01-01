import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { createCodec, limits } from '../rack-v4.mjs'

const codec = createCodec()
const vector = name => readFileSync(new URL('v4/' + name + '.json', import.meta.url))
const rack = codec.decode(vector('rack'))
const options = { x: 100, y: 400, left: 10, includeMidi: false }
const error = code => ({ name: 'PatchError', code })

test('selection has local identities, independent order and only unconnected boundary sockets', () => {
  const preset = codec.extract(rack, 'pair', true)
  assert.deepEqual(Buffer.from(codec.encode(preset)), vector('preset'))
  assert(!Object.hasOwn(codec.extract(rack, 'pair'), 'midi'))
  assert.throws(() => codec.extract(rack, 'gone'), error('STALE'))
  assert.throws(() => codec.dryRun(codec.encode(preset)), error('VERSION'))
  const changed = structuredClone(rack)
  changed.groups[0].members = ['source', 'motion']
  const outputs = codec.extract(changed, 'pair')
  assert.deepEqual(outputs.sound.cables, [])
  assert.deepEqual(outputs.boundaries.map(b => b.direction), ['out', 'out'])
  assert(!codec.save(outputs).includes('tone'))
  const report = codec.instantiate(rack, preset, options).report
  assert.deepEqual(report.group.members, ['instance-3', 'instance-2'])
  assert.deepEqual(report.unlocked, ['instance-3'])
  assert.equal(report.mappings, 0)
  assert.deepEqual(report.boundaries, [{ socket: 'instance-3.fold-cv', direction: 'in', alias: 'Socket 1' }])
  assert.throws(() => { report.placements[0].locked = true })
  const copy = codec.instantiate(rack, preset, options).confirm()
  assert.deepEqual(copy.midi, rack.midi)
  assert.deepEqual(copy.bindings, rack.bindings)
  assert.deepEqual(copy.layout.rack.rows.at(-1), { id: 'row-2', hp: 84, u: 3 })
  assert.deepEqual(copy.layout.rack.placements.slice(-2).map(p => [p.left, p.locked]), [[10, false], [24, false]])
  assert.deepEqual(copy.layout.diagram.positions.slice(-2).map(p => [p.x, p.y]), [[100, 400], [460, 80]])
  assert.deepEqual(copy.sound.cables, [...rack.sound.cables, { id: 'cable-3', from: 'instance-2.tri', to: 'instance-3.in' }])
  assert.equal(copy.sound.monitor, rack.sound.monitor)
  assert.deepEqual(copy.sound.modules.at(-1).params, rack.sound.modules.at(-1).params)
  const preview = codec.instantiate(rack, preset, { ...options, includeMidi: true }, [copy])
  const again = preview.confirm()
  assert.equal(preview.report.mappings, 1)
  assert.equal(again.midi.at(-1).target, 'instance-5.fold')
  assert.equal(again.sound.cables.at(-1).id, 'cable-4')
  assert.equal(again.layout.rack.rows.at(-1).id, 'row-3')
  assert.equal(again.groups.at(-1).id, 'group-2')
  assert.deepEqual(Buffer.from(codec.encode(rack)), vector('rack'))
})

test('reject external references, implicit maps, collisions and leaked source or host identities', () => {
  for (const [code, change] of [
    ['SHAPE', p => { p.source = 'source' }],
    ['SHAPE', p => { p.bindings = { macros: [] } }],
    ['SHAPE', p => { p.sound.monitor = null }],
    ['SHAPE', p => { p.boundaries[0].peer = 'motion.env' }],
    ['SHAPE', p => { p.midi[0].slot = 1 }],
    ['SHAPE', p => { p.midi[0].port = 'usb' }],
    ['BINDING', p => { p.midi[0].target = 'source.hz' }],
    ['PORT', p => { p.sound.cables[0].from = '@test.gate' }],
    ['PORT', p => { p.sound.cables[0].to = 'tone.in' }],
    ['PORT', p => { p.boundaries[0].socket = 'motion.env' }],
    ['DIRECTION', p => { p.boundaries[0].direction = 'out' }],
    ['OCCUPIED_IN', p => { p.boundaries[0].socket = 'm-1.in' }],
    ['OCCUPIED_IN', p => { p.boundaries.push(p.boundaries[0]) }],
    ['PLACEMENT', p => { p.members.pop() }],
  ]) {
    const p = JSON.parse(vector('preset'))
    change(p)
    for (const operation of [codec.validatePreset, codec.encode, p => codec.instantiate(rack, p, options)]) {
      assert.throws(() => operation(p), error(code))
    }
  }
  const preset = codec.decode(vector('preset'))
  for (const [change, code] of [[{ left: 80 }, 'RANGE'], [{ x: 0, y: 0 }, 'OVERLAP'],
    [{ includeMidi: 1 }, 'SHAPE'], [{ x: 16384 }, 'RANGE']]) {
    assert.throws(() => codec.instantiate(rack, preset, { ...options, ...change }), error(code))
  }
  assert.deepEqual(Buffer.from(codec.encode(rack)), vector('rack'))
})

test('one candidate per move, locked or overlapping rows refuse without changing history or sound', () => {
  const delta = { rows: 0, hp: 20, x: 5, y: 0 }
  assert.throws(() => codec.moveGroup(rack, 'pair', delta), error('LOCKED'))
  const source = structuredClone(rack)
  source.layout.rack.placements[2].locked = false
  const active = codec.validateRack(source)
  assert.throws(() => codec.moveGroup(active, 'pair', { ...delta, hp: 2 }), error('OVERLAP'))
  assert.throws(() => codec.moveGroup(active, 'pair', { ...delta, rows: 1 }), error('PLACEMENT'))
  const moved = codec.moveGroup(active, 'pair', delta)
  assert.deepEqual(moved.sound, active.sound)
  assert.deepEqual(moved.layout.rack.placements.map(p => p.left), [20, 8, 34])
  assert.deepEqual(moved.layout.diagram.positions.map(p => p.x), [0, 5, 365])
  let state = { past: [], present: active, future: [] }
  for (let i = 0; i < 33; i++) {
    const candidate = codec.moveGroup(state.present, 'pair', { ...delta, hp: 0 })
    state = codec.historyStep(state, candidate)
  }
  assert.equal(state.past.length, limits.undo)
  assert.deepEqual(state.present.sound, active.sound)
  assert.deepEqual(state.past[0], codec.moveGroup(active, 'pair', { ...delta, hp: 0 }))
  const prior = codec.historyStep(state, 'undo')
  assert.deepEqual(codec.historyStep(prior, 'redo'), state)
  assert.deepEqual(codec.historyStep(prior, prior.present), prior)
  assert.throws(() => codec.historyStep(prior, { ...active, notes: [60] }), error('SHAPE'))
  assert.equal(codec.historyStep(prior, moved).future.length, 0)
  assert.equal(prior.future.length, 1)
})
