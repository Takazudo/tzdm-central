import assert from 'node:assert/strict'
import test from 'node:test'
import { localText, negotiateCapabilities, pointPosition, routingFor, validateCatalog } from '@tzdm/contracts/authoring'
import { models } from '@tzdm/contracts/catalog'

function reject(edit, pattern) {
  const model = structuredClone(models.OSC)
  const panel = model.panels.find(p => p.id === 'tzdm-osc-3u')
  edit(model, panel, panel.points[0], model.routing)
  assert.throws(() => validateCatalog({ OSC: model }), pattern)
}

test('the original explanatory set remains present, translated and linked on each face', () => {
  const original = 'OSC AR B-MULT FOLD VCF MIX4 OUT KEY NOISE SH AO P-MULT AB MIX5 SEL-V MINMAX SCOPES'.split(' ')
  const snapshot = structuredClone(models)
  assert.equal(validateCatalog(models), models)
  assert.deepEqual(models, snapshot)
  const panels = original.flatMap(code => models[code].panels)
  assert.ok(panels.length >= 28)
  assert.ok(panels.flatMap(p => p.points).length >= 108)
  for (const code of original) for (const panel of models[code].panels) {
    const { nodes } = routingFor(models[code], panel)
    for (const point of panel.points) {
      assert.ok(point.body.ja && point.body.en)
      assert.ok(nodes.some(node => node.refs.includes(point.ref)), point.id)
    }
  }
})

test('stable identity at catalog, panel and part scope', () => {
  assert.throws(() => validateCatalog({ OSC: models.OSC, COPY: models.OSC }), /duplicate/)
  reject(m => { m.schemaVersion = 2 }, /OSC/)
  reject(m => { m.panels = [] }, /OSC/)
  reject((m, p) => { p.id = m.panels[0].id }, /duplicate/)
  reject(m => m.ports.push(m.ports[0]), /port/)
  reject((m, p) => p.controls.push(p.ports[0]), /duplicate/)
  reject((m, p) => p.ports.push('MISSING'), /unknown port/)
  reject((m, p, pt) => { pt.id = p.points[1].id }, /duplicate/)
  reject((m, p, pt) => { pt.ref = 'J99' }, /unknown ref/)
  reject((m, p, pt) => p.points.push({ ...pt, id: 'copy' }), /duplicate/)
  reject((m, p, pt) => { pt.category = 'output' }, /category/)
  reject((m, p) => { p.disabled = ['MISSING'] }, /disabled/)
})

test('an extension may require a part on a subset of faces, but not a missing part', () => {
  const catalog = { 'B-MULT': structuredClone(models['B-MULT']) }
  const mult = catalog['B-MULT']
  const extension = mult.extensions.find(e => e.bind === 'normalizeB')
  assert.equal(extension.requires, 'J5')
  assert.ok(!mult.panels.find(p => p.u === 1).ports.includes(extension.requires))
  validateCatalog(catalog)
  extension.requires = 'J99'
  assert.throws(() => validateCatalog(catalog), /normalizeB · unknown required ref J99/)
})

test('geometry uses top-left percentages or the mapped part centre, never a partial pair', () => {
  const panel = models.OSC.panels.find(p => p.id === 'tzdm-osc-3u')
  const { w, h, parts } = panel.layout
  const { x, y } = parts.find(p => p.ref === 'J1')
  assert.deepEqual(pointPosition(panel, { ref: 'J1' }), { x: x / w * 100, y: y / h * 100 })
  assert.deepEqual(pointPosition(panel, { x: 0, y: 100 }), { x: 0, y: 100 })
  for (const change of [{ hp: 0 }, { hp: 513 }, { hp: 2.5 }, { u: 2 }, { minHp: 9, maxHp: 20 }])
    reject((m, p) => Object.assign(p, change), /geometry/)
  reject((m, p) => { p.layout.units = 1 }, /geometry/)
  reject((m, p) => { p.layout.parts[0].x = Infinity }, /geometry/)
  reject((m, p) => { p.layout.parts = [] }, /missing/)
  reject((m, p, pt) => { delete pt.x }, /position/)
  reject((m, p, pt) => { pt.y = -1 }, /position/)
  reject((m, p, pt) => { pt.x = 100.1 }, /position/)
})

test('English fallback is per field, with required copy and strict colors', () => {
  const m = structuredClone(models.OSC)
  const point = m.panels[0].points[0]
  delete point.label.ja
  assert.equal(localText(point.label, 'ja'), point.label.en)
  assert.equal(localText(point.body, 'ja'), point.body.ja)
  assert.equal(localText(point.body, 'fr'), point.body.en)
  validateCatalog({ OSC: m })
  reject((m, p, pt) => { delete pt.body.en }, /body/)
  reject((m, p, pt) => { pt.body.ja = 42 }, /body/)
  reject((m, p, pt) => { pt.color = '#abc12300' }, /color/)
  reject((m, p, pt, g) => { g.nodes[0].color = 'red' }, /routing/)
})

test('panel override wins, conditional links must exist and cycles are legal', () => {
  const mult = models['B-MULT']
  const banks = p => routingFor(mult, p).nodes.filter(n => n.id.startsWith('bank')).length
  assert.equal(banks(mult.panels.find(p => p.u === 1)), 1)
  assert.equal(banks(mult.panels.find(p => p.id === 'tzdm-b-mult-3u')), 2)
  const m = structuredClone(models.OSC)
  m.routing.edges.push(['phase', 'convert'])
  m.routing.conditional = [['phase', 'convert', { en: 'Feedback enabled' }]]
  validateCatalog({ OSC: m })
  reject((m, p, pt, g) => g.nodes.push(g.nodes[0]), /duplicate/)
  reject((m, p, pt, g) => g.nodes[0].refs.push('UNKNOWN'), /unknown ref/)
  reject((m, p, pt, g) => g.nodes[1].refs.push('J1'), /duplicate/)
  reject((m, p, pt, g) => { g.nodes[0].refs = [] }, /unlinked point/)
  reject((m, p, pt, g) => g.edges.push(['phase', 'absent']), /unknown edge/)
  reject((m, p, pt, g) => g.edges.push(g.edges[0]), /duplicate/)
  reject((m, p, pt, g) => { g.conditional = [['phase', 'convert']] }, /missing edge/)
  reject((m, p, pt, g) => { g.conditional = [g.edges[0], g.edges[0]] }, /duplicate/)
})

test('unsupported features stay separate from declarations and disabled parts stay documented', () => {
  const model = structuredClone(models.OSC)
  model.capabilities = ['guide', 'future-audio']
  const panel = model.panels[0]
  panel.disabled = ['J1', 'RV1']
  panel.routing = { nodes: [], edges: [] }
  validateCatalog({ OSC: model })
  assert.equal(routingFor(model, panel), panel.routing)
  assert.deepEqual(negotiateCapabilities(model, new Set(['guide', 'layout'])),
    { supported: ['guide'], unsupported: ['future-audio'] })
  assert.deepEqual(panel.disabled, ['J1', 'RV1'])
  reject(m => { m.capabilities = ['audio', 'audio'] }, /duplicate/)
  reject(m => { m.implementation = { kind: 'unknown', entry: 'anything' } }, /implementation/)
  reject(m => { m.provenance = { source: 'example' } }, /provenance/)
})
