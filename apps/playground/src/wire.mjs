// All geometry stays in the active view's world coordinates. Only the short
// shoulder and the pointer are measured in screen pixels, after transforms.
function draw(parent, tag, attributes = {}) {
  const node = document.createElementNS('http://www.w3.org/2000/svg', tag)
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value)
  parent.append(node)
  return node
}

function curve(a, b, sag = 50) {
  if (!sag) return `M ${a.x} ${a.y} L ${b.x} ${b.y}`
  const slack = Math.max(a.y, b.y) + Math.min(22, 5 + Math.abs(b.x - a.x) / 4)
  const bend = y => y + (slack - y) * sag / 50
  return ['M', a.x, a.y, 'C', a.x, bend(a.y), b.x, bend(b.y), b.x, b.y].join(' ')
}

function lead(parent, color, route = curve) {
  const outline = draw(parent, 'path', { fill: 'none', stroke: '#111620', 'stroke-width': 2.25 })
  const line = draw(parent, 'path', { fill: 'none', stroke: color, 'stroke-width': 1.25 })
  return { line, update(a, b) {
    const d = route(a, b)
    outline.setAttribute('d', d)
    line.setAttribute('d', d)
  } }
}

export function wiring(world, anchors, width, height, route) {
  const svg = draw(world, 'svg', { viewBox: [0, 0, width, height].join(' '), class: 'wire', 'aria-hidden': true })
  const routes = new Map()
  let moving, previous, sag = 50
  function render(cables) {
    svg.replaceChildren()
    routes.clear()
    if (route) {
      const marker = draw(draw(svg, 'defs'), 'marker', { id: 'arrow', viewBox: '0 0 10 10',
        markerWidth: 5, markerHeight: 5, refX: 17, refY: 5, orient: 'auto' })
      draw(marker, 'path', { d: 'M0 0 L10 5 L0 10Z', fill: 'context-stroke' })
    }
    for (const { id, from, to } of cables) {
      const a = anchors.get(from), b = anchors.get(to)
      const color = a.audio ? '#ffa447' : '#43e5bc'
      const group = draw(svg, 'g', { 'data-cable': id ?? to })
      const path = lead(group, color, route ?? ((a, b) => curve(a, b, sag)))
      if (route) {
        group.classList.add(a.audio ? 'audio-lead' : 'cv-lead')
        path.line.setAttribute('marker-end', 'url(#arrow)')
      }
      path.update(a, b)
      const rings = []
      routes.set(id ?? to, { group, a, b, line: path.line, update() {
        path.update(a, b)
        for (const { circle, p } of rings) {
          circle.setAttribute('cx', p.x)
          circle.setAttribute('cy', p.y)
        }
      } })
      for (const p of [a, b]) {
        const outer = draw(group, 'circle', { cx: p.x, cy: p.y, r: 2.55, fill: '#26272a', stroke: color, 'stroke-width': .75, 'data-plug': p.id })
        const inner = draw(group, 'circle', { cx: p.x, cy: p.y, r: 1, fill: color })
        rings.push({ circle: outer, p }, { circle: inner, p })
      }
    }
  }

  // Called only on pickup, after actual controls and jack faces. Sample
  // arc length from both ends, never the body of a crossing cable.
  function shoulder({ x, y }) {
    if (world.classList.contains('hide-cables')) return
    const matrix = svg.getScreenCTM()
    const scale = matrix.a
    const p = new DOMPoint(x, y).matrixTransform(matrix.inverse())
    const reach = Math.min(28, (route ? 28 : 7) * scale), radius = Math.max(5, (route ? 5 : 1.3) * scale)
    const hits = []
    for (const { a, b, line } of routes.values()) {
      for (const end of [a, b]) {
        if (Math.hypot(p.x - end.x, p.y - end.y) * scale > reach + radius) continue
        const length = line.getTotalLength()
        let distance = Infinity
        for (let i = 0; i <= Math.min(reach, length * scale / 2); i += 2) {
          const q = line.getPointAtLength(end === a ? i / scale : length - i / scale)
          distance = Math.min(distance, Math.hypot(p.x - q.x, p.y - q.y) * scale)
        }
        if (distance <= radius) hits.push({ id: end.id, distance })
      }
    }
    hits.sort((a, b) => a.distance - b.distance)
    return hits.filter(h => h.distance <= hits[0].distance + 1).map(h => h.id)
  }

  function lift(fixed, cable) {
    previous = routes.get(cable?.id)?.group
    previous?.classList.add('lifted')
    const group = draw(svg, 'g', { class: 'tether' })
    const path = lead(group, '#fff7d2', route && ((a, b) => 'M' + a.x + ' ' + a.y + 'L' + b.x + ' ' + b.y))
    const tip = draw(group, 'circle', { r: 2.55, fill: '#fff7d2', stroke: '#17191b', 'stroke-width': .8 })
    moving = group
    return ({ x, y }) => {
      const p = new DOMPoint(x, y).matrixTransform(svg.getScreenCTM().inverse())
      path.update(anchors.get(fixed), p)
      tip.setAttribute('cx', p.x)
      tip.setAttribute('cy', p.y)
    }
  }

  function clear() {
    previous?.classList.remove('lifted')
    moving?.remove()
    moving = previous = null
  }
  function reposition(moved) {
    for (const route of routes.values()) {
      if (moved.has(route.a) || moved.has(route.b)) route.update()
    }
  }
  function highlight(id, ports) {
    for (const { group, a, b } of routes.values()) {
      const active = a.id === id || b.id === id
      group.classList.toggle('traced', active)
      group.classList.toggle('cycle', !!ports.get(b.id)?.loop)
      if (active) {
        ports.get(a.id === id ? b.id : a.id).hit.classList.add('counterpart')
      }
    }
  }
  function paint(ui) {
    sag = ui.defaults.sag
    for (const [id, edge] of routes) {
      const color = ui.cables[id] ?? ''
      edge.group.style.opacity = route ? '' : ui.defaults.opacity / 100
      edge.line.style.stroke = color
      for (const ring of edge.group.querySelectorAll('circle')) {
        if (ring.hasAttribute('data-plug')) ring.style.stroke = color
        else ring.style.fill = color
      }
      if (!route) edge.update()
    }
  }
  function cableAt(point) {
    if (world.classList.contains('hide-cables')) return
    const matrix = svg.getScreenCTM()
    const local = new DOMPoint(point.x, point.y).matrixTransform(matrix.inverse())
    for (const [id, { line }] of [...routes].reverse()) {
      if (line.isPointInStroke(local)) return id
    }
  }
  return { render, paint, cableAt, shoulder, lift, clear, reposition, highlight }
}
