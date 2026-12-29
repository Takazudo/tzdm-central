import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { createCodec, descriptors, limits, PatchError } from '@tzdm/contracts/rack-v4'

const codec = createCodec()
const vector = name => readFileSync(new URL('v4/' + name, import.meta.url))
const fresh = () => JSON.parse(vector('rack.json'))
const error = code => ({ name: 'PatchError', code })

test('independent canonical vectors, raw recovery bytes and exact UTF-8 caps', () => {
  for (const line of vector('SHA256SUMS').toString().trim().split('\n')) {
    const [digest, name] = line.split('  ')
    assert.equal(createHash('sha256').update(vector(name)).digest('hex'), digest)
  }
  for (const name of ['rack.json', 'preset.json']) {
    const bytes = vector(name)
    assert(bytes.length > bytes.toString().length)
    const text = bytes.toString() + ' '.repeat(262144 - bytes.length)
    let doc = codec.decode(text)
    for (let i = 0; i < 2; i++) {
      const actual = codec.encode(doc)
      assert.deepEqual(Buffer.from(actual), bytes)
      doc = codec.decode(actual)
    }
    assert.equal(codec.save(codec.decode(Buffer.from(text))), bytes.toString())
    for (const input of [text + ' ', Buffer.from(text + ' ')]) {
      assert.throws(() => codec.decode(input), error('SIZE'))
    }
  }
  for (const { text, hex, code, path } of JSON.parse(vector('recovery.json'))) {
    const bytes = hex ? Buffer.from(hex, 'hex') : Buffer.from(text)
    const before = Buffer.from(bytes)
    for (const load of [codec.decode, codec.dryRun]) {
      assert.throws(() => load(bytes), { ...error(code), path })
      assert.deepEqual(bytes, before)
    }
  }
  assert.throws(() => codec.decode('\ud800'), error('UTF8'))
  assert.throws(() => codec.decode('['.repeat(32) + ']'.repeat(32)), error('VERSION'))
  const doc = fresh()
  doc.groups[0].name = '🎛'.repeat(80)
  doc.layout.cameras.diagram.panX = -0
  doc.layout.cameras.rack.panX = Number.MIN_VALUE
  const canonical = codec.save(doc)
  assert(canonical.includes('"panX":0'))
  assert(canonical.includes('"panX":5e-324'))
  assert.equal(canonical.indexOf('\n'), canonical.length - 1)
  for (const s of ['🎛'.repeat(81), 'e\u0301', '\udfff', ' ', 'a\nb']) {
    doc.groups[0].name = s
    assert.throws(() => codec.encode(doc), error('RANGE'))
  }
})

