import { freeze } from '../models.mjs'
import { registry } from '../registry-v2.mjs'
import { descriptor } from '../rack-v3.mjs'
import { canonical, check, fields, identifier, range } from '../v3/wire.mjs'

// The original eight options have a unique, explicit upgrade path. Never
// infer a replacement by looking for the newest option in a supplied set.
export const defaults = freeze(descriptor.registry.map(entry => ({
  ...entry, faceRevision: registry.find(r => r.code === entry.code).variant.panel.revision,
  registryRevision: 2, planRevision: 2,
})))

function pins({ model, variant, faceRevision, registryRevision, planRevision }) {
  return {
    model: variant.model, revision: model.revision, dspRevision: model.dspRevision,
    variant: variant.id, variantRevision: variant.revision,
    faceRevision, registryRevision, planRevision,
  }
}

const keys = Object.keys(pins(defaults[0]))
const reserved = new Map(defaults.map(entry => [JSON.stringify(pins(entry)), entry]))

export function upgrade(m) {
  const entry = defaults.find(({ model, variant }) =>
    m.model === variant.model && m.revision === model.revision)
  return { ...m, ...pins(entry) }
}

// The caller supplies reviewed descriptors, never a registry from a file.
// Check joins and preserve sparse slots. A hole is not an address.
export function index(entries) {
  check(Array.isArray(entries), 'TUPLE', '/descriptors')
  const options = new Map()
  const params = new Set()
  for (const [i, entry] of structuredClone(entries).entries()) {
    const path = '/descriptors/' + i
    check(entry?.model?.ports && entry.model.params && entry.model.fixed && entry.variant && entry.slots, 'TUPLE', path)
    const { model, variant, slots } = entry
    const tuple = pins(entry)
    for (const [key, value] of Object.entries(tuple)) {
      if (key === 'model' || key === 'variant') identifier(value, path + '/' + key)
      else range(value, 1, Number.MAX_SAFE_INTEGER, path + '/' + key, true)
    }
    check(variant.modelRevision === model.revision && [1, 3].includes(variant.units), 'TUPLE', path)
    range(variant.hp, 1, 512, path + '/variant/hp', true)
    for (const [kind, direction] of [['params', null], ['inputs', 'in'], ['outputs', 'out']]) {
      const ids = new Set(direction ? Object.keys(model.ports).filter(k => model.ports[k].direction === direction)
        : Object.keys(model.params))
      const at = path + '/slots/' + kind
      check(Array.isArray(slots[kind]), 'TUPLE', at)
      for (const [j, key] of slots[kind].entries()) {
        if (key === null) continue
        identifier(key, at + '/' + j)
        check(ids.delete(key), 'TUPLE', at + '/' + j)
        if (!direction) params.add(key)
      }
      check(!ids.size, 'TUPLE', at)
    }
    check(Object.values(model.ports).every(port => ['in', 'out'].includes(port.direction)), 'TUPLE', path)
    const key = JSON.stringify(tuple)
    check(!options.has(key), 'DUPLICATE', path)
    const frozen = reserved.get(key)
    if (frozen) {
      check(canonical(slots) === canonical(frozen.slots) &&
        canonical(model) === canonical(frozen.model) && canonical(variant) === canonical(frozen.variant), 'TUPLE', path)
    }
    options.set(key, entry)
  }
  function resolve(m, path) {
    fields(m, path, ['id', ...keys, 'fixed', 'params'])
    identifier(m.id, path + '/id')
    const tuple = {}
    for (const k of keys) {
      check(typeof m[k] === (k === 'model' || k === 'variant' ? 'string' : 'number'), 'TUPLE', path)
      tuple[k] = m[k]
    }
    const entry = options.get(JSON.stringify(tuple))
    check(entry, 'TUPLE', path)
    const { fixed, params } = entry.model
    fields(m.fixed, path + '/fixed', Object.keys(fixed))
    for (const [key, value] of Object.entries(fixed)) {
      check(m.fixed[key] === value, 'TUPLE', path + '/fixed/' + key)
    }
    fields(m.params, path + '/params', Object.keys(params))
    for (const [key, spec] of Object.entries(params)) {
      const at = path + '/params/' + key
      range(m.params[key], spec.min, spec.max, at, spec.integer === true)
      if (spec.values) check(spec.values.includes(m.params[key]), 'RANGE', at)
    }
    return entry
  }
  return { params, resolve }
}
