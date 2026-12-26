import { models, freeze } from './models.mjs'
import { playable, variants } from './variants.mjs'

export const limits = freeze({
  bytes: 32 * 1024, jsonDepth: 32, modules: 32, cables: 64, bindings: 32, undo: 32,
  idLength: 48, coordinate: 16384, minZoom: 0.125, maxZoom: 8,
})

function requireValue(ok, message) {
  if (!ok) throw new TypeError(message)
}

function dataField(value, key) {
  const descriptor = Object.getOwnPropertyDescriptor(value, key)
  return descriptor?.enumerable && Object.hasOwn(descriptor, 'value')
}

function fields(value, required, optional = []) {
  requireValue(value && Object.getPrototypeOf(value) === Object.prototype, 'Expected a record')
  const keys = Reflect.ownKeys(value)
  requireValue(required.every(key => Object.hasOwn(value, key)) &&
    keys.every(key => (required.includes(key) || optional.includes(key)) && dataField(value, key)),
    'Missing or unexpected field')
}

function list(value, maximum) {
  requireValue(Array.isArray(value) && Object.getPrototypeOf(value) === Array.prototype &&
    value.length <= maximum && Reflect.ownKeys(value).length === value.length + 1, 'Invalid or oversized list')
  for (let i = 0; i < value.length; i++) requireValue(dataField(value, i), 'Invalid list entry')
}

function number(value, min, max, name) {
  requireValue(Number.isFinite(value) && value >= min && value <= max, 'Out of range: ' + name)
}

function identifier(id) {
  requireValue(typeof id === 'string' && id.length <= limits.idLength && /^[a-z][a-z0-9-]*$/.test(id),
    'Invalid identifier')
}

function parameters(params, model) {
  fields(params, Object.keys(model.params))
  for (const [key, spec] of Object.entries(model.params)) {
    number(params[key], spec.min, spec.max, key)
  }
}

// Frozen legacy profile. Slot identity, wave selection and route do not depend
// on module order, part labels, the current lesson or host indices.
const slots = { source: 'tzdm-osc', motion: 'tzdm-ar', tone: 'tzdm-fold' }
const routes = ['tone.fold-cv', 'tone.bias-cv']
const waveSources = ['source.sin', 'source.tri', 'source.saw', 'source.pul']

export function readStudy(patch) {
  fields(patch, ['format', 'version', 'profile', 'modules', 'cables', 'monitor'])
  requireValue(patch.format === 'tzdm.patch' && patch.version === 1 &&
    patch.profile === 'fold-study.1' && patch.monitor === 'tone.out', 'Unsupported study')
  list(patch.modules, 3)
  list(patch.cables, 2)
  const remaining = new Set(Object.keys(slots))
  const settings = { route: 0 }
  for (const module of patch.modules) {
    fields(module, ['id', 'model', 'revision', 'params'])
    requireValue(remaining.delete(module.id) && module.model === slots[module.id] &&
      module.revision === 1, 'Unknown or duplicate study instance')
    parameters(module.params, models[module.model])
    Object.assign(settings, module.params)
  }
  requireValue(remaining.size === 0, 'Missing study instance')
  for (const cable of patch.cables) {
    fields(cable, ['from', 'to'])
    if (cable.to === 'tone.in' && waveSources.includes(cable.from) && !settings.wave) {
      settings.wave = cable.from.slice('source.'.length)
    } else {
      const route = routes.indexOf(cable.to) + 1
      requireValue(cable.from === 'motion.env' && route && !settings.route, 'Invalid study cable')
      settings.route = route
    }
  }
  requireValue(settings.wave, 'Missing study audio cable')
  return settings
}

function legacyDescriptor(name) {
  requireValue(typeof name === 'string' && Object.hasOwn(playable, name), 'Unsupported model')
  return { model: models[name], variant: variants[playable[name]] }
}

function instance(id, { model, variant }) {
  identifier(id)
  return {
    id, model: variant.model, revision: model.revision, dspRevision: model.dspRevision,
    variant: variant.id, variantRevision: variant.revision,
    fixed: { ...model.fixed },
    params: Object.fromEntries(Object.entries(model.params).map(([key, p]) => [key, p.default])),
  }
}

