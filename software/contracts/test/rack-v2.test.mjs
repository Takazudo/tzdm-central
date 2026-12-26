import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { lesson } from '../lesson.mjs'
import { models, resolveId } from '../models.mjs'
import { playable, variants } from '../variants.mjs'
import host from '../host-map.json' with { type: 'json' }
import * as v1 from '../patch.mjs'
import {
  createInstance, descriptorFor, editRack, importState, limits, openPatch, outputStride,
  registry, saveRack, sources, testVoltages, toStudy, validateRack,
} from '../rack-v2.mjs'
import { voiceLesson } from '../voice-lesson.mjs'
import { faults, studies } from './fixtures.mjs'

const fresh = () => structuredClone(voiceLesson.patch)
const legacy = () => v1.migrateStudy(lesson.patch)
const digest = bytes => createHash('sha256').update(bytes).digest('hex')
const file = name => readFileSync(new URL('../' + name, import.meta.url))

test('R01 files, descriptors, defaults and saved bytes stay pinned at 9036c32', () => {
  assert.equal(digest(file('lesson.mjs')), 'c97112319c7fa698a7b0037c72b4a57b6aac683e4f50233f028e887f9b0e91b9')
  assert.equal(digest(file('host-map.json')), '70c1418dda59f5b1dc1eda0310a7f0c46ada74b8a646d0fda617a6fdfd840b7d')
  assert.equal(digest(JSON.stringify(models)), 'a9a47c7114191b8ef0ad526c0faea5185f4eadba7f26bd9d154ce0361bda7e62')
  assert.equal(digest(JSON.stringify(variants)), '05e246f9d2b5b4807f373734bad5f6a33e67e0a4e72ac102651f9d7daf12a4bb')
  assert.equal(digest(saveRack(legacy())), 'd8463959a6794705fdf76c18ad2e9ec2c12f343f336d7526b657f8150ed82a46')
  assert.deepEqual(Object.keys(playable), ['tzdm-osc', 'tzdm-ar', 'tzdm-fold'])
  assert.equal(variants['tzdm-b-mult-3u'].playable, false)
  assert.throws(() => v1.createInstance('split', 'tzdm-b-mult'))
  for (const { patch } of studies()) {
    const old = v1.migrateStudy(patch)
    const text = v1.saveRack(old)
    assert.deepEqual(openPatch(JSON.stringify(patch)), old)
    assert.equal(saveRack(openPatch(text)), text)
    assert.deepEqual(toStudy(openPatch(text)), v1.toStudy(old))
  }
  for (const patch of faults()) assert.throws(() => openPatch(JSON.stringify(patch)))
  const v2 = saveRack(fresh())
  assert.throws(() => v1.openPatch(v2))
  assert.throws(() => v1.saveRack(fresh()))
  assert.throws(() => toStudy(fresh()))
  assert.throws(() => toStudy({ ...legacy(), version: 2 }))
})

test('only explicit new edits promote a clone, retaining old tuples, controls, view and bindings', () => {
  const rack = legacy()
  rack.view = { panX: 2, panY: 0, zoom: 1, positions: [{ id: 'source', x: 3, y: 4 }] }
  rack.bindings = [{ id: 'macro', kind: 'macro', target: 'source.hz' }]
  const old = v1.saveRack(rack)
  assert.equal(saveRack(openPatch(old)), old)
  assert.equal(editRack(rack, r => { r.sound.modules[0].params.hz = 123 }).version, 1)
  const mixed = editRack(rack, r => {
    r.sound.modules.push(createInstance('osc2', 'tzdm-osc', 2), createInstance('asr', 'tzdm-ar', 2))
    r.sound.cables.push({ from: '@test.pitch', to: 'osc2.pitch' }, { from: 'osc2.pul', to: 'asr.sig' })
  })
  assert.equal(mixed.version, 2)
  assert.deepEqual(mixed.sound.modules.slice(0, 3), rack.sound.modules)
  assert.deepEqual(mixed.view, rack.view)
  assert.deepEqual(mixed.bindings, rack.bindings)
  assert.deepEqual(openPatch(saveRack(mixed)), mixed)
  for (const to of ['source.pitch', 'motion.sig']) {
    assert.throws(() => editRack(mixed, r => { r.sound.cables.at(-1).to = to }))
  }
  const external = editRack(rack, r => { r.sound.cables[1].from = '@test.cc1' })
  assert.equal(external.version, 2)
  assert.equal(editRack(external, r => { r.sound.cables.pop() }).version, 2)
  assert.throws(() => editRack(external, r => { r.version = 1 }))
  assert.throws(() => editRack(rack, r => { r.sound.modules[1].fixed.mode = 'asr' }))
  assert.equal(saveRack(rack), old)
})

