// Authored reference data only. Neither a label nor a capability enables a DSP slot.
import { limits } from './v3/wire.mjs'

const text = value => typeof value === 'string' && value.trim().length > 0
const record = value => value && typeof value === 'object' && !Array.isArray(value)
const id = value => text(value) && /^[a-z][a-z0-9_.-]*$/i.test(value) && !Object.hasOwn(Object.prototype, value)
const color = value => text(value) && /^#[0-9a-f]{6}$/i.test(value)
const inside = (n, max) => Number.isFinite(n) && n >= 0 && n <= max
const width = n => Number.isInteger(n) && n > 0 && n <= limits.hp

function check(ok, path) {
  if (!ok) throw new TypeError('Invalid authoring data · ' + path)
}

function translated(value, path) {
  check(record(value) && Object.hasOwn(value, 'en') && text(value.en) && Object.values(value).every(text), path)
}

function add(set, key, path) {
  check(!set.has(key), path + ' · duplicate ' + key)
  set.add(key)
}

function identifiers(list, path) {
  check(Array.isArray(list), path)
  const seen = new Set()
  for (const key of list) {
    check(id(key), path)
    add(seen, key, path)
  }
  return seen
}

export function localText(value, lang) {
  return text(value?.[lang]) ? value[lang] : value?.en ?? ''
}

export function negotiateCapabilities(model, available) {
  const host = new Set(available)
  const supported = [], unsupported = []
  for (const key of model.capabilities ?? []) (host.has(key) ? supported : unsupported).push(key)
  return { supported, unsupported }
}

export function routingFor(model, panel) {
  return panel.routing ?? model.routing ?? { nodes: [], edges: [] }
}

// Explicit coordinates are percentages. Otherwise project the physical centre in mm.
export function pointPosition(panel, point) {
  const path = panel.id + '/' + point.ref + ' · position'
  let { x, y } = point
  if (x === undefined && y === undefined) {
    const part = panel.layout?.parts.find(p => p.ref === point.ref)
    check(part, path)
    x = part.x / panel.layout.w * 100
    y = part.y / panel.layout.h * 100
  }
  check(inside(x, 100) && inside(y, 100), path)
  return { x, y }
}

function geometry(model, panel, refs) {
  const { layout, hp, u, minHp, maxHp } = panel
  const path = panel.id + ' · geometry'
  check(width(hp) && (u === 1 || u === 3), path)
  if (minHp !== undefined || maxHp !== undefined)
    check(width(minHp) && width(maxHp) && minHp <= hp && hp <= maxHp, path)
  if (layout === undefined) return
  check(record(layout) && Array.isArray(layout.parts), path)
  const { w, h, parts, screws = [] } = layout
  check(Number.isFinite(w) && w > 0 && Number.isFinite(h) && h > 0, path)
  for (const [field, expected] of Object.entries({ id: panel.id, module: model.id, units: u, hp }))
    if (field in layout) check(layout[field] === expected, path + ' · ' + field)
  const mapped = identifiers(parts.map(p => p.ref), path)
  for (const ref of refs) check(mapped.has(ref), path + ' · missing ' + ref)
  for (const part of parts) check(inside(part.x, w) && inside(part.y, h), path + ' · ' + part.ref)
  check(Array.isArray(screws) && screws.every(pair => Array.isArray(pair) && pair.length === 2 &&
    inside(pair[0], w) && inside(pair[1], h)), path + ' · screws')
}

function routing(graph, refs, path) {
  check(record(graph) && Array.isArray(graph.nodes) && Array.isArray(graph.edges), path)
  if ('description' in graph) translated(graph.description, path + ' · description')
  const nodes = identifiers(graph.nodes.map(node => node.id), path + ' · nodes')
  const links = new Set()
  for (const node of graph.nodes) {
    const name = path + '/' + node.id
    translated(node.label, name + ' · label')
    check(color(node.color) && ['in', 'out', 'control', 'process', 'monitor'].includes(node.role), name)
    check(Array.isArray(node.refs), name)
    for (const ref of node.refs) {
      check(refs.has(ref), name + ' · unknown ref ' + ref)
      add(links, ref, name)
    }
  }
  // Cycles are valid. Conditions annotate existing directed edges.
  const edges = new Set(), conditions = new Set()
  function pair(edge, conditional) {
    check(Array.isArray(edge) && (edge.length === 2 || (conditional && edge.length === 3)), path + ' · edge')
    const [from, to, label] = edge
    check(nodes.has(from) && nodes.has(to), path + ' · unknown edge endpoint')
    const key = from + '/' + to
    if (conditional) check(edges.has(key), path + ' · missing edge ' + key)
    if (edge.length === 3 && !text(label)) translated(label, path + ' · condition')
    add(conditional ? conditions : edges, key, path)
  }
  for (const edge of graph.edges) pair(edge, false)
  const { conditional = [] } = graph
  check(Array.isArray(conditional), path + ' · conditional')
  for (const edge of conditional) pair(edge, true)
  return links
}

