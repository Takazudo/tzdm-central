import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { models, resolveId } from '../models.mjs'
import { variants } from '../variants.mjs'
import { registry, descriptorFor } from '../registry-v2.mjs'
import host from '../host-map.json' with { type: 'json' }

const read = path => readFileSync(new URL('../../../' + path, import.meta.url))
const json = path => JSON.parse(read(path))
const digest = bytes => createHash('sha256').update(bytes).digest('hex')

// Scoped projections at 4868036690ae9fb675e6678b04e219fc9f9aa3bd, so a shallow
// checkout works. Review new board inputs before adding a successor baseline.
const snapshot = {
  'tzdm-osc': '7f632fdafb4222bae3db868e387cb2004438bf883d6ff5160e5057baa6ad2913',
  'tzdm-ar': '34568c2334a5daa8645d48de37c7e6d2ed80191d2b76c549b5564e2ad492a255',
  'tzdm-fold': 'fcab39867b11937bf2d9a18ab2d42c03da81ee4a772cd39af07fe12c51591e5e',
  'tzdm-b-mult': 'e0179a97a4baee2f4bf9a589cf2dd9f7165f3bfdbb82cb50cd61032bd328bc9d',
  'tzdm-p-mult': '5b51d3e658f071833e12725e83def58537ddbb45563e3c7d82a63f13f9fe2efb',
  // Additional projections at 9036c32d7a0942b117c37d07c77e94894e9da71c.
  'tzdm-mix4': 'fe2fcbb6c0e2623d83d576b86b28c9a1b999091055da8ea4398c447355166dd8',
  'tzdm-vcf': '378afb8a7b2ec35bfca11da8c935f282327e453457a9443496d36eb362be56f2',
}

const hub = json('catalog/hub.json')
const usage = json('catalog/usage.json')
const panels = json('doc/src/components/panels.json')
const signals = Object.fromEntries(Object.keys(snapshot).map(id => [id, json('signals/jacks/' + id + '.json')]))

function unique(rows, key, value) {
  const matches = rows.filter(row => row[key] === value)
  assert.equal(matches.length, 1, 'Missing or ambiguous ' + value)
  return matches[0]
}

function inputs(v) {
  return {
    board: unique(hub.modules, 'id', v.model),
    panel: unique(panels, 'id', v.id),
    signal: signals[v.model],
    sha256: digest(read('doc/public' + v.panel.asset)),
  }
}

function verify(v, { board, panel, signal, sha256 }, model = models[v.model]) {
  assert.equal(board.repository, 'Takazudo/' + v.model)
  assert.equal(board.commit, v.boardRevision)
  assert.equal(usage.modules[v.model], v.boardRevision)
  assert.deepEqual(board.boards.filter(id => !id.includes('-mult-') || id.includes('-' + v.units + 'u')), v.boards)
  assert.equal(panel.commit, v.boardRevision)
  assert.equal(panel.module, v.model)
  assert.equal(panel.id, v.id)
  assert.equal(panel.sha256, sha256)
  assert.equal(v.panel.sha256, sha256)
  assert.equal(v.panel.unit, 'mm')
  assert.deepEqual([panel.units, panel.hp, panel.w, panel.h], [v.units, v.hp, v.panel.width, v.panel.height])
  assert.equal(signal.module, v.model)
  const bindings = v.panel.bindings
  const ports = v.playable ? model.ports : Object.assign({}, ...v.banks.map(bank => bank.ports))
  const controls = v.playable ? model.params : {}
  const switches = v.model === 'tzdm-ar' ? ['mode', 'shape'] : []
  assert.deepEqual(Object.keys(bindings).sort(), [...Object.keys(ports), ...Object.keys(controls), ...switches].sort())
  const refs = new Set()
  for (const [id, binding] of Object.entries(bindings)) {
    const actual = unique(panel.parts, 'ref', binding.ref)
    assert(!refs.has(binding.ref))
    refs.add(binding.ref)
    for (const [key, value] of Object.entries(binding)) assert.equal(actual[key], value, v.id + '.' + id + '.' + key)
    if (ports[id]) {
      const jack = signal.jacks[ports[id].signal ?? binding.name]
      assert.equal(jack.direction, ports[id].direction)
      assert.equal(actual.kind, jack.direction)
      if (v.playable) assert.deepEqual(jack.kinds, ports[id].kinds)
      if (jack.full_v) assert.equal(ports[id].response.voltsPerUnit, jack.full_v)
      if (id === 'sig') {
        assert.equal(ports[id].response.highV, jack.high_v)
        assert.equal(ports[id].response.lowV, jack.low_v)
      }
      if (v.playable && v.banks.length) {
        if (jack.direction === 'in') assert.equal(ports[id].response.limitV, jack.clean_v)
        else assert.deepEqual(ports[id].nominalV, jack.volts)
      }
      if (v.banks.length && jack.direction === 'out') assert.equal(jack.follows, 'IN')
    } else if (controls[id]) {
      assert.equal(actual.centred, controls[id].centreClick)
      assert(['knob', 'trimmer', 'slider'].includes(actual.kind))
    } else {
      assert.equal(actual.kind, 'toggle')
      assert(Object.hasOwn(model.fixed, id))
    }
  }
}

