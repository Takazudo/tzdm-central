import { descriptor } from '@tzdm/contracts/rack-v3'
import { panelParts } from '@tzdm/editor/commands'

// The codec initially spaces instances 360 × 320 apart. Use its coordinates
// directly, even when an imported node is left of or above the origin.
const width = 296, header = 34, setting = 25, socket = 46, pin = 21
const testWidth = 160
const px = n => n + 'px'
function element(parent, tag, name, text = '') {
  const node = document.createElement(tag)
  node.className = name
  node.textContent = text
  parent.append(node)
  return node
}
function place(node, x, y, w, h) {
  Object.assign(node.style, { left: px(x), top: px(y), width: px(w), height: px(h) })
}

export function revision(m) {
  return m.variant + ' · panel ' + m.variantRevision + ' · model ' + m.revision + ' · DSP ' + m.dspRevision
}

export function nominal({ kinds, nominalV, response }, compact = false) {
  const roles = compact && kinds.length === 4 ? 'all roles' : kinds.join('/').toUpperCase()
  const range = nominalV ? (nominalV[0] === -nominalV[1] ? '±' + nominalV[1] :
    nominalV.map(v => Number(v.toPrecision(compact ? 3 : 5))).join('…')) + ' V'
    : response?.limitV ? '±' + response.limitV + ' V limit'
    : response?.voltsPerOctave ? response.voltsPerOctave + ' V/oct'
    : response?.highV ? response.lowV + '/' + response.highV + ' V' + (compact ? '' : ' thresholds')
    : response?.voltsPerUnit ? response.voltsPerUnit + ' V/unit'
    : response?.octavesPerVolt ? (response.scales ? '×' + 2 ** response.octavesPerVolt + ' per V' : response.octavesPerVolt + ' oct/V')
    : response?.dutyPerVolt ? response.dutyPerVolt * 100 + ' %/V'
    : compact ? 'range n/a' : 'range unspecified'
  return roles + ' · ' + range + (!compact && response?.provisional ? ' · provisional' : '')
}

function rows(parts) {
  const inputs = parts.filter(p => p.spec?.direction === 'in')
  const outputs = parts.filter(p => p.spec?.direction === 'out')
  const params = parts.filter(p => p.group === 'params' || p.state === 'fixed')
  const other = parts.filter(p => !p.enabled && p.state !== 'fixed')
  const top = header + params.length * setting
  const bottom = top + Math.max(inputs.length, outputs.length) * socket
  const h = bottom + Math.ceil(other.length / 8) * pin + 4
  return { inputs, outputs, params, other, top, bottom, h }
}

export function diagramFrame(rack, index, source) {
  const panels = new Map()
  const positions = rack.layout?.diagram.positions ?? rack.view?.positions
  for (const [i, m] of rack.sound.modules.entries()) {
    const { x, y } = positions?.find(p => p.id === m.id) ?? { x: i % 4 * 360, y: Math.floor(i / 4) * 320 }
    const placement = rack.layout?.rack.placements.find(p => p.id === m.id)
    const layout = rows(panelParts(index, m))
    panels.set(m.id, { x, y, placement, layout, face: { w: width, h: layout.h } })
  }
  const nodes = [...panels.values()]
  const left = nodes.length ? Math.min(...nodes.map(n => n.x)) - testWidth - 96 : 0
  const top = nodes.length ? Math.min(...nodes.map(n => n.y)) - 28 : 0
  let w = 360, h = nodes.length ? 270 : 50
  for (const p of nodes) {
    p.x -= left
    p.y -= top
    w = Math.max(w, p.x + width + 36)
    h = Math.max(h, p.y + p.face.h + 28)
  }
  return { source, left, top, panels, rows: [], width: w, height: h }
}

