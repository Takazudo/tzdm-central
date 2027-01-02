import { freeze } from '../contracts/models.mjs'
import { createInstance } from '../contracts/registry-v3.mjs'
import {
  connect, descriptor, movePlug, unplug, removeInstance, saveRack, validateRack, PatchError,
} from '../contracts/rack-v3.mjs'

function requireValue(ok, code = 'STALE') {
  if (!ok) throw new PatchError(code)
}

function tuple(module) {
  const entry = descriptor.registry.find(({ model, variant }) =>
    variant.model === module?.model && model.revision === module.revision &&
    model.dspRevision === module.dspRevision && variant.id === module.variant &&
    variant.revision === module.variantRevision)
  requireValue(entry, 'TUPLE')
  return entry
}

// Pass B's checked, serialized manifest. Both projections resolve the same
// physical reference, capability and address, never an inferred host slot.
export function panelParts(index, module) {
  const { code } = tuple(module)
  const face = index.faces[module.variant]
  const capability = face?.capabilities[code]
  requireValue(index.version === 1 && capability?.targets.playground &&
    ['model', 'revision', 'dspRevision', 'variant', 'variantRevision']
      .every(key => capability.tuple[key] === module[key]), 'TUPLE')
  return freeze(face.parts.map(part => {
    const binding = capability.parts[part.ref]
    requireValue(binding, 'TUPLE')
    // Geometry defaults to unavailable. Only the matched capability can
    // explain a disabled part, including a fixed part with a known value.
    const resolved = { ...part, ...binding, address: binding.enabled ? module.id + '.' + binding.id : null }
    if (!binding.reason) delete resolved.reason
    return resolved
  }))
}

function instance(rack, id) {
  const m = rack.sound.modules.find(m => m.id === id)
  requireValue(m)
  return m
}

export function parameter(rack, id, key) {
  const m = instance(rack, id)
  const { params } = tuple(m).model
  requireValue(typeof key === 'string' && Object.hasOwn(params, key), 'TUPLE')
  return params[key]
}

export function socket(rack, address) {
  requireValue(typeof address === 'string', 'PORT')
  if (Object.hasOwn(descriptor.sources, address)) return descriptor.sources[address]
  const [id, key, ...rest] = address.split('.')
  const m = rack.sound.modules.find(m => m.id === id)
  const ports = m && tuple(m).model.ports
  requireValue(!rest.length && ports && Object.hasOwn(ports, key), 'PORT')
  return ports[key]
}

export function selectable(rack, id) {
  if (id === null || id === descriptor.monitorId || id === descriptor.testId) return true
  if (typeof id !== 'string') return false
  if (Object.hasOwn(descriptor.sources, id) || rack.sound.cables.some(c => c.id === id)) return true
  const [name, key, ...rest] = id.split('.')
  const m = rack.sound.modules.find(m => m.id === name)
  return !!m && !rest.length && (key === undefined || Object.hasOwn(m.params, key) ||
    Object.hasOwn(tuple(m).model.ports, key))
}

// Deltas are fractions of travel. Numeric entry goes directly to 'set' and
// is rejected outside bounds. Relative travel instead saturates at the stops.
export function adjust(spec, value, delta, fine = false) {
  const { min, max, taper } = spec
  requireValue(Number.isFinite(value) && value >= min && value <= max && Number.isFinite(delta), 'RANGE')
  if (!delta) return value
  // A switch has no travel. Any delta is one step to the next position.
  if (spec.type === 'choice') return Math.max(min, Math.min(max, value + Math.sign(delta)))
  const log = taper === 'log'
  const at = log ? Math.log(value / min) / Math.log(max / min) : (value - min) / (max - min)
  const t = at + delta * (fine ? 0.1 : 1)
  if (t <= 0) return min
  if (t >= 1) return max
  return log ? min * (max / min) ** t : min + (max - min) * t
}

