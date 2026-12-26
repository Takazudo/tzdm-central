import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import Ajv2020 from 'ajv/dist/2020.js'
import { lesson } from '../lesson.mjs'
import { models } from '../models.mjs'
import {
  createInstance, importState, limits, migrateStudy, openPatch,
  readStudy, saveRack, toStudy, validateRack,
} from '../patch.mjs'
import { studies, faults } from './fixtures.mjs'

const bytes = readFileSync(new URL('../fold-study.schema.json', import.meta.url))
const validateStudy = new Ajv2020({ strict: true }).compile(JSON.parse(bytes))
const fresh = () => migrateStudy(lesson.patch)

test('the schema and first sound are frozen independently of subsequent lessons', () => {
  assert.equal(createHash('sha256').update(bytes).digest('hex'),
    'f22868ce0270d6168e0718ede83f5592059819f7cdaa4a9b4bb6e2595a86e276')
  const { sound } = fresh()
  assert.deepEqual(sound.modules.map(m => m.id), ['source', 'motion', 'tone'])
  assert.deepEqual(sound.modules.map(m => m.fixed), [{ pulseDuty: 0.5 }, { mode: 'loop', shape: 'linear' }, {}])
  assert.deepEqual(sound.modules.map(m => m.params), [
    { hz: 110 }, { rise: 0.18, fall: 0.76 }, { fold: 0.28, depth: 0.38, bias: 0, level: 0.68 },
  ])
  assert.deepEqual(sound.cables, [
    { from: 'source.tri', to: 'tone.in' }, { from: 'motion.env', to: 'tone.fold-cv' },
  ])
  assert.equal(sound.monitor, 'tone.out')
  for (const m of sound.modules) assert.deepEqual(createInstance(m.id, m.model), m)
  assert.deepEqual(toStudy(fresh()), lesson.patch)
})

test('12 reordered studies agree across JSON Schema 2020-12, reader, migration and round trip', () => {
  const examples = [...studies()]
  assert.equal(examples.length, 12)
  for (const { patch, expected } of examples) {
    assert(validateStudy(patch))
    assert.deepEqual(readStudy(patch), expected)
    const rack = openPatch(JSON.stringify(patch))
    const { sound } = rack
    assert.deepEqual(Object.assign({}, ...sound.modules.map(m => m.params), {
      wave: sound.cables[0].from.split('.')[1],
      route: [undefined, 'tone.fold-cv', 'tone.bias-cv'].indexOf(sound.cables[1]?.to),
    }), expected)
    assert.equal(sound.monitor, 'tone.out')
    assert.deepEqual(readStudy(toStudy(rack)), expected)
    patch.modules.reverse()
    patch.cables.reverse()
    const saved = saveRack(rack)
    assert.equal(saveRack(migrateStudy(patch)), saved)
    assert.equal(saveRack(openPatch(saved)), saved)
  }
})

test('all 17 single-fault studies fail both readers and schema validation', () => {
  const invalid = [...faults()]
  assert.equal(invalid.length, 17)
  for (const patch of invalid) {
    assert.equal(validateStudy(patch), false)
    assert.throws(() => readStudy(patch))
    assert.throws(() => openPatch(JSON.stringify(patch)))
  }
})

test('the full legacy ranges migrate without clamping, rounding or substituting defaults', () => {
  for (const bound of ['min', 'max']) {
    const patch = structuredClone(lesson.patch)
    for (const m of patch.modules) {
      for (const [id, spec] of Object.entries(models[m.model].params)) m.params[id] = spec[bound]
    }
    assert(validateStudy(patch))
    assert.deepEqual(toStudy(migrateStudy(patch)), patch)
  }
  const patch = structuredClone(lesson.patch)
  patch.modules[1].params.fall = 1.23456789
  assert.deepEqual(toStudy(migrateStudy(patch)), patch)
})

