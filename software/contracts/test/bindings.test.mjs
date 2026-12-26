import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { models, resolveId } from '../models.mjs'
import { variants } from '../variants.mjs'
import host from '../host-map.json' with { type: 'json' }

const read = path => readFileSync(new URL('../../../' + path, import.meta.url))
const json = path => JSON.parse(read(path))
const digest = bytes => createHash('sha256').update(bytes).digest('hex')

// Scoped projections at e73ff767071c5dbdc38c37f517a716f67aa654d4, so a shallow
// checkout works. Review new board inputs before adding a successor baseline.
const snapshot = {
  'tzdm-osc': 'bb2d6f221c64fa99ad1468acb3cb26f1bfcb26e3eb8f7a6315547e424684da7d',
  'tzdm-ar': '578722a184cfc5d09eafe2a5e33cbbe165f979a34937a3d73a83a046ca230d27',
  'tzdm-fold': 'b79c76584f43cf628f7b9d62129a72754895d09aa165965dfceca100f22dc12b',
  'tzdm-b-mult': '770419eaaab841a1cf5b3dce86daa7f389fdc1d5f192a08582649b69117a9777',
  'tzdm-p-mult': '8906fa733d4d5e0a02fe6f123e8018d001a91e1cc89f4c1a14dec9c9d3553d97',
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

function verify(v, { board, panel, signal, sha256 }) {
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
  const model = models[v.model]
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
  for (const [id, expected] of Object.entries(snapshot)) {
    const board = unique(hub.modules, 'id', id)
    const layouts = panels.filter(p => p.module === id).sort((a, b) => a.units - b.units)
    assert.equal(digest(JSON.stringify([board, layouts, signals[id]])), expected, id + ' needs design review')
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
