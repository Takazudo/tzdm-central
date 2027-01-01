import { freeze } from '../models.mjs'
import { reserve } from '../v3/commands.mjs'
import { check, fields, list, range } from '../v3/wire.mjs'
import { limits } from './wire.mjs'
import { snapshot } from './document.mjs'

const owner = address => address.split('.')[0]
const remap = (map, address) => map.get(owner(address)) + '.' + address.split('.')[1]

function groupOf(rack, id) {
  const group = rack.groups.find(g => g.id === id)
  check(group, 'STALE', '/group')
  return group
}

// Keep offsets inside the same world bounds even for opposite extremes.
function origin(positions, key) {
  const values = positions.map(p => p[key])
  return Math.max(Math.max(...values) - limits.coordinate,
    Math.min(values[0], Math.min(...values) + limits.coordinate))
}

function mappedLayout(layout, modules, rows, left, x, y, copy) {
  const placements = layout.rack.placements.filter(p => modules.has(p.id)).map(p => ({
    id: modules.get(p.id), row: rows.get(p.row), left: p.left + left, locked: copy ? false : p.locked,
  }))
  const positions = layout.diagram.positions.filter(p => modules.has(p.id)).map(p => ({
    id: modules.get(p.id), x: p.x + x, y: p.y + y,
  }))
  return { placements, positions }
}

function reserveRack(ids, rack) {
  for (const item of [...rack.sound.modules, ...rack.sound.cables, ...rack.layout.rack.rows, ...rack.groups]) {
    ids.add(item.id)
  }
  for (const b of [...rack.bindings.legacy, ...rack.bindings.macros, ...rack.midi]) {
    if (b.orphan) ids.add(owner(b.orphan))
  }
}

