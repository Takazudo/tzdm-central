import { descriptor, limits } from '@tzdm/contracts/rack-v3'
import { wiring } from './wire.mjs'
import { panelParts, reduce } from '@tzdm/editor/commands'

export const byId = id => document.getElementById(id)
export const clamp = (value, min, max) => Math.max(min, Math.min(max, value))
export const valueText = (value, spec) => Number(value.toPrecision(7)) + ' ' + spec.unit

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
  if (motion.axis === 'y') {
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

// World coordinates are front-view millimetres. Draw at 10 CSS px/mm, then
// transform the entire layer so cables, caps and hit targets cannot diverge.
export function rackView(session, index) {
  const stage = byId('stage'), world = byId('world')
  const items = new Map(), ports = new Map()
  // The editor retains the source object across history. Fit follows the
  // viewport for that document only. A v3 file stores a numeric snapshot.
  const views = new WeakMap()
  let width, height, topology, source, camera, wire, connections
  const faces = new Map()
  let rows, anchors
  // Use identical bounds for the displayed rack and its next autosave.
  function measure(rack) {
    const panels = new Map()
    const rail = rack.sound.modules.length > 0
    const compact = rack.sound.modules.reduce((hp, m) => hp + index.faces[m.variant].hp, 0) <= 20
    const stripWidth = compact ? 101.6 : 122
    let width = rail ? stripWidth : 60, height = rail ? 0 : 12
    let next = 0
    const layout = rack.layout?.rack
    let top = 16
    const panelHeight = Object.values(index.faces)[0].h
    const rows = (layout?.rows ?? []).map(row => {
      const h = row.u === 3 ? panelHeight : panelHeight / 3
      const entry = { ...row, top, h }
      top += h + 12
      return entry
    })
    if (rail && rows.length) height = top - 12
    for (const module of rack.sound.modules) {
      const face = index.faces[module.variant]
      const placement = layout?.placements.find(p => p.id === module.id)
      const row = layout?.rows.findIndex(r => r.id === placement.row) ?? 0
      const x = (placement?.left ?? next) * 5.08
      const y = rows[row]?.top ?? 16
      next += face.hp
      width = Math.max(width, x + face.w)
      height = Math.max(height, y + face.h)
      panels.set(module.id, { x, y, face, placement })
    }
    return { width, height, rows, panels, compact, stripWidth, source }
  }
  let frame
  function mount(rack) {
    faces.clear()
    world.replaceChildren()
    items.clear()
    anchors = new Map()
    ports.clear()
    // Keep all four sources reachable, including after the last unplug.
    frame = measure(rack)
    const { compact, stripWidth } = frame
    width = frame.width
    height = frame.height
    rows = frame.rows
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
    if (!frame.panels.size) {
      element('div', 'empty', world).textContent = 'Empty rack · Add a module or choose a lesson'
    }
    box(world, 0, 0, width, height)
    for (const item of items.values()) if (item.hit.dataset.port) ports.set(item.part.address, item)
    wire = wiring(world, anchors, width, height)
    connections = null
    const saved = rack.layout?.cameras.rack
    // Older lessons acquire a placeholder camera during projection. Every
    // supplied v3 camera is explicit, including centred 1×.
    const prior = views.get(source)
    const fitted = prior?.fitted ?? (source.version < 3)
    // Read-only legacy racks have no layout, so their pan is session-only.
    const manual = saved ?? prior?.camera
    if (!fitted && manual) return set(manual)
    fit()
    if (saved) {
      // Publish the measured Fit after the editor finishes opening, so a
      // save or download includes the visible zoom instead of the placeholder.
      const measured = camera
      queueMicrotask(() => {
        if (camera === measured) session.camera('rack', measured)
      })
    }
  }

  function render({ active, gesture, source: documentSource }) {
    const key = JSON.stringify([active.version, active.layout?.rack, active.sound.modules.map(m =>
      [m.id, m.variant, m.revision, m.variantRevision, m.dspRevision])])
    // Each open owns a distinct source, retained through edits and history.
    // A cable-only edit redraws the routes without replacing focused
    // sockets or resetting the camera. Opening a document restores its view.
    if (key !== topology || documentSource !== source) {
      source = documentSource
      topology = key
      mount(active)
    }
    const next = JSON.stringify(active.sound.cables)
    if (connections !== next) {
      connections = next
      wire.render(active.sound.cables)
      for (const [id, item] of ports) {
        const peer = active.sound.cables.find(c => c.from === id || c.to === id)
        item.hit.ariaLabel = [item.label, item.reason, peer ? peer.from + ' → ' + peer.to : 'Free'].join(' · ')
      }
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
      const p = layout?.placements.find(p => p.id === id) ?? placement
      const x = p.left * 5.08, y = rows.find(r => r.id === p.row).top
      const changed = p.left !== placement.left || p.row !== placement.row
      node.classList.toggle('ghost', moving === id)
      node.classList.toggle('shifted', changed && moving !== id)
      if (panel.x === x && panel.y === y) continue
      const origin = frame.panels.get(id)
      node.style.transform = changed ? 'translate(' + (x - origin.x) + 'em,' + (y - origin.y) + 'em)' : ''
      panel.x = x
      panel.y = y
    }
    for (const [address, { module, part }] of ports) {
      const face = faces.get(module)
      if (!face) continue
      const anchor = anchors.get(address)
      const x = face.x + part.x, y = face.y + part.y
      if (anchor.x === x && anchor.y === y) continue
      moved.add(anchor)
      Object.assign(anchor, { x, y })
    }
    wire.reposition(moved)
  }

  const onStage = point => stage.contains(document.elementFromPoint(point.x, point.y))
  function slot(point, offset) {
    const rect = world.getBoundingClientRect(), scale = camera.zoom * 4.5
    const y = (point.y - rect.y) / scale
    const row = rows.find(r => y >= r.top && y <= r.top + r.h)
    if (!row || !onStage(point)) return null
    return { row: row.id, left: (point.x - rect.x) / (scale * 5.08) - offset }
  }
  function viewport() {
    const w = stage.clientWidth, h = stage.clientHeight
    const side = matchMedia('(max-height: 510px)').matches
    const narrow = matchMedia('(max-width: 980px)').matches
    const top = side ? 10 : narrow ? 126 : 74
    const bottom = side && innerHeight > 360 ? 12 : 74
    const left = side ? 100 : 12, right = side ? 90 : 12
    return { cx: (w + left - right) / 2, cy: (h + top - bottom) / 2,
      width: w - left - right, height: h - top - bottom }
  }
  function set({ zoom, panX, panY }, fitted = false, persist = false) {
    const { cx, cy } = viewport()
    const bound = n => clamp(n, -limits.coordinate, limits.coordinate)
    camera = { zoom: clamp(zoom, limits.minZoom, limits.maxZoom), panX: bound(panX), panY: bound(panY) }
    views.set(source, { fitted, camera })
    const scale = camera.zoom * 4.5
    const x = cx + (camera.panX - width / 2) * scale, y = cy + (camera.panY - height / 2) * scale
    world.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + scale / 10 + ')'
    byId('scale').textContent = Math.round(camera.zoom * 100) + '%'
    if (persist && session.state.mode === 'physical') session.camera('rack', camera)
  }
  function fittedCamera(bounds) {
    const v = viewport()
    const zoom = Math.min(v.width / bounds.width, v.height / (bounds.height + 5)) / 4.5
    return { zoom: clamp(zoom, limits.minZoom, limits.maxZoom), panX: 0, panY: 0 }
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
    if (!['move', 'add', 'duplicate', 'remove', 'addRow', 'undo', 'redo'].includes(action.type)) return
    const { active, mode } = session.state
    if (mode !== 'physical') return
    const destination = action.type === 'undo' ? frames[depth - 1] : action.type === 'redo' ? frames[depth + 1]
      : measure(reduce(active, action))
    if (!destination || destination.source !== source || destination === frame) return
    const previous = active.layout.cameras.rack
    const next = views.get(source).fitted ? fittedCamera(destination)
      : rebase(destination, action.type === 'move' ? action.id : null, dragging)
    session.camera('rack', next)
    return () => session.camera('rack', previous)
  }
  function rebase(destination, target, dragging) {
    // Pan is relative to the centre of the occupied rack. Compensate for
    // changes to the bounds to keep the preview under the releasing finger.
    const { zoom } = camera
    const panX = camera.panX + (destination.width - width) / 2
    const panY = camera.panY + (destination.height - height) / 2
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
    const scale = zoom * 4.5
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
    const zoom = clamp(camera.zoom * factor, limits.minZoom, limits.maxZoom)
    const k = (1 / zoom - 1 / camera.zoom) / 4.5
    set({ zoom,
      panX: camera.panX + dx / (4.5 * zoom) + (anchor ? (anchor.x - rect.x - cx) * k : 0),
      panY: camera.panY + dy / (4.5 * zoom) + (anchor ? (anchor.y - rect.y - cy) * k : 0),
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
    const dx = step(x, r.left, r.right, w.left, placing ? w.left + Math.max(width, ...rows.map(r => r.hp * 5.08)) * camera.zoom * 4.5 : w.right)
    const dy = step(y, r.top, r.bottom, w.top, w.bottom)
    if (Math.max(Math.abs(dx), Math.abs(dy)) < .1) return false
    navigate(dx, dy, 1, undefined, false)
    return true
  }
  function reveal(hit, enlarge = false) {
    const rect = hit.getBoundingClientRect(), bounds = stage.getBoundingClientRect(), v = viewport()
    const dx = bounds.x + v.cx - rect.x - rect.width / 2, dy = bounds.y + v.cy - rect.y - rect.height / 2
    if (enlarge || Math.abs(dx) + rect.width / 2 > v.width / 2 || Math.abs(dy) + rect.height / 2 > v.height / 2) {
      navigate(dx, dy, enlarge ? Math.max(1, 48 / rect.width) : 1, { x: rect.x + rect.width / 2, y: rect.y + rect.height / 2 })
    }
  }
  new ResizeObserver(() => views.get(source).fitted ? fit(true) : set(camera)).observe(stage)
  return { items, ports, render, remember, prepare, slot, onStage, previewLayout, navigate, fit, reveal, edgeScroll,
    get wire() { return wire },
    snapshot: () => views.get(source),
    restore: saved => saved.fitted ? fit() : set(saved.camera),
    saveCamera: () => session.camera('rack', camera),
    actual: () => set({ ...camera, zoom: 1 }, false, true) }
}