function port(parent, part, label, module, items, anchors, x, y, w) {
  const { direction, kinds } = part.spec
  const out = direction === 'out'
  const hit = element(parent, 'button', 'hit jack ' + direction)
  hit.dataset.port = part.address
  if (part.ref) hit.dataset.ref = part.ref
  hit.dataset.state = part.state ?? 'editable'
  const side = out ? w : 0
  place(hit, side, y, 28, 32)
  const copy = element(hit, 'span', 'jack-copy')
  const name = part.spec.follows ? part.id.toUpperCase().replaceAll('-', ' ') : part.spec.label ?? part.name
  const title = name.split(' ').includes(direction.toUpperCase()) ? name : name + ' · ' + direction.toUpperCase()
  element(copy, 'b', '', [part.ref, title].filter(Boolean).join(' · '))
  element(copy, 'span', 'rating', nominal(part.spec, true))
  const peer = element(copy, 'span', 'peer')
  const meter = element(copy, 'span', 'volts', 'stopped')
  const reason = direction.toUpperCase()
  items.set(hit, { module, part, label, hit, reason, peer, meter })
  anchors.set(part.address, { x: x + side, y: parseFloat(parent.style.top) + y, dx: side, dy: y,
    id: part.address, audio: kinds[0] === 'audio' })
}

export function mountDiagram(world, frame, rack, items, anchors, faces) {
  if (!frame.panels.size) return
  const strip = element(world, 'div', 'block test-node')
  place(strip, 28, 28, testWidth, header + socket * 4 + 4)
  element(strip, 'strong', 'node-head', 'TEST · OUT')
  Object.entries(descriptor.sources).forEach(([address, spec], i) => {
    const name = address.slice(6).toUpperCase()
    port(strip, { address, name, spec }, 'Test · ' + name, descriptor.testId, items, anchors,
      28, header + (i + .5) * socket, testWidth)
  })
  for (const m of rack.sound.modules) {
    const { x, y, placement, layout } = frame.panels.get(m.id)
    const node = element(world, 'div', 'face block')
    node.dataset.instance = m.id
    node.setAttribute('role', 'group')
    node.ariaLabel = m.id + ' · ' + revision(m)
    place(node, x, y, width, layout.h)
    const head = element(node, 'button', 'node-head')
    const family = m.model.slice(5).toUpperCase()
    head.title = revision(m)
    head.ariaLabel = m.id + ' · module actions · ' + revision(m)
    element(head, 'strong', '', family)
    element(head, 'span', '', m.id)
    element(head, 'small', '', placement?.locked ? 'Locked' : m.variant.split('-').at(-1).toUpperCase() + ' ···')
    if (placement) {
      node.classList.add(placement.locked ? 'locked' : 'movable')
      faces.set(m.id, { node, placement, x, y })
    }
    const label = p => [m.id, p.spec?.label ?? p.name, p.ref].join(' · ')
    layout.params.forEach((part, i) => {
      const hit = element(node, 'button', 'hit prop')
      hit.dataset.ref = part.ref
      hit.dataset.state = part.state
      place(hit, 6, header + i * setting, width - 12, setting - 1)
      element(hit, 'span', '', part.ref + ' · ' + (part.spec?.label ?? part.name))
      const value = element(hit, 'b', '')
      const param = !!placement && part.group === 'params'
      const reason = part.state === 'fixed' ? 'Fixed ' + String(part.value).toUpperCase() : param ? '' : 'Legacy playback'
      value.textContent = reason
      hit.ariaLabel = [label(part), reason].filter(Boolean).join(' · ')
      if (param) {
        hit.dataset.param = part.address
        hit.setAttribute('role', 'slider')
        hit.setAttribute('aria-orientation', 'vertical')
        hit.ariaValueMin = part.spec.min
        hit.ariaValueMax = part.spec.max
        hit.setAttribute('aria-haspopup', 'dialog')
        hit.title = part.address + ' · ' + (part.spec.values?.join(' / ') ?? part.spec.min + '…' + part.spec.max + ' ' + part.spec.unit + ' · default ' + part.spec.default)
      }
      items.set(hit, { module: m.id, hit, part, param, label: label(part), reason, display: value })
    })
    for (const list of [layout.inputs, layout.outputs]) list.forEach((p, i) =>
      port(node, p, label(p), m.id, items, anchors, x, layout.top + (i + .5) * socket, width))
    layout.other.forEach((part, i) => {
      const hit = element(node, 'button', 'hit inactive', part.ref)
      place(hit, 8 + i % 8 * 35, layout.bottom + Math.floor(i / 8) * pin, 33, pin - 1)
      hit.dataset.ref = part.ref
      hit.dataset.state = part.state
      if (part.kind === 'in' || part.kind === 'out') hit.classList.add(part.kind)
      const reason = 'Unavailable · ' + part.reason
      hit.title = hit.ariaLabel = label(part) + ' · ' + reason
      items.set(hit, { module: m.id, part, hit, label: label(part), reason })
    })
  }
}