test('each tuple has a unique code, sparse slots and canonical IDs, including every reserved null', () => {
  assert.deepEqual(registry.map(({ code, model, variant }) =>
    [code, variant.model, model.revision, model.dspRevision, variant.revision]), [
    [1, 'tzdm-osc', 1, 1, 1], [2, 'tzdm-ar', 1, 1, 1], [3, 'tzdm-fold', 1, 1, 1],
    [4, 'tzdm-osc', 2, 2, 2], [5, 'tzdm-ar', 2, 2, 2], [6, 'tzdm-b-mult', 1, 1, 2],
    [7, 'tzdm-vcf', 1, 1, 1], [8, 'tzdm-mix4', 1, 1, 1],
  ])
  const appended = {
    4: [['hz', null], [null, 'pitch'], ['sin', 'tri', 'saw', 'pul', null]],
    5: [['rise', 'fall', null], [null, 'sig'], ['env', null]],
    6: [[], ['a-in', 'b-in'], ['a-out-1', 'a-out-2', 'a-out-3', 'b-out-1', 'b-out-2', 'b-out-3']],
    7: [['freq', 'res', 'depth'], ['in', 'freq-cv'], ['lp']],
    8: [['level1', 'depth', 'master'], ['in1', 'cv1'], ['out']],
  }
  for (const entry of registry) {
    const { code, model, variant, slots } = entry
    const name = variant.model
    assert.equal(descriptorFor(name, model.revision), entry)
    assert.equal(variant.modelRevision, model.revision)
    assert.equal(variant.id, name + '-3u')
    assert(Object.isFrozen(slots.inputs) && Object.isFrozen(model.ports) && Object.isFrozen(variant.panel.bindings))
    const ports = dir => Object.keys(model.ports).filter(id => model.ports[id].direction === dir)
    const groups = [Object.keys(model.params), ports('in'), ports('out')]
    assert.equal(new Set(groups.flat()).size, groups.flat().length)
    for (const [index, group] of ['params', 'inputs', 'outputs'].entries()) {
      const ids = slots[group]
      if (host.models[name]) {
        const original = host.models[name][group]
        assert.deepEqual(ids.slice(0, original.length), original)
        if (code <= 3) assert.deepEqual(ids, original)
      }
      if (code > 3) assert.deepEqual(ids, appended[code][index])
      assert.deepEqual(ids.filter(id => id !== null).sort(), groups[index].sort())
      ids.forEach((id, slot) => {
        if (id !== null) assert(slot < [4, 3, outputStride][index])
      })
    }
    for (const [alias, key] of Object.entries(model.aliases)) {
      assert.equal(resolveId(model, alias), key)
      assert(!groups.flat().includes(alias))
    }
  }
  for (const bad of [undefined, '2', [2], 0, 3, NaN]) assert.throws(() => createInstance('x', 'tzdm-osc', bad))
  for (const bad of ['constructor', 'tzdm-noise', 'tzdm-p-mult', ['tzdm-osc']])
    assert.throws(() => createInstance('x', bad, 1))
})