export function groupCommands(registry) {
  const rackCopy = rack => snapshot(rack, registry, 'tzdm.rack')
  const presetCopy = preset => snapshot(preset, registry, 'tzdm.group-preset')

  function extract(rack, id, includeMidi = false) {
    rack = rackCopy(rack)
    check(typeof includeMidi === 'boolean', 'SHAPE', '/includeMidi')
    const group = groupOf(rack, id)
    const local = new Map(group.members.map((key, i) => [key, 'm-' + (i + 1)]))
    const members = [...local.values()]
    const modules = rack.sound.modules.filter(m => local.has(m.id)).map(m => ({ ...m, id: local.get(m.id) }))
    const cables = []
    const boundaries = []
    for (const { from, to } of rack.sound.cables) {
      const output = local.has(owner(from))
      const input = local.has(owner(to))
      if (output && input) {
        cables.push({ id: 'c-' + (cables.length + 1), from: remap(local, from), to: remap(local, to) })
      } else if (output || input) {
        const socket = remap(local, output ? from : to)
        boundaries.push({ socket, direction: output ? 'out' : 'in', alias: 'Socket ' + (boundaries.length + 1) })
      }
    }
    const { rack: physical, diagram } = rack.layout
    const selected = physical.placements.filter(p => local.has(p.id))
    const used = new Set(selected.map(p => p.row))
    const first = physical.rows.findIndex(r => used.has(r.id))
    const last = physical.rows.findLastIndex(r => used.has(r.id))
    const rowIds = new Map()
    const rows = physical.rows.slice(first, last + 1).map((r, i) => {
      rowIds.set(r.id, 'r-' + (i + 1))
      return { ...r, id: rowIds.get(r.id) }
    })
    const nodes = diagram.positions.filter(p => local.has(p.id))
    const { placements, positions } = mappedLayout(rack.layout, local, rowIds,
      -Math.min(...selected.map(p => p.left)), -origin(nodes, 'x'), -origin(nodes, 'y'), false)
    const preset = {
      format: 'tzdm.group-preset', version: 1, name: group.name, members,
      sound: { modules, cables }, layout: { rack: { rows, placements }, diagram: { positions } }, boundaries,
    }
    if (includeMidi) preset.midi = rack.midi.filter(m => m.target && local.has(owner(m.target)))
      .map(m => ({ ...m, target: remap(local, m.target) }))
    return presetCopy(preset)
  }

  function instantiate(rack, preset, options, history = []) {
    rack = rackCopy(rack)
    preset = presetCopy(preset)
    fields(options, '/options', ['left', 'x', 'y', 'includeMidi'])
    const { left, x, y, includeMidi } = options
    range(left, 0, limits.hp, '/options/left', true)
    for (const k of ['x', 'y']) range(options[k], -limits.coordinate, limits.coordinate, '/options/' + k)
    check(typeof includeMidi === 'boolean', 'SHAPE', '/options/includeMidi')
    const ids = new Set()
    reserveRack(ids, rack)
    for (const item of [...preset.sound.modules, ...preset.sound.cables, ...preset.layout.rack.rows]) ids.add(item.id)
    list(history, '/history', limits.undo * 2)
    for (const state of history) reserveRack(ids, rackCopy(state))
    const next = structuredClone(rack)
    const modules = new Map()
    const rows = new Map()
    for (const m of preset.sound.modules) {
      const id = reserve(ids, 'instance-')
      modules.set(m.id, id)
      next.sound.modules.push({ ...m, id })
    }
    for (const c of preset.sound.cables) {
      next.sound.cables.push({ id: reserve(ids, 'cable-'), from: remap(modules, c.from), to: remap(modules, c.to) })
    }
    for (const row of preset.layout.rack.rows) {
      const id = reserve(ids, 'row-')
      rows.set(row.id, id)
      next.layout.rack.rows.push({ ...row, id })
    }
    const { placements, positions } = mappedLayout(preset.layout, modules, rows, left, x, y, true)
    const occupied = new Set(rack.layout.diagram.positions.map(p => p.x + ',' + p.y))
    for (const p of positions) {
      const key = p.x + ',' + p.y
      check(!occupied.has(key), 'OVERLAP', '/options')
      occupied.add(key)
    }
    next.layout.rack.placements.push(...placements)
    next.layout.diagram.positions.push(...positions)
    const group = { id: reserve(ids, 'group-'), name: preset.name, members: preset.members.map(id => modules.get(id)) }
    next.groups.push(group)
    if (includeMidi) {
      for (const m of preset.midi ?? []) next.midi.push({ ...m, target: remap(modules, m.target) })
    }
    const candidate = rackCopy(next)
    const report = {
      group, placements, positions,
      unlocked: preset.layout.rack.placements.filter(p => p.locked).map(p => modules.get(p.id)),
      boundaries: preset.boundaries.map(b => ({ ...b, socket: remap(modules, b.socket) })),
      mappings: next.midi.length - rack.midi.length,
    }
    return freeze({ report, confirm: () => candidate })
  }

  function moveGroup(rack, id, delta) {
    const next = structuredClone(rackCopy(rack))
    const { members } = groupOf(next, id)
    fields(delta, '/delta', ['rows', 'hp', 'x', 'y'])
    range(delta.rows, -limits.rows, limits.rows, '/delta/rows', true)
    range(delta.hp, -limits.hp, limits.hp, '/delta/hp', true)
    for (const k of ['x', 'y']) range(delta[k], -2 * limits.coordinate, 2 * limits.coordinate, '/delta/' + k)
    const { rack: physical, diagram } = next.layout
    for (const p of physical.placements) {
      if (!members.includes(p.id)) continue
      check(!p.locked, 'LOCKED', '/layout/rack/placements')
      const row = physical.rows.findIndex(r => r.id === p.row) + delta.rows
      p.row = physical.rows[row]?.id
      p.left += delta.hp
    }
    for (const p of diagram.positions) {
      if (!members.includes(p.id)) continue
      p.x += delta.x
      p.y += delta.y
    }
    return rackCopy(next)
  }
  return { extract, instantiate, moveGroup }
}
