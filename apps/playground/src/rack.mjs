import { backdrop, grid, panels as library, snap, units } from './virtual.mjs'
import { connections, diagramFrame, mountDiagram, routeDiagram } from './diagram.mjs'
import { descriptor, limits } from '@tzdm/contracts/rack-v3'
import { wiring } from './wire.mjs'
import { panelParts, reduce } from '@tzdm/editor/commands'

export const byId = id => document.getElementById(id)
export const clamp = (value, min, max) => Math.max(min, Math.min(max, value))
export const valueText = (value, spec) => spec.type === 'choice' ? spec.values[value].toUpperCase()
  : Number(value.toPrecision(7)) + ' ' + spec.unit

function element(tag, className, parent) {
  const node = document.createElement(tag)
  node.className = className
  parent.append(node)
  return node
}

function box(node, x, y, width, height) {
  node.style.left = x + 'em'
  node.style.top = y + 'em'
  if (width) node.style.width = width + 'em'
  if (height) node.style.height = height + 'em'
}

function hardware(parent, module, part, editable) {
  const hit = element('button', 'hit ' + part.kind, parent)
  const cap = element('span', 'cap', hit)
  const param = editable && part.group === 'params'
  const label = module.id + ' · ' + (part.spec?.label ?? part.name) + ' · ' + part.ref
  const reason = part.state === 'fixed' ? 'Fixed ' + String(part.value).toUpperCase()
    : !part.enabled ? 'Unavailable · ' + part.reason
    : !editable ? 'Legacy playback' : part.spec.direction?.toUpperCase()
  hit.dataset.ref = part.ref
  hit.dataset.state = part.state
  hit.ariaLabel = [label, reason].filter(Boolean).join(' · ')
  box(hit, part.x, part.y, ...part.motion.hit)
  const item = { module: module.id, label, reason, hit, cap, part, param }
  if (part.spec?.direction) hit.dataset.port = part.address
  if (param) {
    hit.dataset.param = part.address
    hit.setAttribute('role', 'slider')
    hit.setAttribute('aria-orientation', 'vertical')
    hit.ariaValueMin = part.spec.min
    hit.ariaValueMax = part.spec.max
    hit.setAttribute('aria-haspopup', 'dialog')
  }
  return item
}

function position(item, value) {
  const { part: { motion, spec, y }, hit, cap } = item
  const { min, max, taper } = spec
  const fraction = taper === 'log' ? Math.log(value / min) / Math.log(max / min) : (value - min) / (max - min)
  if (item.display) {
    item.display.textContent = valueText(value, spec)
    hit.style.setProperty('--amount', fraction * 100 + '%')
  } else if (spec.type === 'choice') {
    // The panel prints HARD above, OFF beside and SOFT below the SYNC lever.
    cap.style.top = 'calc(50% - ' + 1.4 * fraction + 'em)'
  } else if (motion.axis === 'y') {
    const mm = motion.min[1] + (motion.max[1] - motion.min[1]) * fraction - y
    cap.style.top = 'calc(50% + ' + mm + 'em)'
  } else {
    const [from, to] = motion.degrees
    cap.style.transform = 'translate(-50%, -50%) rotate(' + (from + (to - from) * fraction) + 'deg)'
  }
  item.value = value
  hit.ariaValueNow = value
  hit.ariaValueText = valueText(value, spec)
}