test('40HP voice pins its six instances, digital defaults, eight cables and LP path', () => {
  const { patch, title, id, revision } = voiceLesson
  assert.deepEqual([title, id, revision], ['One envelope, two jobs', 'one-envelope-two-jobs', 1])
  assert.equal(patch.version, 2)
  assert.deepEqual(openPatch(saveRack(patch)), patch)
  const { modules, cables, monitor } = patch.sound
  assert.deepEqual(modules.map(m => [m.id, descriptorFor(m.model, m.revision).code]),
    [['source', 4], ['motion', 5], ['split', 6], ['tone', 3], ['filter', 7], ['mix', 8]])
  assert.deepEqual(modules.map(m => m.params), [
    { hz: 220 }, { rise: 0.04, fall: 0.1 }, {}, { fold: 0.45, depth: 0.38, bias: 0, level: 0.68 },
    { freq: 0.35, res: 0.3, depth: 0.3 }, { level1: 0, depth: 0.625, master: 1 },
  ])
  assert.deepEqual(modules.map(m => m.fixed), [{ pulseDuty: 0.5 }, { mode: 'asr', shape: 'linear' }, {}, {}, {}, {}])
  assert.deepEqual(cables.map(c => [c.from, c.to]), [
    ['@test.pitch', 'source.pitch'], ['@test.gate', 'motion.sig'], ['motion.env', 'split.a-in'],
    ['split.a-out-1', 'filter.freq-cv'], ['split.a-out-2', 'mix.cv1'], ['source.tri', 'tone.in'],
    ['tone.out', 'filter.in'], ['filter.lp', 'mix.in1'],
  ])
  assert.equal(monitor, 'mix.out')
  assert.throws(() => { modules[0].params.hz = 110 })
  for (const [rack, hp, mm] of [[patch, 40, 200.9], [legacy(), 20, 100.3]]) {
    const faces = rack.sound.modules.map(m => descriptorFor(m.model, m.revision).variant)
    assert.equal(faces.reduce((n, v) => n + v.hp, 0), hp)
    assert.equal(faces.reduce((n, v) => n + Math.round(10 * v.panel.width), 0), mm * 10)
    assert(faces.every(v => v.panel.height === 128.5))
  }
  const { depth } = modules[5].params
  assert.equal((depth + 1) / 2, 0.8125)
  assert.equal(depth * 8, descriptorFor('tzdm-mix4', 1).model.ports.cv1.response.voltsPerUnit)
  assert.deepEqual(descriptorFor('tzdm-ar', 2).model.ports.sig.response, { highV: 2, lowV: 1.2 })
  assert.equal(descriptorFor('tzdm-osc', 2).model.ports.pitch.response.voltsPerOctave, 1)
})

test('only four bounded test sources, no module ID collision and no monitor or binding shortcut', () => {
  assert.equal(outputStride, 8)
  assert.deepEqual(Object.entries(sources).map(([id, s]) => [id, s.address]), [
    ['@test.pitch', 257], ['@test.gate', 258], ['@test.velocity', 259], ['@test.cc1', 260],
  ])
  const low = testVoltages(0, false, 0, 0)
  const high = testVoltages(127, true, 127, 127)
  for (const [id, spec] of Object.entries(sources)) {
    assert.deepEqual([low[id], high[id]], spec.nominalV)
    assert(spec.address > outputStride * limits.modules)
  }
  assert.deepEqual(testVoltages(60, true, 100, 32), {
    '@test.pitch': 0, '@test.gate': 5, '@test.velocity': 500 / 127, '@test.cc1': 160 / 127,
  })
  assert.equal(testVoltages(72, false, 0, 0)['@test.pitch'], 1)
  for (const value of [-1, 128, 1.5, '60', null, NaN, Infinity]) {
    for (const i of [0, 2, 3]) assert.throws(() => testVoltages(...[60, true, 127, 0].with(i, value)))
  }
  assert.throws(() => testVoltages(60, 1, 127, 0))
  assert.throws(() => createInstance('@test', 'tzdm-fold', 1))
  const rack = fresh()
  rack.sound.modules.push(createInstance('test', 'tzdm-fold', 1))
  rack.sound.cables.push({ from: 'test.out', to: 'split.b-in' },
    { from: '@test.velocity', to: 'test.in' }, { from: '@test.cc1', to: 'test.bias-cv' })
  assert.deepEqual(openPatch(saveRack(rack)), rack)
  for (const from of ['test.pitch', '@test.out', '@test.cc2', '@test.pitch.', '@test', 257, ['@test.pitch']])
    assert.throws(() => editRack(rack, r => { r.sound.cables[0].from = from }))
  for (const id of Object.keys(sources)) {
    assert.throws(() => editRack(rack, r => { r.sound.cables[0].to = id }))
    assert.throws(() => editRack(rack, r => { r.sound.monitor = id }))
    assert.throws(() => editRack(rack, r => { r.bindings = [{ kind: 'macro', id: 'm', target: id }] }))
  }
})

