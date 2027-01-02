// Node build input. Only data files are discovered, never executable plugins.
import assert from 'node:assert/strict'
import { lstatSync, readdirSync, readFileSync } from 'node:fs'
import { validateCatalog } from './authoring.mjs'
import { freeze } from './models.mjs'
import { registry } from './registry-v3.mjs'
import { parse } from './v3/wire.mjs'

const source = new URL('./modules/', import.meta.url)
const drawings = new URL('../../doc/src/components/panels.json', import.meta.url)
const read = file => parse(new TextDecoder('utf-8', { fatal: true }).decode(readFileSync(file)))

function physicalPanel(panel, model, layouts) {
  const drawing = layouts.get(panel.id)
  assert(drawing && drawing.module === model.id, 'Unknown panel drawing ' + panel.id)
  for (const field of ['u', 'hp', 'layout']) assert(!Object.hasOwn(panel, field), 'Duplicate geometry ' + panel.id)
  const { id, module, units, hp, w, h, screws, parts } = drawing
  Object.assign(panel, { u: units, hp, layout: { id, module, units, hp, w, h, screws, parts } })
}

// Join the current revision for authoring. Saved documents still use all five
// tuple fields through the editor and the separately checked panel manifest.
export function latestBinding(model, panel) {
  if (model.implementation.kind !== 'registry') return
  return registry.filter(t => t.variant.model === model.id && t.variant.id === panel.id)
    .sort((a, b) => b.model.revision - a.model.revision)[0]
}

function bind(model) {
  const { kind, entry } = model.implementation
  assert.equal(entry, kind === 'registry' ? '@tzdm/contracts/registry-v3' : '@tzdm/editor/session')
  let bound = false
  for (const panel of model.panels) {
    const tuple = latestBinding(model, panel)
    if (!tuple) continue
    bound = true
    assert.equal(panel.geometry, 'panel')
    for (const [key, part] of Object.entries(tuple.variant.panel.bindings)) {
      assert(!panel.disabled?.includes(part.ref), 'Disabled live binding ' + panel.id + '/' + part.ref)
      const port = tuple.model.ports[key]
      const refs = port ? panel.ports : panel.controls
      if (!refs.includes(part.ref)) refs.push(part.ref)
      if (!port) continue
      const external = model.ports.find(p => p.ref === part.ref)
      if (external) assert.equal(external.dir, port.direction, panel.id + '/' + part.ref)
      else model.ports.push({ ref: part.ref, dir: port.direction, label: { en: part.name } })
    }
  }
  assert.equal(bound, kind === 'registry', 'Missing registry binding for ' + model.id)
  assert.equal(bound, model.capabilities.includes('audio'), 'Inconsistent audio capability ' + model.id)
}

export function discoverCatalog(directory = source, geometry = read(drawings)) {
  const layouts = new Map(geometry.map(p => [p.id, p]))
  assert.equal(layouts.size, geometry.length, 'Duplicate drawing')
  const codes = new Set()
  const entries = readdirSync(directory, { withFileTypes: true }).map(dir => {
    assert(dir.isDirectory() && /^[a-z][a-z0-9-]*$/.test(dir.name), 'Expected a module directory')
    const file = new URL(dir.name + '/module.json', directory)
    assert(lstatSync(file).isFile(), 'Expected a regular module.json')
    const { code, order, model } = read(file)
    assert.equal(dir.name, model.id, 'Directory must match stable ID')
    assert(typeof code === 'string' && !codes.has(code), 'Duplicate or missing module code')
    codes.add(code)
    assert(Number.isSafeInteger(order) && order >= 0, 'Invalid display order')
    for (const field of ['spec', 'markdown', 'provenance', 'implementation', 'examples', 'tests', 'capabilities'])
      assert(Object.hasOwn(model, field), model.id + ' missing ' + field)
    for (const panel of model.panels) {
      if (panel.geometry === 'panel') physicalPanel(panel, model, layouts)
      else assert(!Object.hasOwn(panel, 'geometry') && !layouts.has(panel.id), 'Invalid panel geometry ' + panel.id)
    }
    bind(model)
    return { order, code, model }
  })
  entries.sort((a, b) => a.order - b.order || (a.code < b.code ? -1 : 1))
  return freeze(validateCatalog(Object.fromEntries(entries.map(({ code, model }) => [code, model]))))
}

export const models = discoverCatalog()
