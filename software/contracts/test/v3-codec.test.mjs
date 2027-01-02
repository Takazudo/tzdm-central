import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { lesson } from '../lesson.mjs'
import { voiceLesson } from '../voice-lesson.mjs'
import * as old from '../rack-v2.mjs'
import { createInstance } from '../registry-v3.mjs'
import {
  descriptor, diagnostics, encodeRack, exportOriginal, limits, openPatch,
  PatchError, saveRack, validateRack,
} from '../rack-v3.mjs'

const file = name => readFileSync(new URL(name, import.meta.url))
const vector = name => file('vectors-v3/' + name)
const hash = bytes => createHash('sha256').update(bytes).digest('hex')
const error = code => ({ name: 'PatchError', code })
const voice = openPatch(JSON.stringify(voiceLesson.patch))
const fresh = () => structuredClone(voice.rack)

test('portable descriptor, diagnostic names, frozen readers and vector hashes', () => {
  for (const [name, sha] of Object.entries({
    'patch.mjs': '2a50b61fab09ad61d80fdecd4977576064f92e43927d22a08f75ebdd9e7e4aaa',
    'rack-v2.mjs': 'cc4e3abbc1ce7840982ab34d7f5d13a723ed2aa7b0999ca799bed10beae3c410',
    'registry-v2.mjs': '0b36b54c143667249b9e4bab6c3602384d4f84a48d9265785d1a83b920f1c7e6',
    'voice-lesson.mjs': 'dcb14b4aebd5bb35662fa5f1238a0e4b32321f88b36e3448d0f374ce935be999',
  })) assert.equal(hash(file('../' + name)), sha)
  for (const line of vector('SHA256SUMS').toString().trim().split('\n')) {
    const [sha, name] = line.split('  ')
    assert.equal(hash(vector(name)), sha, name)
  }
  // The first vector is the contract before the receiver revisions. They only append.
  const first = JSON.parse(vector('descriptor.json'))
  assert.equal(first.registry.length, 8)
  assert.deepEqual({ ...first, registry: [...first.registry, ...JSON.parse(vector('descriptor-receivers.json'))] }, descriptor)
  assert.deepEqual(JSON.parse(vector('diagnostics.json')), diagnostics)
  for (const [lessonInput, name] of [[lesson.patch, 'r01'], [voiceLesson.patch, 'r02']]) {
    assert.equal(saveRack(openPatch(JSON.stringify(lessonInput)).rack), vector(name + '.json').toString())
  }
})

test('replay raw bytes through the same import path, including invalid UTF-8 and escaped duplicates', () => {
  for (const { id, hex, text, code, path, conflicts, file } of JSON.parse(vector('cases.json'))) {
    const bytes = hex ? Buffer.from(hex, 'hex') : Buffer.from(text)
    if (code) {
      assert.throws(() => openPatch(bytes), { ...error(code), path }, id)
      continue
    }
    const opened = openPatch(bytes)
    assert.equal(exportOriginal(opened), text, id)
    if (conflicts) {
      assert.equal(opened.mode, 'legacy')
      assert.deepEqual(opened.conflicts, conflicts)
    } else {
      const expected = vector(file)
      let rack = opened.rack
      for (let i = 0; i < 2; i++) {
        const actual = encodeRack(rack)
        assert.deepEqual(Buffer.from(actual), expected, id)
        rack = openPatch(actual).rack
      }
    }
  }
})

