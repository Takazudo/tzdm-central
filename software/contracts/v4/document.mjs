import { freeze } from '../models.mjs'
import { descriptor } from '../rack-v3.mjs'
import { validateLayout } from '../v3/layout.mjs'
import { canonical, check, fields, identifier, list, range } from '../v3/wire.mjs'
import { encoded, label, limits } from './wire.mjs'

function pair(key, path, code) {
  check(typeof key === 'string' && key.length <= 2 * limits.idLength + 1, code, path)
  const parts = key.split('.')
  check(parts.length === 2, code, path)
  return parts
}

function claim(ids, id, path) {
  identifier(id, path)
  check(!ids.has(id), 'DUPLICATE', path)
  ids.add(id)
}

function wiring(sound, instances, ids, preset) {
  const used = new Set()
  function socket(value, path, direction, tap = false) {
    const [id, key] = pair(value, path, 'PORT')
    const ports = instances.get(id)?.model.ports
    const port = !preset && !tap && Object.hasOwn(descriptor.sources, value) ? descriptor.sources[value]
      : ports && Object.hasOwn(ports, key) && ports[key]
    check(port, 'PORT', path)
    check(port.direction === direction, 'DIRECTION', path)
    if (tap) return
    check(!used.has(value), direction === 'in' ? 'OCCUPIED_IN' : 'OCCUPIED_OUT', path)
    used.add(value)
  }
  list(sound.cables, '/sound/cables', limits.cables)
  for (const [i, c] of sound.cables.entries()) {
    const at = '/sound/cables/' + i
    fields(c, at, ['id', 'from', 'to'])
    claim(ids, c.id, at + '/id')
    socket(c.from, at + '/from', 'out')
    socket(c.to, at + '/to', 'in')
  }
  if (!preset && sound.monitor !== null) socket(sound.monitor, '/sound/monitor', 'out', true)
  return socket
}

function membership(members, path, ungrouped) {
  list(members, path, limits.modules)
  check(members.length, 'RANGE', path)
  for (const [i, id] of members.entries()) {
    check(ungrouped.delete(id), 'PLACEMENT', path + '/' + i)
  }
}

const neutral = { panX: 0, panY: 0, zoom: 1 }

function groupPreset(doc, instances, socket) {
  label(doc.name, '/name')
  const remaining = new Set(instances.keys())
  membership(doc.members, '/members', remaining)
  check(!remaining.size, 'PLACEMENT', '/members')
  fields(doc.layout, '/layout', ['rack', 'diagram'])
  validateLayout({ ...doc.layout, cameras: { rack: neutral, diagram: neutral } }, instances)
  list(doc.boundaries, '/boundaries', limits.boundaries)
  for (const [i, edge] of doc.boundaries.entries()) {
    const at = '/boundaries/' + i
    fields(edge, at, ['socket', 'direction', 'alias'])
    label(edge.alias, at + '/alias')
    socket(edge.socket, at + '/socket', edge.direction)
  }
}

function groups(doc, instances, ids) {
  validateLayout(doc.layout, instances)
  const ungrouped = new Set(instances.keys())
  list(doc.groups, '/groups', limits.groups)
  for (const [i, group] of doc.groups.entries()) {
    const at = '/groups/' + i
    fields(group, at, ['id', 'name', 'members'])
    claim(ids, group.id, at + '/id')
    label(group.name, at + '/name')
    membership(group.members, at + '/members', ungrouped)
  }
}