test('closed fields and references agree across memory, encode and raw input', () => {
  for (const [code, path, change] of [
    ['TUPLE', '/sound/modules/0', r => { r.sound.modules[0].revision++ }],
    ...['dspRevision', 'variantRevision', 'faceRevision', 'registryRevision', 'planRevision']
      .map(k => ['TUPLE', '/sound/modules/0', r => { r.sound.modules[0][k]++ }]),
    ['TUPLE', '/sound/modules/0/fixed/pulseDuty', r => { r.sound.modules[0].fixed.pulseDuty = 0.2 }],
    ['SHAPE', '/sound/modules/0', r => { delete r.sound.modules[0].id }],
    ['SHAPE', '', r => { r.selection = [] }],
    ['SHAPE', '/sound', r => { r.sound.audio = 'blob' }],
    ['SHAPE', '/midi/0', r => { r.midi[0].portId = 'leak' }],
    ['SHAPE', '/midi/0', r => { r.midi[0].current = 0 }],
    ['ID', '/groups/0/id', r => { r.groups[0].id = 'g'.repeat(49) }],
    ['DUPLICATE', '/groups/0/id', r => { r.groups[0].id = 'source' }],
    ['PLACEMENT', '/groups/0/members/2', r => { r.groups[0].members.push('tone') }],
    ['PLACEMENT', '/groups/0/members/0', r => { r.groups[0].members[0] = 'absent' }],
    ['PLACEMENT', '/groups/1/members/0', r => { r.groups.push({ id: 'b', name: 'B', members: ['tone'] }) }],
    ['PLACEMENT', '/layout/rack/placements/0/row', r => { r.layout.rack.rows[0].u = 1 }],
    ['OVERLAP', '/layout/rack/placements/1', r => { r.layout.rack.placements[1].left-- }],
    ['RANGE', '/layout/cameras/rack/zoom', r => { r.layout.cameras.rack.zoom = 9 }],
    ['OCCUPIED_OUT', '/sound/cables/1/from', r => { r.sound.cables[1].from = 'source.tri' }],
    ['OCCUPIED_IN', '/sound/cables/1/to', r => { r.sound.cables[1].to = 'tone.in' }],
    ['PORT', '/sound/monitor', r => { r.sound.monitor = '@test.gate' }],
    ['DIRECTION', '/sound/monitor', r => { r.sound.monitor = 'tone.in' }],
    ['BINDING', '/bindings/macros/1/slot', r => { r.bindings.macros[1].slot = 1 }],
    ['RANGE', '/bindings/macros/0/slot', r => { r.bindings.macros[0].slot = 9 }],
    ['BINDING', '/bindings/macros/1/orphan', r => { r.bindings.macros[1].orphan = 'tone.depth' }],
    ['BINDING', '/midi/0/target', r => { r.midi[0].target = 'tone.bias' }],
    ['BINDING', '/midi/0/target', r => { r.midi[0].target = 'unknown.fold' }],
    ...Object.entries({ channel: 0, lane: 17, scale: 1.1, number: 128 })
      .map(([k, v]) => ['RANGE', '/midi/0/' + k, r => { r.midi[0][k] = v }]),
    ...Object.entries({ source: 'sysex', polarity: 'auto', curve: 'js', clock: 'follow' })
      .map(([k, v]) => ['BINDING', '/midi/0/' + k, r => { r.midi[0][k] = v }]),
  ]) {
    const r = fresh()
    change(r)
    for (const operation of [codec.validateRack, codec.encode, value => codec.decode(JSON.stringify(value))]) {
      assert.throws(() => operation(r), { ...error(code), path })
    }
  }
  for (const change of [
    r => { r.sound.modules[0].params.hz = NaN },
    r => { r.layout.diagram.positions[0].x = Infinity },
    r => { delete r.groups[0].members[0] },
    r => { Object.defineProperty(r.groups[0], 'name', { get: assert.fail }) },
    r => { r.midi.toJSON = assert.fail },
    r => { r.sound[Symbol()] = 'hidden' },
  ]) {
    const r = fresh()
    change(r)
    assert.throws(() => codec.save(r), PatchError)
  }
  assert.throws(() => codec.decode(vector('rack.json').toString().replace('"hz":110', '"hz":1e999')),
    error('RANGE'))
})

