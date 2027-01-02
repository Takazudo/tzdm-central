import { freeze } from '../models.mjs'
import { sources as strip, outputStride } from '../rack-v2.mjs'
import { registry as tuples } from '../registry-v3.mjs'
import { canonical, check, fields, identifier, limits, list, range } from './wire.mjs'
import { validateLayout } from './layout.mjs'

// Project only active electrical capabilities, pins, size and sparse slots.
// Keep the old fanOut flags and panel geometry out of this portable contract.
function sockets(ports) {
  return Object.fromEntries(Object.entries(ports).map(([id, spec]) =>
    [id, spec.direction === 'in' ? spec : { ...spec, direction: 'out', fanOut: false }]))
}
export const descriptor = freeze({
  format: 'tzdm.rack', version: 3, limits, outputStride, sources: sockets(strip),
  testId: '@test', monitorId: '@monitor',
  registry: tuples.map(({ code, model, variant, slots }) => {
    const { id, revision, model: name, modelRevision, units, hp } = variant
    return {
      code, slots, variant: { id, revision, model: name, modelRevision, units, hp },
      model: { ...model, ports: sockets(model.ports) },
    }
  }),
})

function instancesOf(modules) {
  list(modules, '/sound/modules', limits.modules)
  const instances = new Map()
  for (const [i, m] of modules.entries()) {
    const path = '/sound/modules/' + i
    fields(m, path, ['id', 'model', 'revision', 'dspRevision', 'variant', 'variantRevision', 'fixed', 'params'])
    identifier(m.id, path + '/id')
    check(!instances.has(m.id), 'DUPLICATE', path + '/id')
    const entry = descriptor.registry.find(({ model, variant }) =>
      variant.model === m.model && model.revision === m.revision &&
      model.dspRevision === m.dspRevision && variant.id === m.variant && variant.revision === m.variantRevision)
    check(entry, 'TUPLE', path)
    const { fixed, params } = entry.model
    fields(m.fixed, path + '/fixed', Object.keys(fixed))
    for (const [id, value] of Object.entries(fixed)) {
      check(m.fixed[id] === value, 'TUPLE', path + '/fixed/' + id)
    }
    fields(m.params, path + '/params', Object.keys(params))
    for (const [id, spec] of Object.entries(params)) {
      range(m.params[id], spec.min, spec.max, path + '/params/' + id, spec.type === 'choice')
    }
    instances.set(m.id, entry)
  }
  return instances
}

function address(value, path, code) {
  check(typeof value === 'string' && value.length <= 2 * limits.idLength + 1, code, path)
  const pair = value.split('.')
  check(pair.length === 2, code, path)
  return pair
}

export function socket(instances, value, path, stripAllowed = true) {
  const [id, key] = address(value, path, 'PORT')
  if (stripAllowed && Object.hasOwn(descriptor.sources, value)) return descriptor.sources[value]
  const ports = instances.get(id)?.model.ports
  check(ports && Object.hasOwn(ports, key), 'PORT', path)
  return ports[key]
}

function wiring(sound, instances) {
  list(sound.cables, '/sound/cables', limits.cables)
  const ids = new Set(instances.keys())
  const used = new Set()
  for (const [i, cable] of sound.cables.entries()) {
    const path = '/sound/cables/' + i
    fields(cable, path, ['id', 'from', 'to'])
    identifier(cable.id, path + '/id')
    check(!ids.has(cable.id), 'DUPLICATE', path + '/id')
    ids.add(cable.id)
    for (const end of ['from', 'to']) {
      const key = cable[end]
      const origin = end === 'from'
      const at = path + '/' + end
      check(socket(instances, key, at).direction === (origin ? 'out' : 'in'), 'DIRECTION', at)
      check(!used.has(key), origin ? 'OCCUPIED_OUT' : 'OCCUPIED_IN', at)
      used.add(key)
    }
  }
  const path = '/sound/monitor'
  if (sound.monitor !== null) {
    check(socket(instances, sound.monitor, path, false).direction === 'out', 'DIRECTION', path)
  }
  return ids
}

function bindingsOf(bindings, instances, ids) {
  fields(bindings, '/bindings', ['legacy', 'macros'])
  list(bindings.legacy, '/bindings/legacy', limits.bindings)
  list(bindings.macros, '/bindings/macros', limits.macros)
  const targets = new Set()
  function target(binding, path, keys) {
    const orphan = binding && Object.hasOwn(binding, 'orphan')
    fields(binding, path, orphan ? [...keys, 'target', 'orphan'] : [...keys, 'target'])
    const key = orphan ? binding.orphan : binding.target
    const [id, param] = address(key, path, 'BINDING')
    if (orphan) {
      identifier(id, path + '/orphan')
      check(binding.target === null && !ids.has(id) &&
        descriptor.registry.some(entry => Object.hasOwn(entry.model.params, param)), 'BINDING', path)
    } else {
      const params = instances.get(id)?.model.params
      check(params && Object.hasOwn(params, param), 'BINDING', path + '/target')
    }
    check(!targets.has(key), 'BINDING', path)
    targets.add(key)
  }
  const opaque = new Set()
  for (const [i, binding] of bindings.legacy.entries()) {
    const path = '/bindings/legacy/' + i
    target(binding, path, ['id', 'kind'])
    identifier(binding.id, path + '/id')
    check(!opaque.has(binding.id) && ['macro', 'device'].includes(binding.kind), 'BINDING', path)
    opaque.add(binding.id)
  }
  const slots = new Set()
  for (const [i, binding] of bindings.macros.entries()) {
    const path = '/bindings/macros/' + i
    target(binding, path, ['slot'])
    range(binding.slot, 1, limits.macros, path + '/slot', true)
    check(!slots.has(binding.slot), 'BINDING', path + '/slot')
    slots.add(binding.slot)
  }
}

// One validation path for raw imports, in-memory edits and exports. Validate
// before cloning or stringifying, so getters, sparse arrays and NaN cannot hide.
export function inspect(rack) {
  fields(rack, '', ['format', 'version', 'sound', 'layout', 'bindings'])
  check(rack.format === descriptor.format && rack.version === descriptor.version, 'VERSION')
  fields(rack.sound, '/sound', ['modules', 'cables', 'monitor'])
  const instances = instancesOf(rack.sound.modules)
  const ids = wiring(rack.sound, instances)
  validateLayout(rack.layout, instances)
  bindingsOf(rack.bindings, instances, ids)
  // Only ASCII identifiers, fixed values and schema keys survive validation.
  const text = canonical(rack)
  check(text.length <= limits.bytes, 'SIZE')
  return { instances, text }
}

export function validateRack(rack) {
  inspect(rack)
  return rack
}

export function saveRack(rack) {
  return inspect(rack).text
}

export function encodeRack(rack) {
  return new TextEncoder().encode(saveRack(rack))
}

export function snapshot(rack) {
  return freeze(JSON.parse(saveRack(rack)))
}