function validatePanel(model, panel, ports, points) {
  const path = panel.id
  check(text(panel.family) && Array.isArray(panel.ports) && Array.isArray(panel.controls), path)
  const refs = identifiers([...panel.ports, ...panel.controls], path + ' · part refs')
  for (const ref of panel.ports) check(ports.has(ref), path + ' · unknown port ' + ref)
  for (const ref of panel.controls) check(!ports.has(ref), path + ' · control ' + ref)
  const { disabled = [] } = panel
  for (const ref of identifiers(disabled, path + ' · disabled')) check(refs.has(ref), path + ' · disabled ' + ref)
  geometry(model, panel, refs)
  const graph = routingFor(model, panel)
  const linked = routing(graph, refs, path + ' · routing')
  const marked = new Set()
  check(Array.isArray(panel.points), path + ' · points')
  for (const point of panel.points) {
    const { ref, category } = point
    check(text(point.id) && point.id.split('/').every(id), path + ' · point id')
    add(points, point.id, path)
    check(refs.has(ref), path + ' · unknown ref ' + ref)
    add(marked, ref, path)
    if (graph.nodes.length) check(linked.has(ref), path + ' · unlinked point ' + ref)
    check(ports.has(ref) ? category === (ports.get(ref) === 'in' ? 'input' : 'output') :
      ['control', 'mode'].includes(category), point.id + ' · category')
    check(color(point.color), point.id + ' · color')
    translated(point.label, point.id + ' · label')
    translated(point.body, point.id + ' · body')
    pointPosition(panel, point)
  }
  return refs
}

function metadata(model) {
  const path = model.id
  for (const field of ['name', 'description']) translated(model[field], path + ' · ' + field)
  for (const field of ['markdown', 'spec']) if (field in model) translated(model[field], path + ' · ' + field)
  if ('capabilities' in model) identifiers(model.capabilities, path + ' · capabilities')
  if ('implementation' in model) {
    const { kind, entry } = model.implementation
    check(['layout', 'registry'].includes(kind) && text(entry), path + ' · implementation')
  }
  if ('provenance' in model)
    check(text(model.provenance.source) && text(model.provenance.license), path + ' · provenance')
  for (const field of ['examples', 'tests']) if (field in model) {
    const files = model[field]
    check(Array.isArray(files) && files.length && files.every(text) && new Set(files).size === files.length, path + ' · ' + field)
  }
  if ('extensions' in model) {
    identifiers(model.extensions.map(e => e.id), path + ' · extensions')
    for (const extension of model.extensions) translated(extension.label, path + ' · ' + extension.id)
  }
}

export function validateCatalog(models) {
  check(record(models) && Object.keys(models).length, 'catalog')
  const modelIds = new Set(), panelIds = new Set(), points = new Set()
  for (const [code, model] of Object.entries(models)) {
    check(id(code) && record(model) && model.schemaVersion === 1 && id(model.id), code)
    add(modelIds, model.id, code)
    metadata(model)
    check(Array.isArray(model.ports) && Array.isArray(model.panels) && model.panels.length, code)
    const ports = new Map()
    for (const port of model.ports) {
      check(id(port.ref) && !ports.has(port.ref) && ['in', 'out'].includes(port.dir), code + ' · port ' + port.ref)
      translated(port.label, code + ' · port ' + port.ref)
      ports.set(port.ref, port.dir)
    }
    const refs = new Set()
    for (const panel of model.panels) {
      check(id(panel.id), code + ' · panel')
      add(panelIds, panel.id, code)
      for (const ref of validatePanel(model, panel, ports, points)) refs.add(ref)
    }
    for (const ref of ports.keys()) check(refs.has(ref), code + ' · unused port ' + ref)
    // An extension may apply only to certain faces, e.g. B-MULT's second bank.
    for (const extension of model.extensions ?? []) if ('requires' in extension)
      check(refs.has(extension.requires), code + ' · ' + extension.id + ' · unknown required ref ' + extension.requires)
    if (model.routing && model.panels.every(p => p.routing))
      routing(model.routing, refs, code + ' · routing')
  }
  return models
}