export function detent(values, current, step = 1) {
  const i = values.indexOf(current)
  requireValue(i >= 0 && (step === 1 || step === -1), 'RANGE')
  return values[(i + step + values.length) % values.length]
}

function placement(rack, id) {
  const p = rack.layout.rack.placements.find(p => p.id === id)
  requireValue(p)
  return p
}

// All binding targets name existing modules. Only physical racks also have
// identified cables and disabled bindings whose orphan IDs must stay reserved.
function freshId(racks, prefix) {
  const used = new Set()
  for (const rack of racks) {
    for (const m of rack.sound.modules) used.add(m.id)
    if (rack.version !== 3) continue
    for (const c of rack.sound.cables) used.add(c.id)
    for (const b of [...rack.bindings.macros, ...rack.bindings.legacy]) {
      if (b.orphan) used.add(b.orphan.split('.')[0])
    }
  }
  let i = 1
  while (used.has(prefix + i)) ++i
  return prefix + i
}

// Run on a private draft. Shift only actual collisions and their successors.
// Sorting this temporary list never changes execution or placement order.
function insert(draft, id, row, at) {
  const moving = placement(draft, id)
  requireValue(!moving.locked, 'LOCKED')
  requireValue(Number.isFinite(at), 'RANGE')
  const left = Math.ceil(at - 0.5)
  Object.assign(moving, { row, left })
  const width = p => tuple(instance(draft, p.id)).variant.hp
  let edge = left + width(moving)
  const neighbours = draft.layout.rack.placements.filter(p => p !== moving && p.row === row)
  for (const other of neighbours.sort((a, b) => a.left - b.left)) {
    const hp = width(other)
    if (other.left + hp <= left) continue
    if (other.left >= edge) break
    requireValue(!other.locked, 'LOCKED')
    other.left = edge
    edge += hp
  }
}

export function reduce(rack, command, history = []) {
  validateRack(rack)
  const { type, id, key } = command
  switch (type) {
    case 'connect': {
      // The physical codec takes v3 history only. A legacy module can still
      // occupy the ID it proposed for the new edge, even on the redo branch.
      const physical = history.filter(r => r.version === 3)
      const connected = connect(rack, command.start, command.end, physical)
      if (physical.length === history.length) return connected
      const fresh = freshId([rack, ...history], 'cable-')
      if (connected.sound.cables.at(-1).id === fresh) return connected
      const draft = structuredClone(connected)
      draft.sound.cables.at(-1).id = fresh
      return freeze(JSON.parse(saveRack(draft)))
    }
    case 'movePlug': {
      const moved = movePlug(rack, id, command.oldEnd, command.end)
      return moved === rack ? freeze(structuredClone(moved)) : moved
    }
    case 'unplug': return unplug(rack, id, command.oldEnd)
    case 'remove': return removeInstance(rack, id)
  }

  const next = structuredClone(rack)
  switch (type) {
    case 'add':
    case 'duplicate': {
      const fresh = freshId([rack, ...history], 'module-')
      let m
      if (type === 'add') {
        const entry = descriptor.registry.find(t => t.code === command.code)
        requireValue(entry, 'TUPLE')
        m = createInstance(fresh, entry.variant.model, entry.model.revision)
      } else m = { ...structuredClone(instance(rack, id)), id: fresh }
      next.sound.modules.push(m)
      next.layout.diagram.positions.push({ id: fresh, x: command.x, y: command.y })
      next.layout.rack.placements.push({ id: fresh, locked: false })
      insert(next, fresh, command.row, command.left)
      break
    }
    case 'upgrade': {
      const current = instance(next, id)
      requireValue(!placement(next, id).locked, 'LOCKED')
      requireValue(Number.isInteger(command.revision) && command.revision > current.revision &&
        descriptor.registry.some(t => t.variant.model === current.model && t.model.revision === command.revision), 'TUPLE')
      // Same face and ID. Fixed switches and DSP identity come from the
      // destination tuple. The full v3 validation below checks every edge,
      // binding and carried control, including the destination ranges.
      const updated = structuredClone(createInstance(id, current.model, command.revision))
      for (const name of Object.keys(updated.params)) {
        if (Object.hasOwn(current.params, name)) updated.params[name] = current.params[name]
      }
      Object.assign(current, updated)
      break
    }
    case 'addRow':
      next.layout.rack.rows.push({ id, u: command.u, hp: command.hp })
      break
    case 'move':
      insert(next, id, command.row, command.left)
      break
    case 'position':
      requireValue(!placement(next, id).locked, 'LOCKED')
      Object.assign(next.layout.diagram.positions.find(p => p.id === id), { x: command.x, y: command.y })
      break
    case 'lock':
      placement(next, id).locked = command.locked
      break
    case 'set':
    case 'default': {
      const spec = parameter(next, id, key)
      instance(next, id).params[key] = type === 'default' ? spec.default : command.value
      break
    }
    case 'monitor':
      next.sound.monitor = command.address
      break
    case 'macro': {
      const { slot, target } = command
      const macros = next.bindings.macros
      const index = macros.findIndex(b => b.slot === slot)
      if (target === null) {
        requireValue(index >= 0, 'BINDING')
        macros.splice(index, 1)
      } else macros[index < 0 ? macros.length : index] = { slot, target }
      break
    }
    default: throw new PatchError('SHAPE')
  }
  // Validate before serializing. Canonicalization also normalizes -0.
  return freeze(JSON.parse(saveRack(next)))
}