test('board and panel pins, real SVG bytes, bindings, detents and jack contracts', () => {
  assert.equal(Object.keys(variants).length, 7)
  for (const v of Object.values(variants)) verify(v, inputs(v))
  for (const { variant, model } of registry) verify(variant, inputs(variant), model)
  for (const [id, expected] of Object.entries(snapshot)) {
    const board = unique(hub.modules, 'id', id)
    const layouts = panels.filter(p => p.module === id).sort((a, b) => a.units - b.units)
    assert.equal(digest(JSON.stringify([board, layouts, signals[id]])), expected, id + ' needs design review')
  }
})

test('R02 pins bind to exact jacks, sliders and depth controls even where labels repeat', () => {
  const pins = {
    'tzdm-osc': { pitch: 'J1', hz: 'RV1', sin: 'J5', tri: 'J6', saw: 'J7', pul: 'J8' },
    'tzdm-ar': { sig: 'J1', rise: 'RV1', fall: 'RV2', mode: 'SW1', shape: 'SW2', env: 'J6' },
    'tzdm-b-mult': {
      'a-in': 'J1', 'a-out-1': 'J2', 'a-out-2': 'J3', 'a-out-3': 'J4',
      'b-in': 'J5', 'b-out-1': 'J6', 'b-out-2': 'J7', 'b-out-3': 'J8',
    },
    'tzdm-vcf': { in: 'J1', 'freq-cv': 'J2', lp: 'J5', freq: 'RV1', res: 'RV2', depth: 'RV4' },
    'tzdm-mix4': { in1: 'J1', cv1: 'J6', out: 'J5', level1: 'RV1', depth: 'RV6', master: 'RV5' },
  }
  for (const [name, refs] of Object.entries(pins)) {
    const revision = ['tzdm-osc', 'tzdm-ar'].includes(name) ? 2 : 1
    const { variant, model } = descriptorFor(name, revision)
    const { bindings } = variant.panel
    const input = Object.keys(refs).find(key => refs[key] === 'J1')
    const signal = model.ports[input].signal ?? bindings[input].name
    assert.deepEqual(Object.fromEntries(Object.entries(bindings).map(([key, b]) => [key, b.ref])), refs)
    for (const edit of [
      d => { d.board.commit = d.panel.commit = 'c'.repeat(40) },
      d => { d.panel.sha256 = d.sha256 = digest('replacement') },
      d => { unique(d.panel.parts, 'ref', 'J1').y += 0.01 },
      d => { d.panel.parts.push(unique(d.panel.parts, 'ref', 'J1')) },
      d => { d.signal.jacks[signal].direction = 'out' },
    ]) {
      const changed = structuredClone(inputs(variant))
      edit(changed)
      assert.throws(() => verify(variant, changed, model))
    }
  }
})

test('each registered part centre matches a single cutout in the actual front SVG', () => {
  // The pinned generator writes one absolute polygon per cutout in the metal
  // path. Skip the outer outline and allow 0.01 mm for coordinate rounding.
  const middle = values => (Math.min(...values) + Math.max(...values)) / 2
  for (const { variant: { id, panel } } of registry) {
    const svg = read('doc/public' + panel.asset).toString()
    const path = svg.match(/id="metal"[^>]* d="([^"]+)"/)[1]
    const centres = path.split('M').slice(2).map(polygon => {
      const points = polygon.slice(0, -1).split(' ').map(Number)
      return [middle(points.filter((_, i) => i % 2 === 0)), middle(points.filter((_, i) => i % 2 === 1))]
    })
    for (const { ref, x, y } of Object.values(panel.bindings)) {
      assert.equal(centres.filter(([u, v]) => Math.hypot(u - x, v - y) < 0.01).length, 1, id + '.' + ref)
    }
  }
})

test('fail on a changed drawing, coherent rehash, shifted or ambiguous part, reversed port or new pin', () => {
  const v = variants['tzdm-fold-3u']
  for (const edit of [
    data => { data.sha256 = digest('other drawing') },
    data => { data.panel.sha256 = data.sha256 = digest('other drawing') },
    data => { data.board.commit = data.panel.commit = '1'.repeat(40) },
    data => { data.panel.parts[0].x += 1 },
    data => { data.panel.parts[0].ref = 'J100' },
    data => { data.panel.parts.push(data.panel.parts[0]) },
    data => { data.signal.jacks.OUT.direction = 'in' },
    data => { data.panel.parts[0].kind = 'out' },
    data => { data.signal.jacks['FOLD CV'].full_v = 10 },
  ]) {
    const data = structuredClone(inputs(v))
    edit(data)
    assert.throws(() => verify(v, data))
  }
})