test('each buffered bank has three independent outputs, B normal depends on presence of a cable', () => {
  const { ports } = descriptorFor('tzdm-b-mult', 1).model
  assert.equal(ports['a-in'].normalV, 0)
  assert.equal(ports['b-in'].normalFrom, 'a-in')
  assert(!Object.hasOwn(ports['b-in'], 'normalV'))
  const rack = fresh()
  const connected = editRack(rack, r => {
    r.sound.cables.push({ from: '@test.cc1', to: 'split.b-in' })
  })
  assert.equal(testVoltages(60, true, 127, 0)['@test.cc1'], 0)
  assert.deepEqual(openPatch(saveRack(connected)).sound.cables.at(-1), { from: '@test.cc1', to: 'split.b-in' })
  assert.deepEqual(editRack(connected, r => { r.sound.cables.pop() }), rack)
  for (const bank of ['a', 'b']) {
    assert.equal(ports[bank + '-in'].response.limitV, 10)
    for (const index of [1, 2, 3]) {
      const key = bank + '-out-' + index
      assert.deepEqual(ports[key].nominalV, [-10, 10])
      assert.equal(ports[key].follows, bank + '-in')
      assert.equal(ports[key].signal, 'OUT ' + index)
      const out = 'split.' + key
      const feedback = editRack(rack, r => {
        r.sound.monitor = out
        r.sound.cables.push({ from: out, to: 'split.b-in' }, { from: out, to: 'tone.bias-cv' })
      })
      assert.deepEqual(openPatch(saveRack(feedback)), feedback)
    }
  }
})

test('each control accepts only finite values in its range and every single-field tuple mismatch fails', () => {
  for (const { model, variant } of registry) {
    const item = createInstance('node', variant.model, model.revision)
    const rack = { format: 'tzdm.rack', version: 2, sound: { modules: [item], cables: [], monitor: null } }
    assert.deepEqual(openPatch(saveRack(rack)), rack)
    for (const key of ['revision', 'dspRevision', 'variantRevision', 'variant', 'model']) {
      assert.throws(() => editRack(rack, r => {
        r.sound.modules[0][key] = typeof item[key] === 'string' ? item[key] + '-1u' : 3 - item[key]
      }))
    }
    for (const [key, spec] of Object.entries(model.params)) {
      assert.equal(item.params[key], spec.default)
      for (const value of [spec.min, spec.max]) {
        const next = editRack(rack, r => { r.sound.modules[0].params[key] = value })
        assert.equal(openPatch(saveRack(next)).sound.modules[0].params[key], value)
      }
      for (const value of [spec.min - 0.01, spec.max + 0.01, Infinity, NaN, null, '0'])
        assert.throws(() => editRack(rack, r => { r.sound.modules[0].params[key] = value }))
    }
  }
})