// Keep one stage, input controller and transport. Only the current world's
// controls participate in hit testing, tab order or accessibility navigation.
export function projections(session, index) {
  const stage = byId('stage')
  const rack = projection(session, index, 'rack', byId('world'))
  const diagram = projection(session, index, 'diagram', document.createElement('div'))
  const layers = { rack, diagram }
  let current = rack
  let split = false
  const panes = Object.values(layers)
  for (const layer of panes) stage.append(layer.pane)
  function visibility() {
    for (const layer of panes) {
      layer.pane.classList.toggle('current', layer === current)
      layer.world.inert = !split && layer !== current
      layer.pane.inert = layer.world.inert
    }
  }
  function setSplit(value) {
    split = value
    stage.classList.toggle('split', split)
    visibility()
    for (const layer of panes) {
      if (split && !layer.initialized) layer.render(session.state)
      if (layer.initialized) layer.resize()
    }
    current.activate()
  }
  function target(event) {
    const pane = event.target.closest('[data-pane]')
    if (!split || !pane || pane === current.pane) return true
    if (session.state.gesture || session.state.pending) return false
    session.switchView(pane.dataset.pane)
    return true
  }
  visibility()
  function render(state) {
    const next = layers[state.view]
    const changed = current !== next
    if (changed) {
      next.world.classList.toggle('hide-cables', current.world.classList.contains('hide-cables'))
      // Retain each visited world's layout and paint resources. Reattaching
      // the SVG panels and all controls on every key press competes with audio.

      current.world.removeAttribute('id')
      current = next
      visibility()
      next.world.id = 'world'
      next.world.inert = false
      stage.ariaLabel = (current === rack ? 'Rack' : 'Diagram') + '. Arrows pan, plus and minus zoom, F fits all.'
    }
    // remember() already applied the last acknowledged revision to every
    // visited layer. Only a first visit or an edit needs a fresh projection.
    if (!changed || current.revision !== state.revision) current.render(state)
    if (split) {
      const other = current === rack ? diagram : rack
      other.render(state)
    }
    if (changed) current.activate()
  }
  function remember(state) {
    for (const layer of Object.values(layers)) {
      if (layer !== current && layer.initialized && layer.revision !== state.revision) layer.render(state)
      if (layer.initialized) layer.remember(state)
    }
  }
  // An Undo from the other view can also change the hidden layout. Measure
  // visited layers before the single write, preserving unvisited cameras.
  function prepare(action, dragging) {
    const rollback = []
    const restore = () => rollback.reverse().forEach(fn => fn())
    try {
      for (const layer of Object.values(layers)) {
        if (!layer.initialized || (action.type === 'move' && layer === diagram) ||
            (action.type === 'position' && layer === rack)) continue
        const revert = layer.prepare(action, dragging)
        if (revert) rollback.push(revert)
      }
      if (rollback.length) return restore
    } catch (reason) {
      restore()
      throw reason
    }
  }
  // Both transforms stay valid between actual viewport changes. Switching
  // alone must not refit the same layout or force synchronous measurement.
  new ResizeObserver(() => {
    for (const layer of Object.values(layers)) if (layer.initialized) layer.resize()
  }).observe(stage)
  return {
    render, remember, prepare, setSplit, target, get split() { return split },
    paint(ui) { for (const layer of Object.values(layers)) layer.wire?.paint(ui) },
    // A processor reply can arrive after this layer has left the stage.
    restore: (saved, persist) => layers[saved.name].restore(saved, persist),
    get items() { return current.items },
    get ports() { return current.ports },
    get wire() { return current.wire },
    ...Object.fromEntries(['addPoint', 'slot', 'onStage', 'previewLayout', 'navigate', 'fit', 'reveal', 'edgeScroll',
      'snapshot', 'saveCamera', 'actual', 'offset', 'highlight', 'face', 'mark'].map(key =>
      [key, (...args) => current[key](...args)])),
  }
}