function instances(modules, lookup) {
  list(modules, limits.modules)
  const byId = new Map()
  for (const m of modules) {
    fields(m, ['id', 'model', 'revision', 'dspRevision', 'variant', 'variantRevision', 'fixed', 'params'])
    identifier(m.id)
    const { model, variant } = lookup(m.model, m.revision)
    requireValue(!byId.has(m.id), 'Duplicate instance')
    requireValue(m.revision === model.revision && m.dspRevision === model.dspRevision &&
      m.variant === variant.id && m.variantRevision === variant.revision &&
      variant.modelRevision === m.revision && variant.playable, 'Unsupported revision or variant')
    parameters(m.params, model)
    fields(m.fixed, Object.keys(model.fixed))
    for (const [key, value] of Object.entries(model.fixed)) {
      requireValue(m.fixed[key] === value, 'Unsupported fixed mode: ' + key)
    }
    byId.set(m.id, model)
  }
  return byId
}

function endpoint(byId, address, direction) {
  requireValue(typeof address === 'string' && address.length <= 2 * limits.idLength + 1, 'Invalid endpoint')
  const [id, key, extra] = address.split('.')
  const model = byId.get(id)
  requireValue(model && key && extra === undefined, 'Unknown instance or endpoint')
  if (direction === 'param') {
    requireValue(Object.hasOwn(model.params, key), 'Unknown parameter')
  } else {
    requireValue(Object.hasOwn(model.ports, key) && model.ports[key].direction === direction,
      'Unknown, inactive or reversed port')
  }
}

function checkView(view, byId) {
  fields(view, ['panX', 'panY', 'zoom', 'positions'])
  const coordinate = value => number(value, -limits.coordinate, limits.coordinate, 'coordinate')
  coordinate(view.panX)
  coordinate(view.panY)
  number(view.zoom, limits.minZoom, limits.maxZoom, 'zoom')
  list(view.positions, byId.size)
  const seen = new Set()
  for (const position of view.positions) {
    fields(position, ['id', 'x', 'y'])
    requireValue(byId.has(position.id) && !seen.has(position.id), 'Invalid view instance')
    seen.add(position.id)
    coordinate(position.x)
    coordinate(position.y)
  }
}

// Opaque macro/device IDs carry no credentials, code, URLs or host indices.
function checkBindings(bindings, byId) {
  list(bindings, limits.bindings)
  const ids = new Set()
  const targets = new Set()
  for (const binding of bindings) {
    fields(binding, ['id', 'kind', 'target'])
    identifier(binding.id)
    requireValue(['macro', 'device'].includes(binding.kind), 'Unknown binding kind')
    endpoint(byId, binding.target, 'param')
    requireValue(!ids.has(binding.id) && !targets.has(binding.target), 'Duplicate binding or writer')
    ids.add(binding.id)
    targets.add(binding.target)
  }
}

function checkRack(rack, lookupV2, sources) {
  fields(rack, ['format', 'version', 'sound'], ['view', 'bindings'])
  const v2 = rack.version === 2 && lookupV2 !== undefined
  requireValue(rack.format === 'tzdm.rack' && (rack.version === 1 || v2), 'Unsupported rack')
  const sound = rack.sound
  fields(sound, ['modules', 'cables', 'monitor'])
  const byId = instances(sound.modules, v2 ? lookupV2 : legacyDescriptor)
  list(sound.cables, limits.cables)
  const driven = new Set()
  for (const cable of sound.cables) {
    fields(cable, ['from', 'to'])
    // External sources are cable origins only. Never coerce a JSON value into a key.
    if (!(v2 && typeof cable.from === 'string' && Object.hasOwn(sources, cable.from)))
      endpoint(byId, cable.from, 'out')
    endpoint(byId, cable.to, 'in')
    requireValue(!driven.has(cable.to), 'Multiple writers')
    driven.add(cable.to)
  }
  if (sound.monitor !== null) endpoint(byId, sound.monitor, 'out')
  if (Object.hasOwn(rack, 'view')) checkView(rack.view, byId)
  if (Object.hasOwn(rack, 'bindings')) checkBindings(rack.bindings, byId)
  return rack
}