function editable() {
  const rack = fresh()
  rack.sound.modules.unshift(createInstance('second', 'tzdm-fold'))
  rack.sound.modules[0].params.bias = -0.1
  rack.sound.cables.push({ from: 'source.tri', to: 'second.in' })
  rack.sound.monitor = 'second.out'
  rack.view = { panX: 12, panY: -32, zoom: 2, positions: [{ id: 'second', x: 12, y: 0 }] }
  rack.bindings = [
    { kind: 'macro', id: 'first', target: 'tone.fold' },
    { kind: 'device', id: 'knob-2', target: 'second.depth' },
  ]
  return rack
}

test('independent duplicate, reorder, fan-out, view and opaque bindings survive save and reload', () => {
  const rack = editable()
  const before = structuredClone(rack.sound)
  rack.view.positions[0].x += 10
  assert.deepEqual(rack.sound, before)
  rack.sound.modules.reverse()
  assert.deepEqual(openPatch(saveRack(rack)), rack)
  assert.equal(rack.sound.modules.find(m => m.id === 'tone').params.bias, 0)
  assert.throws(() => toStudy(rack))
  for (const field of ['bindings', 'view']) {
    const simple = fresh()
    simple[field] = field === 'view' ? { ...rack.view, positions: [] } : [rack.bindings[0]]
    validateRack(simple)
    assert.throws(() => toStudy(simple))
  }
  const empty = { format: 'tzdm.rack', version: 1, sound: { modules: [], cables: [], monitor: null } }
  assert.deepEqual(openPatch(saveRack(empty)), empty)
  assert.throws(() => toStudy(empty))
  const feedback = fresh()
  feedback.sound.cables[0].from = 'tone.out'
  validateRack(feedback)
  assert.throws(() => toStudy(feedback))
})

function* damaged() {
  for (const edit of [
    r => { r.version++ },
    r => { r.sound.required = ['unavailable'] },
    r => { r.sound.modules[1].dspRevision++ },
    r => { r.sound.modules[1].revision++ },
    r => { r.sound.modules[1].variantRevision++ },
    r => { r.sound.modules[1].variant = 'tzdm-ar-3u' },
    r => { r.sound.modules[2].fixed.mode = 'gate' },
    r => { delete r.sound.modules[1].fixed },
    r => { r.sound.modules[3].params.depth = -1.01 },
    r => { r.sound.modules[3].params['cv-depth'] = 1 },
    r => { r.sound.modules[0].id = 'tone' },
    r => { r.sound.modules[0].id = 'x'.repeat(limits.idLength + 1) },
    r => { r.sound.modules[0].id = 'a.b' },
    r => { r.sound.modules[0].model = 'tzdm-p-mult' },
    r => { r.sound.modules[0].model = 'constructor' },
    r => { r.sound.cables[1].to = 'tone.in' },
    r => { r.sound.cables[0].from = 'tone.in' },
    r => { r.sound.cables[0].from = 'source.triangle' },
    r => { r.sound.cables[0].from = 'source.sync' },
    r => { r.sound.cables[0].to = 'motion.env' },
    r => { r.sound.cables[1].from = 'none.env' },
    r => { r.sound.cables[0].to = 'tone.in.extra' },
    r => { r.sound.monitor = 'deleted.out' },
    r => { r.sound.monitor = 'tone.in' },
    r => { r.view.positions[0].id = 'deleted' },
    r => { r.view.positions.push(r.view.positions[0]) },
    r => { r.view.panX = limits.coordinate + 1 },
    r => { r.view.zoom = 0 },
    r => { r.bindings[0].target = 'tone.in' },
    r => { r.bindings[0].target = 'deleted.fold' },
    r => { r.bindings[0].target = 'second.depth' },
    r => { r.bindings[0].kind = 'script' },
    r => { r.bindings[1].id = 'first' },
    r => { r.bindings = Array(limits.bindings + 1).fill(r.bindings[0]) },
    r => { r.sound.cables = Array(limits.cables + 1).fill(r.sound.cables[0]) },
  ]) {
    const rack = editable()
    edit(rack)
    yield JSON.stringify(rack)
  }
}