test('UTF-8 caps, nesting, escaped names, fractional extremes and canonical LF across key orders', () => {
  for (const text of [JSON.stringify(lesson.patch), old.saveRack(old.migrateStudy(lesson.patch)),
    voice.original, saveRack(voice.rack)]) {
    const cap = JSON.parse(text).version === 3 ? 131072 : 32768
    assert.equal(exportOriginal(openPatch(text.padEnd(cap))), text.padEnd(cap))
    assert.throws(() => openPatch(text.padEnd(cap + 1)), error('SIZE'))
    assert.throws(() => openPatch(Buffer.from(text.padEnd(cap + 1))), error('SIZE'))
  }
  assert.throws(() => openPatch('é'.repeat(65537)), error('SIZE'))
  assert.throws(() => openPatch('\ud800'), error('UTF8'))
  assert.throws(() => openPatch(Buffer.from('\ufeff' + voice.original)), error('JSON'))
  assert.throws(() => openPatch(voice.rack), error('UTF8'))
  assert.throws(() => openPatch('{"a\\"b":1,"a\\u0022b":2}'), error('MEMBER'))
  assert.throws(() => openPatch('['.repeat(31) + '{"k":0,"k":1}' + ']'.repeat(31)), error('MEMBER'))
  assert.throws(() => openPatch('['.repeat(32) + '{"k":0,"k":1}' + ']'.repeat(32)), error('DEPTH'))
  const rack = fresh()
  rack.layout.cameras.rack.panX = -0
  rack.sound.modules[3].params.depth = -Number.MIN_VALUE
  rack.layout.diagram.positions[0].y = 1.2345678901234567
  const reversed = JSON.stringify(rack, (_, obj) => obj && typeof obj === 'object' && !Array.isArray(obj)
    ? Object.fromEntries(Object.entries(obj).reverse()) : obj)
  const text = saveRack(rack)
  assert.equal(text, saveRack(openPatch(reversed).rack))
  assert.equal(text.indexOf('\n'), text.length - 1)
  assert(text.includes('"depth":-5e-324'))
  assert(text.includes('"y":1.2345678901234567'))
  assert(!Object.is(openPatch(text).rack.layout.cameras.rack.panX, -0))
})

function maximum() {
  const id = (prefix, i) => (prefix + i).padEnd(48, 'x')
  const modules = Array.from({ length: 32 }, (_, i) =>
    old.createInstance(id('node', i), i < 8 ? 'tzdm-b-mult' : 'tzdm-fold', 1))
  const ports = group => modules.flatMap(m => old.descriptorFor(m.model, m.revision).slots[group]
    .filter(Boolean).map(key => m.id + '.' + key))
  const from = ports('outputs')
  const params = ports('params')
  const cables = ports('inputs').slice(0, 64).map((to, i) => ({ from: from[i], to }))
  const rack = structuredClone(openPatch(JSON.stringify({
    format: 'tzdm.rack', version: 2, sound: { modules, cables, monitor: from[0] },
    bindings: params.slice(0, 32).map((target, i) => ({ kind: 'device', id: id('binding', i), target })),
  })).rack)
  rack.bindings.macros = params.slice(32, 40).map((target, i) => ({ slot: i + 1, target }))
  rack.layout.rack.rows = modules.map((_, i) => ({ id: id('row', i), hp: 512, u: 3 }))
  for (const [i, p] of rack.layout.rack.placements.entries()) {
    p.row = id('row', i)
    p.left = 506
  }
  for (const [i, c] of rack.sound.cables.entries()) c.id = id('cable', i)
  for (const p of rack.layout.diagram.positions) p.x = p.y = -0.0000010000000000000002
  for (const m of rack.sound.modules) {
    for (const key in m.params) m.params[key] = 0.0000010000000000000002
  }
  return rack
}

test('simultaneous limits with 48-character IDs, sparse tuples, long decimals and distinct sockets', t => {
  const rack = maximum()
  const bytes = encodeRack(rack)
  assert.deepEqual(openPatch(bytes).rack, rack)
  assert.equal(rack.sound.cables.length, 64)
  assert.equal(rack.bindings.legacy.length, 32)
  assert.equal(rack.bindings.macros.length, 8)
  assert.equal(rack.layout.rack.rows.length, 32)
  t.diagnostic(bytes.length + ' bytes out of ' + limits.bytes)
  assert(bytes.length < limits.bytes)
  for (const items of [rack.sound.modules, rack.sound.cables, rack.bindings.macros, rack.bindings.legacy,
    rack.layout.rack.rows, rack.layout.rack.placements, rack.layout.diagram.positions]) {
    items.push(items[0])
    assert.throws(() => saveRack(rack), error('CAPACITY'))
    items.pop()
  }
})