test('strict imports reject inactive refs, aliases, ambiguity and unknown state atomically', () => {
  const text = saveRack(fresh())
  const state = importState(importState(null, saveRack(legacy())), text)
  const before = structuredClone(state)
  function reject(bad, expected) {
    let current = state
    assert.throws(() => { current = importState(current, bad) }, expected)
    assert.equal(current, state)
    assert.deepEqual(current, before)
  }
  for (const change of [
    r => { r.version = 1 }, r => { r.version = 3 }, r => { r.note = 60 },
    r => { r.sound.events = [] }, r => { r.sound.cables[0].velocity = 42 },
    r => { r.sound.modules[0].params.fm = 0 }, r => { r.sound.modules[0].id = 'tone' },
    r => { r.sound.modules[1].fixed.mode = 'loop' }, r => { r.sound.modules[1].fixed.shape = 'curve' },
    r => { r.sound.modules[1].params.mode = 1 }, r => { r.sound.modules[2].variant = 'tzdm-b-mult-1u' },
    r => { r.sound.modules[2].variantRevision = 1 }, r => { r.sound.modules[2].model = 'tzdm-p-mult' },
    r => { r.sound.modules[3].params['cv-depth'] = 0 },
    r => { r.sound.modules[4].params.gain = 0 }, r => { delete r.sound.modules[4].params.res },
    r => { r.sound.modules[5].params.level2 = 0 }, r => { r.sound.modules[5].fixed.master = 1 },
    r => { r.sound.cables.push({ from: 'source.tri', to: 'source.pitch' }) },
    r => { r.sound.cables.push({ from: '@test.gate', to: 'source.pitch' }) },
    r => { r.sound.cables.push(r.sound.cables[2]) },
    r => { r.bindings = [{ id: 'm', kind: 'macro', target: 'tone.cv-depth' }] },
    r => { r.view = { panX: 0, panY: 0, zoom: 1, positions: [], note: 60 } },
  ]) {
    const invalid = fresh()
    change(invalid)
    reject(JSON.stringify(invalid))
    assert.throws(() => saveRack(invalid))
  }
  for (const from of ['source.triangle', 'motion.envelope', 'motion.eoc', 'split.a-out-4', 'filter.out',
    'filter.hp', 'filter.bp', 'mix.in1', 'source.pitch', 'filter.lp.x', 'mix.constructor']) {
    reject(text.replace('source.tri', from))
  }
  for (const to of ['source.fm', 'source.sync', 'motion.rise-cv', 'filter.res-cv', 'filter.gain-cv',
    'mix.in2', 'mix.cv2', 'mix.master-cv', 'split.a-out-1', 'filter.lp']) {
    reject(text.replace('source.pitch', to))
  }
  reject(text.replace('"level1":0', '"level1":0,"level\\u0031":1'), /Duplicate JSON member/)
  reject(text.replace('"from":', '"fr\\u006fm":"source.tri","from":'), /Duplicate JSON member/)
  reject(text.replace('"version":2', '"version":1,"version":2'), /Duplicate JSON member/)
  reject(text.replace('"freq":0.35', '"freq":1e999'), /Out of range/)
  reject(text.slice(0, -1), SyntaxError)
  reject('['.repeat(33) + '0' + ']'.repeat(33), /nesting/)
  reject(text.padEnd(32769), /32 KiB/)
  reject('"' + 'é'.repeat(16384) + '"', /32 KiB/)
  assert.equal(saveRack(openPatch(text.padEnd(32768))), text)
  assert.throws(() => { state.active.sound.cables[0].to = 'tone.bias-cv' })
  assert.throws(() => { state.undo.push(legacy()) })
})

test('simultaneous capacity and undo limits include adapter cables and opaque bindings', () => {
  const modules = Array.from({ length: 32 }, (_, i) => createInstance('n' + i, 'tzdm-fold', 1))
  const cables = modules.flatMap(m => ['in', 'bias-cv'].map(port => ({ from: '@test.pitch', to: m.id + '.' + port })))
  const bindings = modules.map(m => ({ id: m.id, target: m.id + '.depth', kind: 'macro' }))
  const rack = { format: 'tzdm.rack', version: 2, sound: { modules, cables, monitor: null }, bindings }
  assert.deepEqual([limits.modules, limits.cables, limits.bindings, limits.undo, limits.bytes, limits.jsonDepth],
    [32, 64, 32, 32, 32768, 32])
  assert.deepEqual(openPatch(saveRack(rack)), rack)
  assert.throws(() => editRack(rack, r => { r.sound.modules.push(createInstance('last', 'tzdm-osc', 2)) }), /oversized/)
  assert.throws(() => editRack(rack, r => { r.sound.cables.push({ from: 'n0.out', to: 'n1.fold-cv' }) }), /oversized/)
  assert.throws(() => editRack(rack, r => { r.bindings.push({ id: 'extra', target: 'n1.fold', kind: 'device' }) }), /oversized/)
  const first = importState(null, saveRack(rack))
  let current = first
  for (let i = 0; i < 33; i++) current = importState(current, saveRack(i % 2 ? legacy() : fresh()))
  assert.equal(current.undo.length, 32)
  assert(!current.undo.includes(first.active))
  assert.equal(current.undo[0].version, 2)
  assert.equal(current.undo.at(-1).version, 1)
})