// Trace voltage dependencies, not just the module graph. In particular the
// two B-MULT banks are independent when B has a plug, even one carrying 0 V.
export function connections(ports, cables, monitor) {
  const peers = new Map()
  for (const { from, to } of cables) {
    peers.set(from, to)
    peers.set(to, from)
  }
  const upstream = new Map()
  for (const [id, { part, module }] of ports) {
    const { direction, follows, normalFrom } = part.spec
    const input = peers.get(id) ?? (normalFrom && module + '.' + normalFrom)
    upstream.set(id, direction === 'in' ? [input] : follows ? [module + '.' + follows] :
      [...ports].filter(([, p]) => p.module === module && p.part.spec.direction === 'in').map(([k]) => k))
  }
  function cycle(id) {
    const queue = new Set(upstream.get(id))
    for (const k of queue) {
      if (k === id) return true
      for (const p of upstream.get(k) ?? []) queue.add(p)
    }
    return false
  }
  for (const [id, item] of ports) {
    const { part, label, reason, hit, peer, module } = item
    const { direction, normalFrom, normalV } = part.spec
    const to = peers.get(id)
    const normal = normalFrom && module + '.' + normalFrom
    const loop = cycle(id)
    const text = to ? (direction === 'out' ? '→ ' : '← ') + to
      : normal ? '← normal ' + normalFrom : normalV !== undefined ? 'normal ' + normalV + ' V' : 'Free'
    if (peer) {
      peer.textContent = (loop ? '↻ ' : '') + (monitor === id ? '◉ ' : '') + text
      hit.classList.toggle('normal', !!normal && !to)
    }
    hit.classList.toggle('occupied', !!to)
    item.loop = loop
    hit.title = hit.ariaLabel = [label, reason, id, nominal(part.spec), text, loop && 'Feedback cycle', monitor === id && 'Monitor tap'].filter(Boolean).join(' · ')
  }
}

// Keep leads in the gutters between nodes. For backwards, self or long
// routes, look for the nearest clear horizontal lane above or below a node.
export function routeDiagram(frame) {
  const panels = [...frame.panels.values()]
  return (a, b) => {
    const offset = 20 + Math.round(a.dy / socket) % 3 * 6
    const left = a.x + offset, right = b.x - 20
    const between = panels.filter(p => p.x < Math.max(left, right) && p.x + width > Math.min(left, right))
    let lane = (a.y + b.y) / 2
    const clear = y => between.every(p => y < p.y - 6 || y > p.y + p.face.h + 6)
    if (!clear(lane)) {
      const candidates = between.flatMap(p => [p.y - 13, p.y + p.face.h + 13])
      lane = candidates.filter(clear).sort((x, y) => Math.abs(x - lane) - Math.abs(y - lane))[0]
    }
    if (!between.length && a.x < b.x)
      return ['M', a.x, a.y, 'H', left, 'V', b.y, 'H', b.x].join(' ')
    return ['M', a.x, a.y, 'H', left, 'V', lane, 'H', right, 'V', b.y, 'H', b.x].join(' ')
  }
}
