import { models } from './models.mjs'
import { descriptor } from '@tzdm/contracts/rack-v3'

export const panels = new Map(Object.entries(models).flatMap(([code, model]) =>
  model.panels.map(panel => [panel.id, { ...panel, model, code }])))
const mod = (n, length) => ((n % length) + length) % length
export const units = (ui, row) => ui.pattern[mod(row - ui.origin, ui.pattern.length)]
export function grid(ui, height) {
  const sizes = ui.pattern.map((_, row) => height * units(ui, row) / 3 + 12)
  const period = sizes.reduce((sum, n) => sum + n, 0)
  const count = sizes.length
  const top = row => 16 + Math.floor(row / count) * period +
    sizes.slice(0, mod(row, count)).reduce((sum, n) => sum + n, 0)
  function rowAt(y) {
    let row = Math.floor((y - 16) / period) * count
    while (top(row + 1) <= y) row++
    return row
  }
  return { top, rowAt }
}
export function snap(ui, left, width) {
  let nearest = Math.round(left), distance = 1.5
  for (const guide of ui.guides.filter(g => g.snap)) {
    for (const edge of [0, width]) {
      const mark = guide.repeat ? Math.round((left + edge) / guide.hp) * guide.hp : guide.hp
      const delta = Math.abs(mark - edge - left)
      if (delta < distance) { nearest = mark - edge; distance = delta }
    }
  }
  return nearest
}
export function checkLayout(ui, rack) {
  const { rows, placements } = rack.layout.rack
  const spans = []
  const ids = new Set()
  function occupy(id, row, left, hp, u) {
    if (!Number.isInteger(row) || !Number.isInteger(left) || Math.abs(row) > 10000 || Math.abs(left) > 10000)
      throw Error('Enter whole row and HP coordinates between −10000 and 10000')
    if (units(ui, row) !== u) throw Error(id + ' needs a ' + u + 'U row')
    const blocked = spans.find(p => p.row === row && left < p.end && left + hp > p.left)
    if (blocked) throw Error(id + ' overlaps ' + blocked.id)
    if (ids.has(id)) throw Error('Duplicate panel ID')
    ids.add(id)
    spans.push({ id, row, left, end: left + hp })
  }
  for (const p of placements) {
    const m = rack.sound.modules.find(m => m.id === p.id)
    const v = descriptor.registry.find(t => t.variant.id === m.variant).variant
    const pos = ui.positions[p.id]
    occupy(p.id, pos?.row ?? rows.findIndex(r => r.id === p.row), pos?.left ?? p.left, v.hp, v.units)
  }
  for (const p of ui.panels) {
    const v = panels.get(p.panel)
    if (!v) throw Error('Unknown panel')
    occupy(p.id, p.row, p.left, v.hp, v.u)
  }
}

// Fixed-size background in screen coordinates. A repeated rail never becomes
// an engine row or a limit on navigation.
export function backdrop(stage) {
  const canvas = document.createElement('canvas')
  canvas.className = 'ruler'
  canvas.ariaHidden = true
  stage.prepend(canvas)
  let frame, last
  function refresh() {
    if (last) paint(...last)
  }
  new MutationObserver(refresh).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] })
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', refresh)
  function paint(ui, height, x, y, scale) {
    last = [ui, height, x, y, scale]
    cancelAnimationFrame(frame)
    frame = requestAnimationFrame(() => {
      if (!stage.isConnected || stage.inert) return
      const w = canvas.width = stage.clientWidth, h = canvas.height = stage.clientHeight
      const ctx = canvas.getContext('2d')
      const { top, rowAt } = grid(ui, height)
      const pitch = 5.08 * scale
      ctx.fillStyle = getComputedStyle(stage).color
      const lastRow = rowAt((h - y) / scale) + 1
      const stepRows = Math.max(1, Math.ceil(6 / (height * scale)))
      for (let row = rowAt(-y / scale) - 1; row <= lastRow; row += stepRows) {
        const base = y + top(row) * scale
        ctx.globalAlpha = .12
        ctx.fillRect(0, base - 4 * scale, w, 4 * scale)
        ctx.globalAlpha = .35
        const step = pitch < 5 ? 10 * Math.ceil(.5 / pitch) : 1
        for (let hp = Math.floor(-x / pitch / step) * step; x + hp * pitch < w; hp += step)
          ctx.fillRect(x + hp * pitch, base - 4 * scale, 1, hp % 10 ? 2 : 5)
      }
      // Label the viewport edges even when the origin has scrolled away.
      ctx.font = '11px ui-monospace, monospace'
      ctx.globalAlpha = .8
      const division = 5 * Math.max(1, Math.ceil(42 / (5 * pitch)))
      for (let hp = Math.ceil((26 - x) / pitch / division) * division; x + hp * pitch < w; hp += division) {
        const at = Math.round(x + hp * pitch)
        ctx.fillRect(at, 0, 1, 6)
        ctx.fillText(String(hp), at + 3, 12)
      }
      for (let row = rowAt(-y / scale); row <= lastRow; row += Math.max(1, Math.ceil(90 / (height * scale)))) {
        const base = y + top(row) * scale
        ctx.fillText(units(ui, row) + 'U', 4, base + 12)
        ctx.fillText(String(row), 4, base + 25)
      }
      for (const guide of ui.guides) {
        ctx.fillStyle = guide.color
        const stride = guide.hp * pitch
        let left = guide.repeat ? mod(x, stride) : x + stride
        for (; left < w; left += stride * Math.max(1, Math.ceil(2 / stride))) {
          ctx.fillRect(left, 0, 1, h)
          if (!guide.repeat) break
        }
      }
    })
  }
  return paint
}
