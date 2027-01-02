// Node build input only. Consumers supply the public contract records.
// Serialize the checked result for a renderer, never the raw source files.
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'

const read = path => readFileSync(new URL('../../' + path, import.meta.url))
const json = path => JSON.parse(read(path))
const hash = bytes => createHash('sha256').update(bytes).digest('hex')
const sorted = rows => [...rows].sort()
const byRef = (a, b) => a.ref < b.ref ? -1 : a.ref > b.ref ? 1 : 0
const sockets = ['in', 'out', 'link']

export function sources() {
  const hub = json('catalog/hub.json').modules
  const panels = json('doc/src/components/panels.json')
  return {
    hub, panels, usage: json('catalog/usage.json').modules,
    signals: Object.fromEntries(hub.map(({ id }) => [id, json('signals/jacks/' + id + '.json')])),
    assets: Object.fromEntries(panels.map(({ id }) => [id, hash(read('doc/public/panels/' + id + '.svg'))])),
    host: json('software/contracts/host-map.json').models,
  }
}

// Aliases belong to specific refs. Repeated MULT banks share one signal table.
function signalName(family, { ref, name }) {
  const n = Number(ref.slice(1))
  switch (family) {
    case 'tzdm-ao': return ref === 'J2' ? 'OFFSET CV' : name
    case 'tzdm-mix4': return ref === 'J10' ? 'MASTER CV' : name
    case 'tzdm-scopes': return name + ' ' + Math.ceil(n / 2)
    case 'tzdm-minmax': return ['MAX', 'MIN'].includes(name) ? (n < 5 ? 'A ' : 'B ') + name : name
    case 'tzdm-p-mult': return String((n - 1) % 4 + 1)
    case 'tzdm-b-mult': return ['IN', 'OUT 1', 'OUT 2', 'OUT 3'][(n - 1) % 4]
    default: return name
  }
}

// Front-view mm. Use the R02 software travel convention and the panel_art
// hardware envelope. Neither implies measured direction or a touch target.
function motion(part) {
  const { kind, x, y, window, sideways } = part
  const radius = { knob: 5, trimmer: 3.5, octave: 7.5, toggle: 4, button: 2.15,
    post: 2.75, in: 4.5, out: 4.5, link: 4.5, lamp: 1.7 }
  const hit = kind === 'slider' ? [7.6, 34.8] : kind === 'screen'
    ? window.slice(0, 2) : [radius[kind] * 2, radius[kind] * 2]
  assert(hit.every(v => v > 0), kind)
  const base = { hit, orientation: 'software' }
  if (kind === 'slider') {
    assert.deepEqual(window, [3, 38, 1.5])
    assert(!sideways)
    return { ...base, axis: 'y', min: [x, y + 15], max: [x, y - 15] }
  }
  if (kind === 'knob' || kind === 'trimmer') return { ...base, axis: 'rotation', degrees: [-140, 140] }
  if (kind === 'octave') return { hit, axis: 'rotation', orientation: 'unverified', degrees: null }
  if (kind === 'toggle') return { hit, axis: sideways ? 'x' : 'y', orientation: 'unverified' }
  return { hit, axis: kind === 'button' ? 'press' : 'none', orientation: null }
}

function inactive(kind) {
  if (kind === 'post') return { state: 'decorative', reason: 'mounting post' }
  if (kind === 'link') return { state: 'passive', reason: 'passive net unavailable' }
  if (kind === 'lamp' || kind === 'screen') return { state: 'indicator', reason: 'no display signal' }
  if (kind === 'button') return { state: 'momentary', reason: 'no event binding' }
  return { state: 'unsupported', reason: 'no active binding' }
}

function geometry(panel, data) {
  const { id, module: family, units, hp, w, h, commit, sha256, screws } = panel
  const board = data.hub.find(b => b.id === family)
  assert.equal(board.repository, 'Takazudo/' + family)
  assert.equal(id, family + '-' + units + 'u')
  assert.equal(commit, board.commit, id)
  assert.equal(commit, data.usage[family], id)
  assert.equal(sha256, data.assets[id], id)
  const boards = board.boards.filter(b => !/-[13]u/.test(b) || b.startsWith(id))
  assert(boards.length)
  const signal = data.signals[family]
  assert.equal(signal.module, family)
  const used = new Set()
  const parts = [...panel.parts].sort(byRef).map(part => {
    const { x, y, kind, ref } = part
    assert(x > 0 && y > 0 && x < w && y < h, id + '.' + ref)
    const travel = motion(part)
    for (const [a, b] of [travel.min, travel.max].filter(Boolean)) assert(a >= 0 && a <= w && b >= 0 && b <= h)
    const item = { ...part, motion: travel, ...inactive(kind), enabled: false }
    if (sockets.includes(kind)) {
      const key = signalName(family, part)
      const jack = signal.jacks[key]
      // SCOPES prints IN and OUT on the two ends of each passive through connection.
      if (family === 'tzdm-scopes') {
        assert.equal(jack.direction, 'link')
        assert.equal(signal.jacks[jack.with].with, key)
        Object.assign(item, inactive('link'))
      } else assert.equal(jack?.direction, kind, id + '.' + ref)
      used.add(key)
      Object.assign(item, { signal: key, jack })
    }
    return item
  })
  assert.equal(new Set(parts.map(p => p.ref)).size, parts.length, id)
  assert.deepEqual(sorted(used), sorted(Object.keys(signal.jacks)), id)
  return { id, family, boards, geometryRevision: sha256, boardRevision: commit, units, hp, w, h, screws, parts,
    asset: { path: '/panels/' + id + '.svg', sha256 } }
}