// Mirror ABI 2's note continuity on the control side for the held-key
// display. A B-MULT output depends only on its bank (and A for normalled B).
// Walk downstream from the strip, then include every contributing input.
export function keepsNotes(before, after) {
  const inputs = new Map(), outputs = new Map()
  const group = address => {
    const [id, key] = address.split('.')
    const m = instance(before, id)
    return m.model === 'tzdm-b-mult' ? id + '.' + key[0] : id
  }
  const wiring = new Map(before.sound.cables.map(c => [c.to, c.from]))
  const direct = new Set()
  for (const { id } of before.sound.modules) {
    const ports = tuple(instance(before, id)).model.ports
    for (const [key, spec] of Object.entries(ports)) {
      if (spec.direction !== 'in') continue
      const address = id + '.' + key
      const node = group(address)
      if (!inputs.has(node)) inputs.set(node, [])
      inputs.get(node).push(address)
      const normal = spec.normalFrom && id + '.' + spec.normalFrom
      if (normal && !wiring.has(address)) inputs.get(node).push(normal)
      const from = wiring.get(address) ?? wiring.get(normal)
      if (!from) continue
      if (Object.hasOwn(descriptor.sources, from)) direct.add(node)
      else {
        const src = group(from)
        if (!outputs.has(src)) outputs.set(src, [])
        outputs.get(src).push(node)
      }
    }
  }
  const next = new Map(after.sound.cables.map(c => [c.to, c.from]))
  for (const [to, from] of next) {
    if (Object.hasOwn(descriptor.sources, from) && wiring.get(to) !== from) return false
  }
  // Removing a B plug can add a direct strip destination via A's normal.
  for (const { id, model } of after.sound.modules) {
    if (model === 'tzdm-b-mult' && wiring.has(id + '.b-in') && !next.has(id + '.b-in') &&
        Object.hasOwn(descriptor.sources, next.get(id + '.a-in'))) return false
  }
  for (const node of direct) for (const child of outputs.get(node) ?? []) direct.add(child)
  const required = new Set(direct)
  for (const node of required) {
    const id = node.split('.')[0]
    const m = after.sound.modules.find(m => m.id === id)
    if (!m || tuple(m) !== tuple(instance(before, id))) return false
    // A classic OSC or loop AR can contribute to the signal without any inputs.
    for (const to of inputs.get(node) ?? []) {
      const from = wiring.get(to)
      if (next.get(to) !== from) return false
      if (from && !Object.hasOwn(descriptor.sources, from)) required.add(group(from))
    }
  }
  return true
}
