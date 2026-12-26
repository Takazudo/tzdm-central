import { check, fields, limits, list } from './wire.mjs'
import { inspect, snapshot, socket, validateRack } from './document.mjs'

// Callers supply still-reachable undo/redo racks. This module owns no history.
export function reserve(ids, prefix) {
  let index = 1
  while (ids.has(prefix + index)) index++
  const id = prefix + index
  ids.add(id)
  return id
}

function freshId(rack, history, prefix) {
  const ids = new Set()
  list(history, '/history', 2 * limits.undo)
  for (const state of [rack, ...history]) {
    if (state !== rack) validateRack(state)
    for (const item of [...state.sound.modules, ...state.sound.cables]) ids.add(item.id)
    for (const binding of [...state.bindings.macros, ...state.bindings.legacy]) {
      if (binding.orphan) ids.add(binding.orphan.split('.')[0])
    }
  }
  return reserve(ids, prefix)
}

export function connect(rack, start, end, history = []) {
  const { instances } = inspect(rack)
  const first = socket(instances, start, '/start').direction
  check(first !== socket(instances, end, '/end').direction, 'DIRECTION', '/end')
  const [from, to] = first === 'out' ? [start, end] : [end, start]
  const id = freshId(rack, history, 'cable-')
  const next = structuredClone(rack)
  next.sound.cables.push({ id, from, to })
  return snapshot(next)
}

function cableEdit(rack, id, oldEnd, edit) {
  const next = structuredClone(validateRack(rack))
  const cables = next.sound.cables
  const index = cables.findIndex(c => c.id === id)
  check(index >= 0, 'STALE', '/id')
  const key = ['from', 'to'].find(k => cables[index][k] === oldEnd)
  check(key, 'STALE', '/oldEnd')
  if (edit(cables, index, key) === false) return rack
  return snapshot(next)
}

export function movePlug(rack, id, oldEnd, newEnd) {
  return cableEdit(rack, id, oldEnd, (cables, i, key) => {
    if (oldEnd === newEnd) return false
    cables[i][key] = newEnd
  })
}

export function unplug(rack, id, oldEnd) {
  return cableEdit(rack, id, oldEnd, (cables, i) => { cables.splice(i, 1) })
}

// Connection presence selects the normal, even if the actual signal is 0 V.
export function inputConnection(rack, input) {
  const { instances } = inspect(rack)
  const port = socket(instances, input, '/input')
  check(port.direction === 'in', 'DIRECTION', '/input')
  const cable = rack.sound.cables.find(c => c.to === input)
  if (cable) return { connected: true, from: cable.from }
  if (port.normalFrom) {
    const normal = input.split('.')[0] + '.' + port.normalFrom
    return { connected: false, normal, from: rack.sound.cables.find(c => c.to === normal)?.from ?? null }
  }
  return { connected: false, from: null, normalV: port.normalV }
}

export function movePlacement(rack, id, row, left) {
  const next = structuredClone(validateRack(rack))
  const p = next.layout.rack.placements.find(p => p.id === id)
  check(p, 'STALE', '/id')
  check(!p.locked, 'LOCKED', '/id')
  Object.assign(p, { row, left })
  return snapshot(next)
}

export function duplicateInstance(rack, source, placement, history = []) {
  const next = structuredClone(validateRack(rack))
  const module = next.sound.modules.find(m => m.id === source)
  check(module, 'STALE', '/source')
  fields(placement, '/placement', ['row', 'left', 'x', 'y'])
  const { row, left, x, y } = placement
  const id = freshId(rack, history, 'module-')
  next.sound.modules.push({ ...structuredClone(module), id })
  next.layout.rack.placements.push({ id, row, left, locked: false })
  next.layout.diagram.positions.push({ id, x, y })
  return snapshot(next)
}

export function removeInstance(rack, id) {
  const next = structuredClone(validateRack(rack))
  const { sound, layout, bindings } = next
  const p = layout.rack.placements.find(p => p.id === id)
  check(p, 'STALE', '/id')
  check(!p.locked, 'LOCKED', '/id')
  const keep = item => item.id !== id
  const incident = address => address?.startsWith(id + '.')
  sound.modules = sound.modules.filter(keep)
  sound.cables = sound.cables.filter(c => !incident(c.from) && !incident(c.to))
  if (incident(sound.monitor)) sound.monitor = null
  layout.rack.placements = layout.rack.placements.filter(keep)
  layout.diagram.positions = layout.diagram.positions.filter(keep)
  for (const b of [...bindings.legacy, ...bindings.macros]) {
    if (incident(b.target)) {
      b.orphan = b.target
      b.target = null
    }
  }
  return snapshot(next)
}