test('G1 · data-only memory boundary refuses lossy serialization, even when storage is denied', () => {
  const storage = Object.getOwnPropertyDescriptor(globalThis, 'localStorage')
  let accesses = 0
  Object.defineProperty(globalThis, 'localStorage', { configurable: true, get() {
    accesses++
    throw new Error('storage denied')
  } })
  try {
    assert.deepEqual(openPatch(encodeRack(voice.rack)).rack, voice.rack)
    for (const change of [
      r => { r.sound.modules[0].params.hz = NaN },
      r => { r.layout.cameras.rack.panX = Infinity },
      r => { r.layout.diagram.positions[1].x = -Infinity },
      r => { delete r.sound.cables[1] },
      r => { r.sound.modules[0].params[Symbol('hidden')] = 1 },
      r => { Object.defineProperty(r.bindings, 'secret', { value: 'hidden' }) },
      r => { Object.defineProperty(r.sound.cables, 'toJSON', { value: () => [] }) },
      r => { Object.defineProperty(r.sound.modules[0].params, 'hz', { enumerable: true, get: assert.fail }) },
      r => { Object.setPrototypeOf(r.layout, { extra: 1 }) },
    ]) {
      const candidate = fresh()
      change(candidate)
      for (const operation of [saveRack, validateRack, encodeRack]) assert.throws(() => operation(candidate), PatchError)
    }
    assert.equal(accesses, 0)
  } finally {
    if (storage) Object.defineProperty(globalThis, 'localStorage', storage)
    else delete globalThis.localStorage
  }
})

test('semantic rejections agree on save and raw replay, leaving accepted state, local bytes and history intact', () => {
  const active = voice.rack
  const saved = encodeRack(active)
  const undo = Object.freeze([openPatch(JSON.stringify(lesson.patch)).rack, active])
  let state = Object.freeze({ active, saved, undo })
  const before = structuredClone(state)
  for (const [code, change] of [
    ['SHAPE', r => { r.sound.notes = [] }],
    ['SHAPE', r => { r.layout.cameras.rack.transport = 'on' }],
    ['SHAPE', r => { delete r.sound.modules[1].params.rise }],
    ['SHAPE', r => { r.bindings.legacy = [{ kind: 'device', id: 'b', target: 'tone.fold', cc: 1 }] }],
    ['TUPLE', r => { r.sound.modules[0].revision = 1 }],
    ['TUPLE', r => { r.sound.modules[1].fixed.mode = 'loop' }],
    ['TUPLE', r => { r.sound.modules[2].variantRevision++ }],
    ['TUPLE', r => { r.sound.modules[3].dspRevision++ }],
    ['TUPLE', r => { r.sound.modules[2].model = 'tzdm-p-mult' }],
    ['RANGE', r => { r.sound.modules[5].params.master = 1.1 }],
    ['ID', r => { r.sound.modules[1].id = '1bad' }],
    ['ID', r => { r.sound.cables[0].id = 'c'.repeat(49) }],
    ['DUPLICATE', r => { r.sound.cables[0].id = 'motion' }],
    ['DUPLICATE', r => { r.sound.modules.push(r.sound.modules[1]) }],
    ['DUPLICATE', r => { r.sound.cables.push(r.sound.cables[1]) }],
    ['OCCUPIED_OUT', r => { r.sound.cables[1].from = '@test.pitch' }],
    ['OCCUPIED_OUT', r => { r.sound.cables[0].from = 'motion.env' }],
    ['OCCUPIED_IN', r => { r.sound.cables[3].to = 'split.a-in' }],
    ['PORT', r => { r.sound.monitor = '@test.pitch' }],
    ['DIRECTION', r => { r.sound.monitor = 'source.pitch' }],
    ['DIRECTION', r => { r.sound.cables[4].to = '@test.velocity' }],
    ['PORT', r => { r.sound.cables[0].from = 'motion.envelope' }],
    ['PORT', r => { r.sound.cables[2].to = 'gone.a-in' }],
    ['PLACEMENT', r => { r.layout.rack.rows[0].u = 1 }],
    ['PLACEMENT', r => { r.layout.rack.placements[0].row = 'absent' }],
    ['PLACEMENT', r => { r.layout.rack.placements[0].id = 'motion' }],
    ['PLACEMENT', r => { r.layout.diagram.positions.pop() }],
    ['PLACEMENT', r => { r.layout.diagram.positions[1].id = 'gone' }],
    ['OVERLAP', r => { r.layout.rack.placements[1].left-- }],
    ['DUPLICATE', r => { r.layout.rack.rows.push(r.layout.rack.rows[0]) }],
    ['SHAPE', r => { r.layout.rack.placements[1].locked = 1 }],
    ['RANGE', r => { r.layout.rack.placements[0].left = 0.125 }],
    ['RANGE', r => { r.layout.rack.rows[0].hp = 513 }],
    ['RANGE', r => { r.layout.cameras.diagram.zoom = 0 }],
    ['RANGE', r => { r.layout.cameras.rack.panY = 16385 }],
    ['RANGE', r => { r.layout.diagram.positions[0].x = -16385 }],
    ['RANGE', r => { r.bindings.macros.push({ slot: 0, target: 'tone.bias' }) }],
    ['BINDING', r => { r.bindings.macros.push({ slot: 1, target: 'tone.cv-depth' }) }],
    ['BINDING', r => { r.bindings.macros.push({ slot: 2, target: 'gone.bias' }) }],
    ['BINDING', r => { r.bindings.macros.push({ slot: 2, target: null, orphan: 'tone.bias' }) }],
    ['BINDING', r => { r.bindings.macros.push({ slot: 2, target: 'tone.bias', orphan: 'gone.bias' }) }],
    ['BINDING', r => { r.bindings.macros.push({ slot: 2, target: 'tone.bias' }, { slot: 2, target: 'tone.depth' }) }],
    ['BINDING', r => {
      r.bindings.macros.push({ slot: 3, target: 'tone.bias' })
      r.bindings.legacy.push({ kind: 'macro', id: 'm', target: 'tone.bias' })
    }],
  ]) {
    const candidate = fresh()
    change(candidate)
    assert.throws(() => saveRack(candidate), error(code))
    assert.throws(() => {
      const replacement = openPatch(JSON.stringify(candidate)).rack
      state = { active: replacement, saved: encodeRack(replacement), undo: [...state.undo, state.active] }
    }, error(code))
    assert.equal(state.active, active)
    assert.equal(state.saved, saved)
    assert.equal(state.undo, undo)
    assert.deepEqual(state, before)
  }
  assert.throws(() => { state.active.sound.modules[0].params.hz = 110 })
  assert.throws(() => { state.active.layout.diagram.positions.pop() })
  assert.throws(() => { state.undo[0].sound.cables[0].id = 'new' })
})