test('buffered normals and passive copper groups belong to the physical variant', () => {
  const single = variants['tzdm-b-mult-1u']
  const dual = variants['tzdm-b-mult-3u']
  assert.deepEqual(single.banks.map(bank => bank.id), ['a'])
  assert.deepEqual(dual.banks[0], single.banks[0])
  assert.deepEqual(single.banks[0].normal, { volts: 0 })
  assert.deepEqual(dual.banks[1].normal, { from: 'a-in' })
  assert.equal(dual.banks[1].input, 'b-in')
  for (const v of [single, dual]) {
    for (const bank of v.banks) {
      assert.equal(bank.type, 'buffered')
      assert.deepEqual(Object.values(bank.ports).map(p => p.direction), ['in', 'out', 'out', 'out'])
    }
  }
  for (const units of [1, 3]) {
    const v = variants['tzdm-p-mult-' + units + 'u']
    assert.equal(v.banks.length, units === 1 ? 1 : 2)
    for (const bank of v.banks) {
      assert.equal(bank.type, 'passive-net')
      assert.equal(Object.keys(bank.ports).length, 4)
      assert(Object.values(bank.ports).every(p => p.direction === 'link'))
      assert(!('input' in bank || 'normal' in bank))
    }
  }
  assert.deepEqual(Object.values(variants).filter(v => v.playable).map(v => v.id).sort(),
    ['tzdm-ar-3u', 'tzdm-fold-3u', 'tzdm-osc-3u'])
})

// A null is permanently reserved. Extend only after the last occupied OR reserved slot.
const originalSlots = {
  'tzdm-osc': [['hz', null], [null], ['sin', 'tri', 'saw', 'pul', null]],
  'tzdm-ar': [['rise', 'fall', null], [null], ['env', null]],
  'tzdm-fold': [['fold', 'depth', 'bias', 'level', null], ['in', 'fold-cv', 'bias-cv', null], ['out', null]],
}

function verifyMap(id, model, map) {
  assert.equal(map.revision, model.revision)
  const ports = direction => Object.keys(model.ports).filter(key => model.ports[key].direction === direction)
  const ids = [Object.keys(model.params), ports('in'), ports('out')]
  assert.equal(new Set(ids.flat()).size, ids.flat().length)
  for (const [i, slots] of [map.params, map.inputs, map.outputs].entries()) {
    const prefix = originalSlots[id][i]
    assert.deepEqual(slots.slice(0, prefix.length), prefix)
    assert.deepEqual(slots.filter(x => x !== null).sort(), ids[i].sort())
  }
  for (const [alias, target] of Object.entries(model.aliases)) {
    assert(!ids.flat().includes(alias) && ids.flat().includes(target))
    assert.equal(resolveId(model, alias), target)
  }
}

test('host slots are append-only and aliases resolve independently of label, order and layout', () => {
  assert.equal(host.version, 1)
  assert.deepEqual(Object.keys(host.models).sort(), Object.keys(models).sort())
  for (const [id, model] of Object.entries(models)) {
    const copy = structuredClone(model)
    for (const key of ['params', 'ports']) {
      copy[key] = Object.fromEntries(Object.entries(copy[key]).reverse())
      for (const item of Object.values(copy[key])) item.label = 'renamed'
    }
    verifyMap(id, copy, host.models[id])
    const data = inputs(variants[id + '-3u'])
    verify(variants[id + '-3u'], { ...data, panel: { ...data.panel, parts: data.panel.parts.toReversed() } })
  }
  const fold = models['tzdm-fold']
  assert.equal(resolveId(fold, 'cv-depth'), 'depth')
  assert.equal(resolveId(fold, 'CV DEPTH'), undefined)
  assert.equal(resolveId(fold, 'constructor'), undefined)
  for (const edit of [
    map => { map.params.reverse() },
    map => { map.params[4] = 'depth' },
    map => { map.outputs[0] = 'in' },
  ]) {
    const map = structuredClone(host.models['tzdm-fold'])
    edit(map)
    assert.throws(() => verifyMap('tzdm-fold', fold, map))
  }
})

test('the published logical IDs keep their exact hardware references even for like-for-like parts', () => {
  const pins = {
    'tzdm-osc-3u': { hz: 'RV1', sin: 'J5', tri: 'J6', saw: 'J7', pul: 'J8' },
    'tzdm-ar-3u': { rise: 'RV1', fall: 'RV2', mode: 'SW1', shape: 'SW2', env: 'J6' },
    'tzdm-fold-3u': {
      fold: 'RV1', depth: 'RV2', bias: 'RV3', level: 'RV4',
      in: 'J1', 'fold-cv': 'J2', 'bias-cv': 'J3', out: 'J4',
    },
  }
  for (const [id, expected] of Object.entries(pins)) {
    const { bindings } = variants[id].panel
    assert.deepEqual(Object.fromEntries(Object.entries(bindings).map(([key, b]) => [key, b.ref])), expected)
  }
  const fold = models['tzdm-fold'].ports
  for (const id of ['in', 'fold-cv', 'bias-cv']) assert.equal(fold[id].normalV, 0)
  assert.equal(fold['fold-cv'].response.scaleBy, 'depth')
  assert(!Object.hasOwn(fold['bias-cv'].response, 'scaleBy'))
  assert.equal(fold['bias-cv'].response.provisional, true)
})