test('malformed, oversized and semantically invalid imports leave active state and undo intact', () => {
  const initial = importState(null, JSON.stringify(lesson.patch))
  let state = importState(initial, saveRack(editable()))
  const before = structuredClone(state)
  const oversized = ' '.repeat(limits.bytes + 1)
  const overflow = saveRack(editable()).replace('"zoom":2', '"zoom":1e999')
  for (const text of ['{', 'null', '[]', oversized, overflow, ...damaged(), ...[...faults()].map(p => JSON.stringify(p))]) {
    assert.throws(() => { state = importState(state, text) })
    assert.deepEqual(state, before)
    assert.equal(state.undo[0], initial.active)
  }
  for (let n = 0; n < limits.undo + 1; n++) state = importState(state, saveRack(fresh()))
  assert.equal(state.undo.length, limits.undo)
  assert.throws(() => { state.active.sound.modules[0].params.hz = 200 })
})

test('32 KiB counts encoded bytes before parsing and rejects non-finite object values before save', () => {
  const text = JSON.stringify(lesson.patch)
  assert.deepEqual(openPatch(text.padEnd(32768)), fresh())
  assert.throws(() => openPatch(text.padEnd(32769)), /32 KiB/)
  assert.throws(() => openPatch('"'+ 'é'.repeat(16384) + '"'), /32 KiB/)
  for (const value of [Infinity, -Infinity, NaN]) {
    const rack = editable()
    rack.sound.modules[0].params.fold = value
    assert.throws(() => saveRack(rack))
    const patch = structuredClone(lesson.patch)
    patch.modules[0].params.hz = value
    assert.throws(() => migrateStudy(patch))
  }
})

test('the rack admits the declared capacity and rejects one more module or cable', () => {
  const modules = Array.from({ length: limits.modules }, (_, n) => createInstance('n' + n, 'tzdm-fold'))
  const cables = modules.flatMap(m => ['in', 'fold-cv'].map(key => ({ from: 'n0.out', to: m.id + '.' + key })))
  const full = { format: 'tzdm.rack', version: 1, sound: { modules, cables, monitor: null } }
  assert.equal(cables.length, limits.cables)
  assert.deepEqual(openPatch(saveRack(full)), full)
  cables.push({ from: 'n0.out', to: 'n1.bias-cv' })
  assert.throws(() => validateRack(full), /oversized/)
  cables.pop()
  modules.push(createInstance('extra', 'tzdm-osc'))
  assert.throws(() => validateRack(full), /oversized/)
})

test('unexpected fields, getter values and sparse arrays cannot disappear during serialization', () => {
  const rack = fresh()
  const { modules, cables } = rack.sound
  delete modules[1]
  assert.throws(() => saveRack(rack))
  modules[1] = createInstance('motion', 'tzdm-ar')
  Object.defineProperty(cables, 'toJSON', { value: () => [] })
  assert.throws(() => saveRack(rack))
  const other = fresh()
  Object.defineProperty(other.sound.modules[0].params, 'hz', { get: () => 110, enumerable: true })
  assert.throws(() => saveRack(other))
  assert.throws(() => openPatch(saveRack(fresh()).replace('{"format"', '{"__proto__":{},"format"')))
})

function rejectImport(original, text, expected) {
  const { active, undo } = original
  const before = structuredClone(original)
  let state = original
  assert.throws(() => openPatch(text), expected)
  assert.throws(() => { state = importState(state, text) }, expected)
  assert.equal(state, original)
  assert.equal(state.active, active)
  assert.equal(state.undo, undo)
  assert.deepEqual(state, before)
}

