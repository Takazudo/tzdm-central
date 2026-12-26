import { descriptorFor } from '../registry-v2.mjs'
import { check, fields, identifier, limits, list, range } from './wire.mjs'

function coordinate(value, path) {
  range(value, -limits.coordinate, limits.coordinate, path)
}

export function validateLayout(layout, instances) {
  fields(layout, '/layout', ['rack', 'diagram', 'cameras'])
  const { rack, diagram, cameras } = layout
  fields(rack, '/layout/rack', ['rows', 'placements'])
  list(rack.rows, '/layout/rack/rows', limits.rows)
  const rows = new Map()
  for (const [i, row] of rack.rows.entries()) {
    const path = '/layout/rack/rows/' + i
    fields(row, path, ['id', 'u', 'hp'])
    identifier(row.id, path + '/id')
    check(!rows.has(row.id), 'DUPLICATE', path + '/id')
    check(row.u === 1 || row.u === 3, 'RANGE', path + '/u')
    range(row.hp, 1, limits.hp, path + '/hp', true)
    rows.set(row.id, { ...row, occupied: new Set() })
  }
  function placements(items, base, keys, validate) {
    list(items, base, limits.modules)
    const remaining = new Set(instances.keys())
    for (const [i, item] of items.entries()) {
      const path = base + '/' + i
      fields(item, path, keys)
      check(remaining.delete(item.id), 'PLACEMENT', path + '/id')
      validate(item, path)
    }
    check(!remaining.size, 'PLACEMENT', base)
  }
  placements(rack.placements, '/layout/rack/placements', ['id', 'row', 'left', 'locked'], (p, path) => {
    const row = rows.get(p.row)
    const { units, hp } = instances.get(p.id).variant
    check(row && row.u === units, 'PLACEMENT', path + '/row')
    check(typeof p.locked === 'boolean', 'SHAPE', path + '/locked')
    range(p.left, 0, row.hp - hp, path + '/left', true)
    for (let x = p.left; x < p.left + hp; x++) {
      check(!row.occupied.has(x), 'OVERLAP', path)
      row.occupied.add(x)
    }
  })
  fields(diagram, '/layout/diagram', ['positions'])
  placements(diagram.positions, '/layout/diagram/positions', ['id', 'x', 'y'], (p, path) => {
    coordinate(p.x, path + '/x')
    coordinate(p.y, path + '/y')
  })
  fields(cameras, '/layout/cameras', ['rack', 'diagram'])
  for (const name of ['rack', 'diagram']) {
    const camera = cameras[name]
    const path = '/layout/cameras/' + name
    fields(camera, path, ['panX', 'panY', 'zoom'])
    coordinate(camera.panX, path + '/panX')
    coordinate(camera.panY, path + '/panY')
    range(camera.zoom, limits.minZoom, limits.maxZoom, path + '/zoom')
  }
}

// At most 32 nodes. Collapse mutual reachability for layering so feedback
// never drives placement order. Use ASCII IDs to break ties inside a layer.
function positions({ modules, cables }, saved) {
  const ids = modules.map(m => m.id).sort()
  const reachable = new Map(ids.map(id => [id, new Set([id])]))
  for (const { from, to } of cables) reachable.get(from.split('.')[0])?.add(to.split('.')[0])
  for (const through of ids) {
    for (const targets of reachable.values()) {
      if (targets.has(through)) for (const id of reachable.get(through)) targets.add(id)
    }
  }
  const layers = new Map()
  function layer(id) {
    if (!layers.has(id)) {
      const upstream = ids.filter(src => reachable.get(src).has(id) && !reachable.get(id).has(src))
      layers.set(id, upstream.length ? 1 + Math.max(...upstream.map(layer)) : 0)
    }
    return layers.get(id)
  }
  const occupied = new Set(saved.map(p => p.x + ',' + p.y))
  return ids.map(id => {
    const old = saved.find(p => p.id === id)
    if (old) return { ...old }
    const x = layer(id) * 360
    let y = 0
    while (occupied.has(x + ',' + y)) y += 320
    occupied.add(x + ',' + y)
    return { id, x, y }
  })
}

// The frozen eight tuples are all 3U. Never infer a panel size from its name.
export function initialLayout(sound, view, budget) {
  let left = 0
  const placements = sound.modules.map(m => {
    const placement = { id: m.id, row: 'row-1', left, locked: false }
    left += descriptorFor(m.model, m.revision).variant.hp
    return placement
  })
  const camera = { panX: 0, panY: 0, zoom: 1 }
  const { positions: saved = [], ...diagram } = view ?? camera
  return {
    rack: { rows: [{ id: 'row-1', u: 3, hp: budget ?? Math.max(84, left) }], placements },
    diagram: { positions: positions(sound, saved) },
    cameras: { rack: camera, diagram },
  }
}