function mappings(doc, instances, ids, params, preset) {
  const targets = new Set()
  function target(b, path, keys) {
    const orphan = !preset && b && Object.hasOwn(b, 'orphan')
    fields(b, path, orphan ? [...keys, 'target', 'orphan'] : [...keys, 'target'])
    const key = orphan ? b.orphan : b.target
    const at = path + (orphan ? '/orphan' : '/target')
    const [id, param] = pair(key, at, 'BINDING')
    if (orphan) {
      identifier(id, at)
      check(b.target === null && !ids.has(id) && params.has(param), 'BINDING', at)
    } else {
      const controls = instances.get(id)?.model.params
      check(controls && Object.hasOwn(controls, param), 'BINDING', at)
    }
    check(!targets.has(key), 'BINDING', at)
    targets.add(key)
  }
  if (!preset) {
    fields(doc.bindings, '/bindings', ['legacy', 'macros'])
    const { legacy, macros } = doc.bindings
    list(legacy, '/bindings/legacy', limits.bindings)
    list(macros, '/bindings/macros', limits.macros)
    const opaque = new Set()
    for (const [i, b] of legacy.entries()) {
      const at = '/bindings/legacy/' + i
      target(b, at, ['id', 'kind'])
      identifier(b.id, at + '/id')
      check(!opaque.has(b.id) && ['macro', 'device'].includes(b.kind), 'BINDING', at)
      opaque.add(b.id)
    }
    const slots = new Set()
    for (const [i, b] of macros.entries()) {
      const at = '/bindings/macros/' + i
      target(b, at, ['slot'])
      range(b.slot, 1, limits.macros, at + '/slot', true)
      check(!slots.has(b.slot), 'BINDING', at + '/slot')
      slots.add(b.slot)
    }
  }
  if (preset && !Object.hasOwn(doc, 'midi')) return
  list(doc.midi, '/midi', limits.midi)
  for (const [i, m] of doc.midi.entries()) {
    const at = '/midi/' + i
    target(m, at, ['lane', 'channel', 'source', 'number', 'curve', 'scale', 'polarity', 'clock'])
    range(m.lane, 1, 16, at + '/lane', true)
    check(['pitch', 'gate', 'velocity', 'cc', 'note', 'clock', 'transport'].includes(m.source),
      'BINDING', at + '/source')
    const global = m.source === 'clock' || m.source === 'transport'
    if (global) check(m.channel === null, 'BINDING', at + '/channel')
    else range(m.channel, 1, 16, at + '/channel', true)
    if (m.source === 'cc' || m.source === 'note') range(m.number, 0, 127, at + '/number', true)
    else check(m.number === null, 'BINDING', at + '/number')
    check(m.clock === (global ? 'follow' : 'ignore'), 'BINDING', at + '/clock')
    check(['linear', 'exponential', 'logarithmic'].includes(m.curve), 'BINDING', at + '/curve')
    range(m.scale, 0, 1, at + '/scale')
    check(['unipolar', 'bipolar'].includes(m.polarity), 'BINDING', at + '/polarity')
  }
}

export function inspect(doc, registry, expected) {
  const format = Object.getOwnPropertyDescriptor(doc ?? {}, 'format')?.value
  const preset = format === 'tzdm.group-preset'
  check((preset || format === 'tzdm.rack') && (!expected || expected === format), 'VERSION')
  const keys = preset ? ['name', 'members', 'boundaries'] : ['groups', 'bindings']
  if (!preset || Object.hasOwn(doc, 'midi')) keys.push('midi')
  fields(doc, '', ['format', 'version', 'sound', 'layout', ...keys])
  check(doc.version === (preset ? 1 : 4), 'VERSION', '/version')
  fields(doc.sound, '/sound', preset ? ['modules', 'cables'] : ['modules', 'cables', 'monitor'])
  list(doc.sound.modules, '/sound/modules', limits.modules)
  const instances = new Map()
  const ids = new Set()
  for (const [i, m] of doc.sound.modules.entries()) {
    const at = '/sound/modules/' + i
    const entry = registry.resolve(m, at)
    claim(ids, m.id, at + '/id')
    instances.set(m.id, entry)
  }
  const socket = wiring(doc.sound, instances, ids, preset)
  if (preset) groupPreset(doc, instances, socket)
  else groups(doc, instances, ids)
  mappings(doc, instances, ids, registry.params, preset)
  const text = canonical(doc)
  return { text, bytes: encoded(text), instances }
}

export function snapshot(doc, registry, expected) {
  return freeze(JSON.parse(inspect(doc, registry, expected).text))
}