// Rack world coordinates are front-view millimetres, Diagram uses pixels.
// Transform an entire layer so cables and hit targets cannot diverge.
function projection(session, index, name, world) {
  const stage = document.createElement('div')
  stage.className = 'pane'
  stage.dataset.pane = name
  stage.append(world)
  const diagram = name === 'diagram'
  const unit = diagram ? 1 : 4.5
  world.classList.add('world')
  world.classList.toggle('diagram', diagram)
  const items = new Map(), ports = new Map()
  // The editor retains the source object across history. Fit follows the
  // viewport for that document only. A v3 file stores a numeric snapshot.
  const views = new WeakMap()
  let width, height, topology, source, camera, wire, previousEdges, focused
  const faces = new Map()
  let rows, anchors, marked, revealed
  const height3 = Object.values(index.faces)[0].h
  const drawRails = !diagram && backdrop(stage)
  const virtual = () => grid(session.state.ui, height3)
  // Use identical bounds for the displayed rack and its next autosave.
  function measure(rack, ui = session.state.ui) {
    if (diagram) return diagramFrame(rack, index, source)
    const geometry = grid(ui, height3)
    const panels = new Map()
    const rail = rack.sound.modules.length > 0
    const compact = rack.sound.modules.reduce((hp, m) => hp + index.faces[m.variant].hp, 0) <= 20
    const stripWidth = compact ? 101.6 : 122
    let width = rail ? stripWidth : 60, height = rail ? 0 : 12
    let next = 0, minX = 0, minY = 0
    const layout = rack.layout?.rack
    let top = 16
    const panelHeight = Object.values(index.faces)[0].h
    const rows = (layout?.rows ?? []).map(row => {
      const h = row.u === 3 ? panelHeight : panelHeight / 3
      const entry = { ...row, top: geometry.top(layout.rows.indexOf(row)), h }
      top += h + 12
      return entry
    })
    if (rows.length) height = top - 12
    if (!rail) width = Math.max(width, ...rows.map(r => r.hp * 5.08))
    for (const module of rack.sound.modules) {
      const face = index.faces[module.variant]
      const placement = layout?.placements.find(p => p.id === module.id)
      const row = layout?.rows.findIndex(r => r.id === placement.row) ?? 0
      const override = ui.positions[module.id]
      const x = (override?.left ?? placement?.left ?? next) * 5.08
      const y = override ? geometry.top(override.row) : rows[row]?.top ?? 16
      next += face.hp
      minX = Math.min(minX, x)
      minY = Math.min(minY, y)
      width = Math.max(width, x + face.w)
      height = Math.max(height, y + face.h)
      panels.set(module.id, { x, y, face, placement })
    }
    for (const p of ui.panels) {
      const v = library.get(p.panel)
      minX = Math.min(minX, p.left * 5.08)
      minY = Math.min(minY, geometry.top(p.row))
      width = Math.max(width, (p.left + v.hp) * 5.08)
      height = Math.max(height, geometry.top(p.row) + v.u * height3 / 3)
    }
    return { width, height, rows, panels, compact, stripWidth, source, minX, minY }
  }
  let frame
  function mount(rack) {
    marked = revealed = null
    faces.clear()
    world.replaceChildren()
    items.clear()
    anchors = new Map()
    ports.clear()
    // Keep all four sources reachable, including after the last unplug.
    frame = measure(rack)
    width = frame.width
    height = frame.height
    rows = frame.rows
    if (diagram) mountDiagram(world, frame, rack, items, anchors, faces)
    else mountRack(rack)
    world.classList.toggle('vacant', !frame.panels.size)
    box(world, 0, 0, diagram ? width / 10 : width, diagram ? height / 10 : height)
    for (const item of items.values()) if (item.hit.dataset.port) ports.set(item.part.address, item)
    wire = wiring(world, anchors, width, height, diagram ? routeDiagram(frame) : undefined)
    previousEdges = null
    const saved = rack.layout?.cameras[name]
    const prior = views.get(source)
    const fitted = prior?.fitted ?? (source.version < 3 && !(diagram && saved &&
      (saved.zoom !== 1 || saved.panX || saved.panY)))
    // Read-only legacy racks have no layout, so their pan is session-only.
    // Prefer the rebased camera prepared for placement and history.
    // A virtual view outside the v3 range has no saved counterpart.
    const manual = prior && !storable(prior.camera) ? prior.camera : saved ?? prior?.camera
    if (!fitted && manual) return set(manual)
    fit()
    if (saved && !world.inert) {
      const measured = camera
      queueMicrotask(() => {
        if (camera === measured && !world.inert) saveCamera(measured)
      })
    }
  }

  function mountRack(rack) {
    const { compact, stripWidth } = frame
    if (frame.panels.size) {
      const strip = element('div', 'rail', world)
      strip.style.width = stripWidth + 'em'
      Object.keys(descriptor.sources).forEach((id, i) => {
        const x = (compact ? [6, 31, 54, 84] : [6, 40, 73, 102])[i]
        const socket = element('button', 'hit origin', strip)
        const name = id.slice(6).toUpperCase()
        const part = { address: id, name, spec: descriptor.sources[id] }
        const label = 'Test · ' + name
        socket.ariaLabel = label + ' · OUT'
        items.set(socket, { hit: socket, module: '@test', label, reason: 'OUT', part })
        socket.dataset.port = id
        box(socket, x, 7)
        element('span', '', socket).textContent = name
        anchors.set(id, { x, y: 7, id })
      })
    }
    for (const p of session.state.ui.panels) {
      const v = library.get(p.panel)
      const node = element('div', 'layout-panel', world)
      node.dataset.layoutId = p.id
      box(node, p.left * 5.08, virtual().top(p.row), v.hp * 5.08, v.u * height3 / 3)
      element('strong', '', node).textContent = v.model.id.slice(5).toUpperCase()
      element('span', '', node).textContent = document.documentElement.lang === 'ja' ? '配置専用' : 'Layout only'
      element('small', '', node).textContent = v.hp + ' HP · ' + v.u + 'U'
    }
    for (const row of rows) {
      const guide = element('div', 'row-guide', world)
      guide.dataset.units = row.u
      box(guide, 0, row.top, row.hp * 5.08, row.h)
    }
    for (const module of rack.sound.modules) {
      const { face, placement, x, y } = frame.panels.get(module.id)
      const node = element('div', 'face', world)
      node.dataset.instance = module.id
      if (placement) {
        faces.set(module.id, { node, placement, x, y })
        node.classList.add(placement.locked ? 'locked' : 'movable')
        node.tabIndex = -1
        node.setAttribute('role', 'group')
        node.ariaLabel = module.id + (placement.locked ? ' · locked' : ' · drag to move')
      }
      box(node, x, y, face.w, face.h)
      const img = element('img', '', node)
      img.src = '/playground' + face.asset.path
      img.alt = module.model + ' · ' + module.id
      for (const [sx, sy] of face.screws) {
        const screw = element('span', 'screw', node)
        screw.dataset.state = 'decorative'
        box(screw, sx, sy)
      }
      for (const part of panelParts(index, module)) {
        const item = hardware(node, module, part, !!placement)
        items.set(item.hit, item)
        if (part.spec?.direction) anchors.set(part.address, {
          x: x + part.x, y: y + part.y, id: part.address, audio: part.spec.kinds[0] === 'audio',
        })
      }
    }
  }

  function highlight(id) {
    if (focused === id) return
    focused = id
    for (const p of ports.values()) p.hit.classList.remove('counterpart')
    wire.highlight(id, ports)
  }

  let painted
  function render({ active, gesture, source: documentSource, ui }) {
    const layout = diagram ? [active.layout?.diagram, active.layout?.rack.placements.map(p => p.locked)] : active.layout?.rack
    const key = JSON.stringify([active.version, layout, !diagram && [ui.positions, ui.panels, ui.pattern, ui.origin, ui.guides], active.sound.modules.map(m =>
      [m.id, m.variant, m.revision, m.variantRevision, m.dspRevision])])
    // Each open owns a distinct source, retained through edits and history.
    // A cable-only edit redraws the routes without replacing focused
    // sockets or resetting the camera. Opening a document restores its view.
    if (key !== topology || documentSource !== source) {
      source = documentSource
      topology = key
      mount(active)
    }
    const next = JSON.stringify([active.sound.cables, active.sound.monitor])
    if (previousEdges !== next) {
      previousEdges = next
      connections(ports, active.sound.cables, active.sound.monitor)
      wire.render(active.sound.cables)
      painted = null
      focused = undefined
      highlight(session.state.selection)
    }
    if (ui && ui !== painted) {
      wire.paint(ui)
      for (const [id, { node }] of faces) node.classList.toggle('outputs-muted', ui.muted.includes(id))
      painted = ui
    }
    for (const item of items.values()) {
      if (item.part.group !== 'params') continue
      const { part, module } = item
      const live = gesture?.kind === 'parameter' && gesture.id === module && gesture.key === part.id
      const value = live ? gesture.value : active.sound.modules.find(m => m.id === module).params[part.id]
      if (value !== item.value) position(item, value)
    }
  }
  // Keep the world origin fixed throughout the preview. Move real faces
  // and their cable anchors together without remounting a single control.
  function previewLayout(layout, moving) {
    world.classList.toggle('placing', !!moving)
    const moved = new Set()
    for (const [id, panel] of faces) {
      const { node, placement } = panel
      const origin = frame.panels.get(id)
      const pos = layout?.positions?.find(p => p.id === id)
      const p = layout?.placements?.find(p => p.id === id) ?? placement
      const virtualPos = layout?.virtual?.[id] ?? session.state.ui.positions[id]
      const x = diagram ? (pos ? pos.x - frame.left : origin.x) : (virtualPos?.left ?? p.left) * 5.08
      const y = diagram ? (pos ? pos.y - frame.top : origin.y) : virtualPos ? virtual().top(virtualPos.row) : rows.find(r => r.id === p.row).top
      const changed = x !== origin.x || y !== origin.y
      node.classList.toggle('ghost', moving === id)
      node.classList.toggle('shifted', changed && moving !== id)
      if (panel.x === x && panel.y === y) continue
      const u = diagram ? 'px' : 'em'
      node.style.transform = changed ? 'translate(' + (x - origin.x) + u + ',' + (y - origin.y) + u + ')' : ''
      panel.x = x
      panel.y = y
    }
    for (const [address, { module, part }] of ports) {
      const face = faces.get(module)
      if (!face) continue
      const anchor = anchors.get(address)
      const x = face.x + (anchor.dx ?? part.x), y = face.y + (anchor.dy ?? part.y)
      if (anchor.x === x && anchor.y === y) continue
      moved.add(anchor)
      Object.assign(anchor, { x, y })
    }
    wire.reposition(moved)
  }

  const onStage = point => stage.contains(document.elementFromPoint(point.x, point.y))
  function offset(point, id) {
    const panel = faces.get(id)
    if (!diagram) {
      return (point.x - panel.node.getBoundingClientRect().x) / (camera.zoom * unit * 5.08)
    }
    const rect = panel.node.getBoundingClientRect()
    return { x: (point.x - rect.x) / camera.zoom, y: (point.y - rect.y) / camera.zoom }
  }
  // Capture once, before the sheet covers the invocation point. Header and
  // keyboard invocations use the first visible HP in the centre row.
  function addPoint(point) {
    if (diagram) return
    const rect = world.getBoundingClientRect(), scale = camera.zoom * unit
    const bounds = stage.getBoundingClientRect(), v = viewport()
    const x = point?.x ?? (bounds.left + v.cx - v.width / 2)
    const y = point?.y ?? (bounds.top + v.cy)
    const level = (y - rect.top) / scale
    const distance = row => Math.max(0, row.top - level, level - row.top - row.h)
    const ordered = [...rows].sort((a, b) => distance(a) - distance(b))
    return { point, rows: ordered, index: virtual().rowAt(level), left: (x - rect.left) / (scale * 5.08) }
  }
  function slot(point, offset, id) {
    const rect = world.getBoundingClientRect(), scale = camera.zoom * unit
    if (diagram) return onStage(point) ? {
      x: Math.round((point.x - rect.x) / scale - offset.x + frame.left),
      y: Math.round((point.y - rect.y) / scale - offset.y + frame.top),
    } : null
    const y = (point.y - rect.y) / scale
    const row = rows.find(r => y >= r.top && y <= r.top + r.h)
    if (!onStage(point)) return null
    const ui = session.state.ui
    const index = virtual().rowAt(y)
    const hp = frame.panels.get(id)?.face.hp ?? 0
    const raw = (point.x - rect.x) / (scale * 5.08) - offset
    const left = ui.guides.length ? snap(ui, raw, hp) : raw
    if (!row || left < -.5 || left + hp > row.hp + .5 || ui.positions[id] || ui.panels.length) {
      if (units(ui, index) !== 3 || y > virtual().top(index) + height3) return null
      return { virtual: true, row: index, left: Math.round(left) }
    }
    return { row: row.id, left }
  }
  function viewport() {
    const w = stage.clientWidth, h = stage.clientHeight
    if (stage.parentNode.classList.contains('split')) {
      return { cx: w / 2, cy: h / 2, width: Math.max(1, w - 24), height: Math.max(1, h - 40) }
    }
    const height = document.body.clientHeight
    const side = height <= 510, compact = w <= 309
    const top = side ? 10 : w <= 980 ? 126 : 74
    const bottom = side && height > 360 && !compact ? 12 : 74
    const left = side ? (compact ? 62 : 100) : 12
    const right = side && !compact ? 90 : 12
    return { cx: (w + left - right) / 2, cy: (h + top - bottom) / 2,
      width: w - left - right, height: h - top - bottom }
  }
  const floor = () => diagram ? limits.minZoom : Math.min(limits.minZoom,
    Math.max(.00001, Math.min(viewport().width / (width - frame.minX), viewport().height / (height - frame.minY + 5)) / unit))
  function set({ zoom, panX, panY }, fitted = false, persist = false) {
    const { cx, cy } = viewport()
    const range = diagram ? limits.coordinate : 1600000
    const bound = n => clamp(n, -range, range)
    camera = { zoom: clamp(zoom, floor(), limits.maxZoom), panX: bound(panX), panY: bound(panY) }
    views.set(source, { fitted, camera })
    const scale = camera.zoom * unit
    const x = cx + (camera.panX - width / 2) * scale, y = cy + (camera.panY - height / 2) * scale
    if (drawRails && session.state.mode === 'physical') {
      drawRails(session.state.ui, height3, x, y, scale)
      if (session.state.ui.panels.length) for (const panel of world.querySelectorAll('.layout-panel'))
        panel.classList.toggle('overview', scale < 1.5)
    }
    world.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + scale / (diagram ? 1 : 10) + ')'
    if (world.id === 'world') showScale()
    if (persist) persistCamera()
  }
  function showScale() {
    byId('scale').textContent = (camera.zoom < .01 ? Number((camera.zoom * 100).toPrecision(2)) : Math.round(camera.zoom * 100)) + '%'
  }
  // The v3 export can only store engine-range cameras. Keep wider views
  // local to the open document and never replace them with a clamped pan.
  function storable(value) {
    return value.zoom >= limits.minZoom && Math.max(Math.abs(value.panX), Math.abs(value.panY)) <= limits.coordinate
  }
  function saveCamera(value) {
    if (storable(value)) session.camera(name, value)
  }
  function persistCamera() {
    if (session.state.mode === 'physical') {
      const saved = session.state.active.layout.cameras[name]
      if (saved.zoom !== camera.zoom || saved.panX !== camera.panX || saved.panY !== camera.panY)
        saveCamera(camera)
    }
  }
  function fittedCamera(bounds) {
    const v = viewport()
    const { minX = 0, minY = 0 } = bounds
    const zoom = Math.min(v.width / (bounds.width - minX), v.height / (bounds.height - minY + 5)) / unit
    return { zoom: clamp(zoom, diagram ? limits.minZoom : .00001, limits.maxZoom), panX: -minX / 2, panY: -minY / 2 }
  }
  function fit(persist = false) {
    set(fittedCamera(frame), true, persist)
  }

  // The editor persists before publishing an accepted edit. Cache only
  // measured bounds by history depth so Undo/Redo can project the destination
  // camera before that single write. Never carry pan across a file boundary.
  const frames = []
  let depth, revision
  function remember(state) {
    if (state.revision === revision) return
    revision = state.revision
    if (depth === limits.undo && state.undoDepth === depth) frames.shift()
    depth = state.undoDepth
    frames.length = depth + state.redoDepth + 1
    frames[depth] = frame
  }
  function prepare(action, dragging = false) {
    if (action.type === 'presentation') {
      if (diagram) return
      const ui = session.state.ui
      if (['positions', 'panels', 'origin', 'pattern'].every(key => JSON.stringify(ui[key]) === JSON.stringify(action.ui[key]))) return
    } else if (!['move', 'position', 'add', 'duplicate', 'remove', 'addRow', 'undo', 'redo'].includes(action.type)) return
    const { active, mode } = session.state
    if (mode !== 'physical') return
    const destination = action.type === 'undo' ? frames[depth - 1] : action.type === 'redo' ? frames[depth + 1]
      : action.type === 'presentation' ? measure(active, action.ui) : measure(reduce(active, action))
    if (!destination || destination.source !== source || destination === frame) return
    const previous = active.layout.cameras[name]
    const next = views.get(source).fitted ? fittedCamera(destination)
      : rebase(destination, ['move', 'position'].includes(action.type) ? action.id : null, dragging)
    if (next.zoom === previous.zoom && next.panX === previous.panX && next.panY === previous.panY) return
    saveCamera(next)
    return () => session.camera(name, previous)
  }
  function rebase(destination, target, dragging) {
    // Pan is relative to the centre of the occupied rack. Compensate for
    // changes to the bounds to keep the preview under the releasing finger.
    const { zoom } = camera
    const panX = camera.panX + (destination.width - width) / 2 + (diagram ? destination.left - frame.left : 0)
    const panY = camera.panY + (destination.height - height) / 2 + (diagram ? destination.top - frame.top : 0)
    if (dragging) return { zoom, panX, panY }
    const v = viewport()
    let nearest, distance = Infinity
    for (const [id, { x, y, face }] of destination.panels) {
      const dx = x + face.w / 2 + panX - destination.width / 2
      const dy = y + face.h / 2 + panY - destination.height / 2
      if (target && target !== id) continue
      const old = frame.panels.get(id)
      const moved = !old || old.x !== x || old.y !== y
      const d = Math.hypot(dx, dy)
      if (!nearest || (moved && !nearest.moved) || (moved === nearest.moved && d < distance)) {
        nearest = { dx, dy, moved }
        distance = d
      }
    }
    const scale = zoom * unit
    if (nearest && Math.abs(nearest.dx) * scale <= v.width / 2 && Math.abs(nearest.dy) * scale <= v.height / 2)
      return { zoom, panX, panY }
    // An inverse move can take the last visible panel out of the viewport.
    // Follow it at the same zoom. Empty racks centre the empty-state prompt.
    return { zoom, panX: nearest ? panX - nearest.dx : 0, panY: nearest ? panY - nearest.dy : 0 }
  }
  // Map the old centroid to the new one, including when zoom is clamped.
  function navigate(dx, dy, factor = 1, anchor, persist = true) {
    const { cx, cy } = viewport()
    const rect = stage.getBoundingClientRect()
    const zoom = clamp(camera.zoom * factor, floor(), limits.maxZoom)
    const k = (1 / zoom - 1 / camera.zoom) / unit
    set({ zoom,
      panX: camera.panX + dx / (unit * zoom) + (anchor ? (anchor.x - rect.x - cx) * k : 0),
      panY: camera.panY + dy / (unit * zoom) + (anchor ? (anchor.y - rect.y - cy) * k : 0),
    }, false, persist)
  }
  // Keep auto-pan out of the acknowledged document until a real drop.
  function edgeScroll({ x, y }, placing = false) {
    const r = stage.getBoundingClientRect(), w = world.getBoundingClientRect()
    const step = (p, lo, hi, start, end) => {
      if (p < lo + 24) return Math.min(8, Math.max(0, lo + 24 - start))
      if (p > hi - 24) return -Math.min(8, Math.max(0, end - hi + 24))
      return 0
    }
    if (placing) {
      const dx = step(x, r.left, r.right, -Infinity, Infinity)
      const dy = step(y, r.top, r.bottom, -Infinity, Infinity)
      if (!dx && !dy) return false
      navigate(dx, dy, 1, undefined, false)
      return true
    }
    const dx = step(x, r.left, r.right, w.left, placing ? w.left + Math.max(width, ...rows.map(r => r.hp * 5.08)) * camera.zoom * unit : w.right)
    const dy = step(y, r.top, r.bottom, w.top, w.bottom)
    if (Math.max(Math.abs(dx), Math.abs(dy)) < .1) return false
    navigate(dx, dy, 1, undefined, false)
    return true
  }
  function reveal(hit, enlarge = false) {
    if (!enlarge && revealed?.hit === hit && revealed.camera === camera) return
    const rect = hit.getBoundingClientRect(), bounds = stage.getBoundingClientRect(), v = viewport()
    const dx = bounds.x + v.cx - rect.x - rect.width / 2, dy = bounds.y + v.cy - rect.y - rect.height / 2
    if (enlarge || Math.abs(dx) + rect.width / 2 > v.width / 2 || Math.abs(dy) + rect.height / 2 > v.height / 2) {
      navigate(dx, dy, enlarge ? Math.max(1, 48 / Math.min(rect.width, rect.height)) : 1, { x: rect.x + rect.width / 2, y: rect.y + rect.height / 2 })
    }
    revealed = { hit, camera }
  }
  function mark(item) {
    if (marked === item) return
    marked?.hit.classList.remove('selected')
    marked = item
    marked?.hit.classList.add('selected')
  }
  function activate() {
    showScale()
    if (views.get(source)?.fitted) persistCamera()
  }
  function resize() {
    if (views.get(source)?.fitted) fit(true)
    else set(camera)
  }
  return { items, ports, world, pane: stage, render, remember, prepare, resize, activate, mark, highlight, offset, addPoint, slot, onStage, previewLayout, navigate, fit, reveal, edgeScroll,
    get initialized() { return !!frame },
    get revision() { return revision },
    get wire() { return wire },
    face: id => faces.get(id)?.node,
    snapshot: () => ({ name, ...views.get(source) }),
    restore: (saved, persist) => saved.fitted ? fit(persist) : set(saved.camera, false, persist),
    saveCamera: () => saveCamera(camera),
    actual: () => set({ ...camera, zoom: 1 }, false, true) }
}