function capability(face, entry, portable, host, receivers) {
  const { variant, model, code, slots } = entry
  const { panel } = variant
  assert.equal(variant.boardRevision, face.boardRevision)
  assert.deepEqual(variant.boards, face.boards)
  assert.deepEqual([panel.asset, panel.sha256, panel.width, panel.height, variant.units, variant.hp],
    [face.asset.path, face.asset.sha256, face.w, face.h, face.units, face.hp])
  const tuple = { model: face.family, revision: model.revision, dspRevision: model.dspRevision,
    variant: face.id, variantRevision: variant.revision }
  assert.deepEqual(portable.variant, { id: face.id, revision: variant.revision, model: face.family,
    modelRevision: model.revision, units: face.units, hp: face.hp })
  assert.deepEqual(portable.slots, slots)
  if (host?.revision === model.revision) assert.deepEqual(host, { revision: model.revision, ...slots })
  assert.equal(variant.model, face.family)
  assert.equal(variant.modelRevision, model.revision)
  const ports = Object.fromEntries(Object.entries(model.ports).map(([key, p]) =>
    [key, p.direction === 'out' ? { ...p, fanOut: false } : p]))
  assert.deepEqual(portable.model, { ...model, ports })
  const refs = new Map()
  for (const [id, binding] of Object.entries(panel.bindings)) {
    const part = face.parts.find(p => p.ref === binding.ref)
    assert(part && !refs.has(part.ref), face.id + '.' + id)
    for (const [key, value] of Object.entries(binding)) assert.equal(part[key], value, face.id + '.' + id + '.' + key)
    refs.set(part.ref, id)
  }
  // PW is a fixed software setting even though it has no editable slot.
  if (Object.hasOwn(model.fixed, 'pulseDuty')) {
    assert(face.parts.some(p => p.ref === 'RV4' && p.name === 'PW') && !refs.has('RV4'))
    refs.set('RV4', 'pulseDuty')
  }
  assert.deepEqual(sorted(refs.values()), sorted([...Object.keys(ports), ...Object.keys(model.params), ...Object.keys(model.fixed)]))
  const parts = {}
  for (const part of face.parts) {
    const id = refs.get(part.ref)
    if (!id) {
      parts[part.ref] = { state: part.state, enabled: false, reason: part.reason }
    } else if (Object.hasOwn(model.fixed, id)) {
      parts[part.ref] = { id, state: 'fixed', enabled: false, value: model.fixed[id] }
    } else {
      const port = ports[id]
      const group = !port ? 'params' : port.direction === 'in' ? 'inputs' : 'outputs'
      const slot = slots[group].indexOf(id)
      assert(slot >= 0)
      if (port) {
        assert.equal(part.kind, port.direction)
        assert.equal(part.signal, port.signal ?? port.label)
        assert.deepEqual(part.jack.kinds, port.kinds)
      }
      parts[part.ref] = { id, state: 'editable', enabled: true, group, slot, spec: port ?? model.params[id] }
    }
  }
  return { tuple, code, slots, parts, panelRevision: panel.revision,
    calibration: { profile: 'digital-sketch', revision: null, measured: false },
    // The default engine has no kernel above code 8.
    targets: { playground: code <= 8 || receivers, rack: code === 3, metamodule: code === 3 } }
}

function freeze(value) {
  if (value && typeof value === 'object' && !Object.isFrozen(value)) {
    for (const item of Object.values(value)) freeze(item)
    Object.freeze(value)
  }
  return value
}

export function project({ registry, descriptor, variants, receivers = false }, data = sources()) {
  assert.equal(data.hub.length, 15)
  assert.equal(data.panels.length, 20)
  assert.deepEqual(sorted(new Set(data.panels.map(p => p.module))), sorted(data.hub.map(b => b.id)))
  assert.deepEqual(descriptor.registry.map(e => e.code), registry.map(e => e.code))
  const faces = {}
  for (const panel of data.panels) {
    const face = geometry(panel, data)
    assert(!Object.hasOwn(faces, face.id))
    faces[face.id] = { ...face, capabilities: {} }
  }
  for (const variant of Object.values(variants)) {
    if (!variant.banks.length) continue
    const face = faces[variant.id]
    assert.equal(variant.boardRevision, face.boardRevision)
    assert.equal(variant.panel.sha256, face.asset.sha256)
    face.banks = variant.banks
    for (const bank of variant.banks) {
      for (const [id, port] of Object.entries(bank.ports)) {
        const binding = variant.panel.bindings[id]
        const part = face.parts.find(p => p.ref === binding.ref)
        for (const [key, value] of Object.entries(binding)) assert.equal(part[key], value)
        assert.equal(port.signal, part.signal)
        assert.equal(port.direction, part.kind)
        part.bankPort = id
      }
    }
  }
  for (const entry of registry) {
    const face = faces[entry.variant.id]
    assert(!Object.hasOwn(face.capabilities, entry.code))
    face.capabilities[entry.code] = capability(face, entry, descriptor.registry.find(e => e.code === entry.code), data.host[face.family], receivers)
  }
  return freeze(structuredClone({ version: 1, unit: 'mm', faces: Object.fromEntries(sorted(Object.keys(faces)).map(id => [id, faces[id]])) }))
}

export function fingerprints(index) {
  return Object.fromEntries(Object.entries(index.faces).map(([id, face]) => [id, hash(JSON.stringify(face))]))
}

export function manifest(contracts, data) {
  // The review covers the default build. The receivers option changes only its targets.
  const index = project({ ...contracts, receivers: false }, data)
  assert.deepEqual(fingerprints(index), json('software/panels/reviewed.json'), 'Unreviewed panel change')
  return contracts.receivers ? project(contracts, data) : index
}
