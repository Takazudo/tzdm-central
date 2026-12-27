import { descriptor, limits } from '@tzdm/contracts/rack-v3'
import { panelParts } from '@tzdm/editor/commands'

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

function drawCables(world, cables, anchors, width, height) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg')
  svg.setAttribute('viewBox', '0 0 ' + width + ' ' + height)
  svg.setAttribute('class', 'wire')
  svg.setAttribute('aria-hidden', 'true')
  function draw(kind, attributes) {
    const shape = document.createElementNS(svg.namespaceURI, kind)
    for (const [key, value] of Object.entries(attributes)) shape.setAttribute(key, value)
    svg.append(shape)
  }
  for (const { from, to } of cables) {
    const a = anchors.get(from), b = anchors.get(to)
    const slack = Math.max(a.y, b.y) + Math.min(22, 5 + Math.abs(b.x - a.x) / 4)
    const d = ['M', a.x, a.y, 'C', a.x, slack, b.x, slack, b.x, b.y].join(' ')
    const color = a.audio ? '#ffa447' : '#43e5bc'
    draw('path', { d, fill: 'none', stroke: '#111620', 'stroke-width': 2.25 })
    draw('path', { d, fill: 'none', stroke: color, 'stroke-width': 1.25 })
    for (const p of [a, b]) {
      draw('circle', { cx: p.x, cy: p.y, r: 2.55, fill: '#26272a', stroke: color, 'stroke-width': .75, 'data-plug': p.id })
      draw('circle', { cx: p.x, cy: p.y, r: 1, fill: color })
    }
  }
  world.append(svg)
}

// World coordinates are front-view millimetres. Draw at 10 CSS px/mm, then
// transform the entire layer so cables, caps and hit targets cannot diverge.
export function rackView(session, index) {
  const stage = byId('stage'), world = byId('world')
  const items = new Map()
  // The editor retains the source object across history. Fit follows the
  // viewport for that document only. A v3 file stores a numeric snapshot.
  const views = new WeakMap()
  let width, height, topology, source, camera
  function mount(rack) {
    world.replaceChildren()
    items.clear()
    const anchors = new Map()
    const rail = rack.sound.cables.some(c => c.from.startsWith('@test.'))
    width = rail ? 122 : 0
    height = 0
    if (rail) {
      const strip = element('div', 'rail', world)
      Object.keys(descriptor.sources).forEach((id, i) => {
        const x = [6, 40, 73, 102][i]
        const socket = element('span', 'origin', strip)
        socket.dataset.port = id
        box(socket, x, 7)
        element('span', '', socket).textContent = id.slice(6).toUpperCase()
        anchors.set(id, { x, y: 7, id })
      })
    }
    let next = 0
    const layout = rack.layout?.rack
    for (const module of rack.sound.modules) {
      const face = index.faces[module.variant]
      const placement = layout?.placements.find(p => p.id === module.id)
      const row = layout?.rows.findIndex(r => r.id === placement.row) ?? 0
      const x = (placement?.left ?? next) * 5.08
      const y = (rail ? 16 : 0) + row * (face.h + 12)
      next += face.hp
      width = Math.max(width, x + face.w)
      height = Math.max(height, y + face.h)
      const node = element('div', 'face', world)
      node.dataset.instance = module.id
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
        const item = hardware(node, module, part, !!layout)
        items.set(item.hit, item)
        if (part.spec?.direction) anchors.set(part.address, {
          x: x + part.x, y: y + part.y, id: part.address, audio: part.spec.kinds[0] === 'audio',
        })
      }
    }
    if (!width) {
      width = 60
      height = 12
      element('div', 'empty', world).textContent = 'Empty rack · Choose a lesson'
    }
    box(world, 0, 0, width, height)
    drawCables(world, rack.sound.cables, anchors, width, height)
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
      [m.id, m.variant, m.revision, m.variantRevision, m.dspRevision]), active.sound.cables])
    // Each open owns a distinct source, retained through edits and history.
    // Restore its camera even when the panels and cables match exactly.
    if (key !== topology || documentSource !== source) {
      source = documentSource
      topology = key
      mount(active)
    }
    for (const item of items.values()) {
      if (item.part.group !== 'params') continue
      const { part, module } = item
      const live = gesture?.kind === 'parameter' && gesture.id === module && gesture.key === part.id
      const value = live ? gesture.value : active.sound.modules.find(m => m.id === module).params[part.id]
      if (value !== item.value) position(item, value)
    }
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
  function fit(persist = false) {
    const v = viewport()
    set({ zoom: Math.min(v.width / width, v.height / (height + 5)) / 4.5, panX: 0, panY: 0 }, true, persist)
  }
  // Map the old centroid to the new one, including when zoom is clamped.
  function navigate(dx, dy, factor = 1, anchor) {
    const { cx, cy } = viewport()
    const rect = stage.getBoundingClientRect()
    const zoom = clamp(camera.zoom * factor, limits.minZoom, limits.maxZoom)
    const k = (1 / zoom - 1 / camera.zoom) / 4.5
    set({ zoom,
      panX: camera.panX + dx / (4.5 * zoom) + (anchor ? (anchor.x - rect.x - cx) * k : 0),
      panY: camera.panY + dy / (4.5 * zoom) + (anchor ? (anchor.y - rect.y - cy) * k : 0),
    }, false, true)
  }
  function reveal(hit, enlarge = false) {
    const rect = hit.getBoundingClientRect(), bounds = stage.getBoundingClientRect(), v = viewport()
    const dx = bounds.x + v.cx - rect.x - rect.width / 2, dy = bounds.y + v.cy - rect.y - rect.height / 2
    if (enlarge || Math.abs(dx) + rect.width / 2 > v.width / 2 || Math.abs(dy) + rect.height / 2 > v.height / 2) {
      navigate(dx, dy, enlarge ? Math.max(1, 48 / rect.width) : 1, { x: rect.x + rect.width / 2, y: rect.y + rect.height / 2 })
    }
  }
  new ResizeObserver(() => views.get(source).fitted ? fit(true) : set(camera)).observe(stage)
  return { items, render, navigate, fit, reveal, actual: () => set({ ...camera, zoom: 1 }, false, true) }
}