// Overestimate each independent field, ignoring total socket counts and HP.
// Longest ECMAScript finite decimal needs at most 25 ASCII bytes. A canonical
// module is bounded by its exact pinned shape with all controls at this width.
test('all combinations of the twelve tuples fit the canonical export cap', t => {
  const slug = 'z'.repeat(limits.idLength)
  const address = slug + '.' + slug
  const size = item => JSON.stringify(item).length
  const moduleBytes = Math.max(...descriptor.registry.map(({ variant, model }) => {
    const m = createInstance(slug, variant.model, model.revision)
    const keys = Object.keys(m.params)
    for (const key of keys) m.params[key] = 0
    return size(m) + 24 * keys.length
  }))
  const shell = JSON.parse(vector('feedback.json'))
  shell.sound.modules = []
  shell.sound.cables = []
  shell.sound.monitor = address
  shell.layout.diagram.positions = []
  shell.layout.rack = { rows: [], placements: [] }
  // Allow a full decimal for each camera field and coordinate, and a
  // separator for every array member including the first.
  const upper = size(shell) + 1 + 6 * 25 +
    limits.modules * (moduleBytes + 1 + size({ id: slug, row: slug, left: 512, locked: false }) + 1 +
      size({ id: slug, x: 0, y: 0 }) + 2 * 24 + 1) +
    limits.rows * (size({ id: slug, u: 3, hp: 512 }) + 1) +
    limits.cables * (size({ id: slug, from: address, to: address }) + 1) +
    limits.bindings * (size({ id: slug, kind: 'device', target: null, orphan: address }) + 1) +
    limits.macros * (size({ slot: 8, target: null, orphan: address }) + 1)
  t.diagnostic('Conservative maximum ' + upper + ' bytes')
  assert(upper < limits.bytes)
})