test('duplicate JSON members never replace the lesson or modify populated undo history', () => {
  const legacy = JSON.stringify(lesson.patch)
  const rack = saveRack(editable())
  const initial = importState(null, legacy)
  const current = importState(initial, rack)
  const empty = '{"format":"tzdm.rack","version":1,"sound":{"modules":[],"cables":[],"monitor":null}}'
  // Keep these as raw text. Constructing an object would already lose one value.
  for (const [source, member, extra] of [
    [empty, '"version":1', '"version":2'],
    [legacy, '"version":1', '"version":1'],
    [legacy, '"hz":110', '"hz":1e999'],
    [legacy, '"from":"source.tri"', '"from":"source.pul"'],
    [rack, '"dspRevision":1', '"dspRevision":99'],
    [rack, '"from":"source.tri"', '"fr\\u006fm":"source.pul"'],
    [rack, '"depth":0.38', '"\\u0064epth" \n:\t-1e999'],
    [rack, '"x":12', '"\\u0078":12'],
    [rack, '"target":"tone.fold"', '"target":"tone.level"'],
  ]) {
    assert(source.includes(member))
    for (const pair of [[extra, member], [member, extra]]) {
      const text = source.replace(member, pair.join(','))
      assert.doesNotThrow(() => JSON.parse(text))
      rejectImport(initial, text, /Duplicate JSON member/)
      rejectImport(current, text, /Duplicate JSON member/)
    }
  }
  // A nested value between the two keys must not reset the outer object's set.
  rejectImport(current, empty.slice(0, -1) + ', "vers\\u0069on" : 1}', /Duplicate JSON member/)
  rejectImport(current, '{"a":[{"b":[{"\\u006b":1,"k":1}]}]}', /Duplicate JSON member/)
  rejectImport(current, '{"a\\"b":1,"a\\u0022b":1}', /Duplicate JSON member/)
})

test('raw JSON grammar, depth and numeric bounds fail before adoption', () => {
  const text = JSON.stringify(lesson.patch)
  const initial = importState(null, text)
  for (const token of ['01', '+110', '.1', '1.', '1e', '1e+', '0x6e', 'NaN', '-Infinity', '110 110']) {
    rejectImport(initial, text.replace('"hz":110', '"hz":' + token), SyntaxError)
  }
  for (const token of ['1e999', '-1E999', '4.41e2']) {
    rejectImport(initial, text.replace('"hz":110', '"hz":' + token), /Out of range: hz/)
  }
  for (const malformed of [
    '', '[]{}', '{"a":}', '{"a":1,}', '{"bad\\u0x01":1}', '{"a":"\\q"}',
    '{"a":"unterminated\\', '{"a":[1,]}', '{"a":[1}', text + '\u0000',
  ]) rejectImport(initial, malformed, SyntaxError)
  const nested = count => '['.repeat(count) + '{"k":1,"k":2}' + ']'.repeat(count)
  rejectImport(initial, nested(limits.jsonDepth - 1), /Duplicate JSON member/)
  rejectImport(initial, nested(limits.jsonDepth), /JSON nesting/)
  rejectImport(initial, '['.repeat(16000) + '0' + ']'.repeat(16000), /JSON nesting/)
  rejectImport(initial, '{"a":'.repeat(1000) + '0' + '}'.repeat(1000), /JSON nesting/)
})

test('valid escapes, repeated keys in sibling objects, JSON whitespace and exponents still import', () => {
  const study = JSON.stringify(lesson.patch)
    .replace('"version":1', '"\\u0076ersion" \t:\r\n 1.0')
    .replace('"source.tri"', '"source\\u002etri"')
    .replace('"hz":110', '"h\\u007a":1.1E+02')
  const initial = importState(null, study)
  assert.deepEqual(initial.active, fresh())
  const rack = editable()
  const text = JSON.stringify(rack, null, '\t')
    .replace('"format"', '"f\\u006frmat"')
    .replace('"tzdm.rack"', '"tzdm.\\u0072ack"')
    .replace('-0.1', '-1e-1')
  const next = importState(initial, text)
  assert.deepEqual(next.active, rack)
  assert.equal(next.undo.length, 1)
  assert.equal(next.undo[0], initial.active)
  assert.equal(initial.undo.length, 0)
  // Braces, quotes, backslashes and colons inside strings are data. The
  // unknown format should reach the semantic check without a spurious duplicate.
  const punctuation = JSON.stringify({ format: '}"format":{\\', version: 1, sound: {} })
  rejectImport(next, punctuation, /Unsupported rack/)
})