export function migrateStudy(patch) {
  const settings = readStudy(patch)
  const modules = Object.entries(slots).map(([id, model]) => {
    const m = createInstance(id, model)
    // A future model must add an explicit conversion before this can change.
    requireValue(m.revision === 1 && m.dspRevision === 1 && m.variantRevision === 1, 'Migration required')
    for (const key of Object.keys(m.params)) m.params[key] = settings[key]
    return m
  })
  const cables = [{ from: 'source.' + settings.wave, to: 'tone.in' }]
  if (settings.route) cables.push({ from: 'motion.env', to: routes[settings.route - 1] })
  return validateRack({
    format: 'tzdm.rack', version: 1, sound: { modules, cables, monitor: 'tone.out' },
  })
}

export function toStudy(rack) {
  validateRack(rack)
  requireValue(!Object.hasOwn(rack, 'view') && !Object.hasOwn(rack, 'bindings'), 'Cannot discard rack data')
  const { modules, cables, monitor } = rack.sound
  const patch = {
    format: 'tzdm.patch', version: 1, profile: 'fold-study.1',
    modules: modules.map(({ id, model, revision, params }) => ({ id, model, revision, params: { ...params } })),
    cables: cables.map(cable => ({ ...cable })), monitor,
  }
  readStudy(patch)
  requireValue(modules.every(m => m.dspRevision === 1 && m.variantRevision === 1), 'Lossy downgrade')
  return patch
}

function checkSize(text) {
  requireValue(typeof text === 'string' && text.length <= limits.bytes &&
    new TextEncoder().encode(text).byteLength <= limits.bytes, 'Expected at most 32 KiB of UTF-8 JSON')
}

// JSON.parse (including a reviver) only exposes the last value of each key.
// Check raw member names first. Leave the full JSON grammar to the native parser.
function checkMemberNames(text) {
  const stack = []
  for (let i = 0; i < text.length; i++) {
    const c = text[i]
    if (c === '{' || c === '[') {
      requireValue(stack.length < limits.jsonDepth, 'JSON nesting limit exceeded')
      stack.push(c === '{' ? new Set() : null)
    } else if (c === '}' || c === ']') {
      stack.pop()
    } else if (c === '"') {
      const start = i
      while (++i < text.length && text[i] !== '"') {
        if (text[i] === '\\') i++ // skip the escaped character, including a quote or backslash
      }
      const names = stack.at(-1)
      if (!names) continue
      let next = i + 1
      while (next < text.length && /[ \t\r\n]/.test(text[next])) next++
      if (text[next] !== ':') continue
      const name = JSON.parse(text.slice(start, i + 1))
      requireValue(!names.has(name), 'Duplicate JSON member')
      names.add(name)
    }
  }
}

// The existing web host and ABI 1 compiler import only the unextended API below.
// Opting into a successor must never change how a v1 file is read or migrated.
export function rackContract(lookupV2, sources) {
  function createInstance(id, name, revision) {
    return instance(id, (lookupV2 ?? legacyDescriptor)(name, revision))
  }

  function validateRack(rack) {
    return checkRack(rack, lookupV2, sources)
  }

  function openPatch(text) {
    checkSize(text)
    checkMemberNames(text)
    const patch = JSON.parse(text)
    return patch?.format === 'tzdm.patch' ? migrateStudy(patch) : validateRack(patch)
  }

  function saveRack(rack) {
    const text = JSON.stringify(validateRack(rack))
    checkSize(text)
    return text
  }

  // Prepare a complete replacement before changing either active data or history.
  function importState(previous, text) {
    const active = freeze(openPatch(text))
    const undo = previous ? [...previous.undo.slice(1 - limits.undo), previous.active] : []
    return Object.freeze({ active, undo: Object.freeze(undo) })
  }

  return { createInstance, validateRack, openPatch, saveRack, importState }
}

export const { createInstance, validateRack, openPatch, saveRack, importState } = rackContract()