function maximum() {
  const instance = i => ('node-' + i).padEnd(48, 'x')
  const all = fn => Array.from({ length: 32 }, (_, i) => fn(instance(i), i))
  const ports = ['a', 'b', 'c'].flatMap(k => ['in-' + k, 'out-' + k])
  const keys = ['alpha', 'beta', 'gamma']
  const descriptor = {
    registryRevision: 3, planRevision: 5, faceRevision: 8,
    variant: { model: 'fixture', modelRevision: 1, id: 'fixture-1u', units: 1, revision: 2, hp: 4 },
    model: { revision: 1, dspRevision: 4, fixed: {},
      ports: Object.fromEntries(ports.map(k => [k, { direction: k.split('-')[0] }])),
      params: Object.fromEntries(keys.map(k => [k, { min: 0, max: 1 }])) },
    slots: { params: [...keys], inputs: ports.filter(k => k.startsWith('in')), outputs: ports.filter(k => k.startsWith('out')) },
  }
  const rack = fresh()
  rack.sound.modules = all(id => ({ id, model: 'fixture', revision: 1, dspRevision: 4, variant: 'fixture-1u',
    variantRevision: 2, faceRevision: 8, registryRevision: 3, planRevision: 5, fixed: {},
    params: { alpha: 0, beta: 0, gamma: 0 } }))
  rack.sound.monitor = instance(0) + '.out-a'
  rack.sound.cables = all((id, i) => ['a', 'b'].map(k => ({
    id: 'wire-' + i + k, from: id + '.out-' + k, to: instance((i + 1) % 32) + '.in-' + k,
  }))).flat()
  rack.layout.rack.rows = all((_, i) => ({ id: 'row-' + i, u: 1, hp: 512 }))
  rack.layout.rack.placements = all((id, i) => ({ id, row: 'row-' + i, left: 508, locked: false }))
  rack.layout.diagram.positions = all((id, x) => ({ id, x, y: x % 2 ? -16384 : 16384 }))
  rack.groups = all((id, i) => ({ id: 'g-' + i, name: '🎛'.repeat(80), members: [id] }))
  rack.bindings.legacy = all((id, i) => ({ id: 'b-' + i, kind: 'device', target: id + '.alpha' }))
  rack.bindings.macros = all((id, i) => ({ slot: i + 1, target: id + '.beta' })).slice(0, 8)
  rack.midi = all(id => ({ ...rack.midi[0], target: id + '.gamma' }))
  return { rack, descriptor }
}

test('all simultaneous limits, custom 1U set, retained slot holes, actual encoded size on export', t => {
  const { rack, descriptor } = maximum()
  const custom = createCodec([descriptor])
  assert.throws(() => codec.encode(rack), error('TUPLE'))
  assert.deepEqual(custom.decode(custom.encode(rack)), rack)
  assert.throws(() => createCodec([...descriptors, descriptors[0]]), error('DUPLICATE'))
  const bad = structuredClone(descriptors)
  bad[0].slots.params[1] = 'hz'
  assert.throws(() => createCodec(bad), error('TUPLE'))
  for (const items of [rack.groups, rack.midi, rack.sound.modules, rack.layout.rack.rows, rack.sound.cables,
    rack.bindings.legacy, rack.bindings.macros]) {
    items.push(items[0])
    assert.throws(() => custom.encode(rack), error('CAPACITY'))
    items.pop()
  }
  t.diagnostic('maximum counts rack bytes = ' + custom.encode(rack).length)
  rack.groups = [{ id: 'all', name: 'All', members: rack.groups.flatMap(g => g.members) }]
  const preset = structuredClone(custom.extract(rack, 'all', true))
  preset.boundaries = preset.members.flatMap(id => ['in', 'out'].map(direction =>
    ({ socket: id + '.' + direction + '-c', direction, alias: '🎛'.repeat(80) })))
  assert.deepEqual(custom.decode(custom.encode(preset)), preset)
  t.diagnostic('maximum counts preset bytes = ' + custom.encode(preset).length)
  preset.boundaries.push(preset.boundaries[0])
  assert.throws(() => custom.encode(preset), error('CAPACITY'))
  preset.boundaries.pop()
  // Inflate the reviewed synthetic parameter set, leaving the count limits intact.
  for (let i = 0; i < 180; i++) {
    const key = ('param-' + i).padEnd(48, 'x')
    descriptor.model.params[key] = { min: 0, max: 1 }
    descriptor.slots.params.push(key)
    for (const m of [...rack.sound.modules, ...preset.sound.modules]) m.params[key] = 0
  }
  const large = createCodec([descriptor])
  for (const doc of [rack, preset]) {
    assert(Buffer.byteLength(JSON.stringify(doc)) > limits.bytes)
    for (const run of [large.encode, large.save, doc === rack ? large.validateRack : large.validatePreset]) {
      assert.throws(() => run(doc), error('SIZE'))
    }
  }
})
