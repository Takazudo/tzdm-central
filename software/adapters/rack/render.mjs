import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import { chromium } from 'playwright'
import { artwork, model, panel, slots, source } from './art.mjs'

const dir = process.argv[2]
const read = file => readFileSync(join(dir, file), 'utf8')
const assets = {}
for (const [name, expected] of Object.entries(artwork())) {
  const actual = read('tzdm/res/' + name)
  assert.equal(actual, expected)
  assets[name.slice(0, -4)] = actual
}

const px = 75 / 25.4
function near(actual, expected) {
  assert(Math.abs(actual - expected) < 0.0001, `${actual} vs ${expected}`)
}
const boxes = []
const controls = []
const jacks = []
const ink = new Map()
let face
for (const line of read('widgets.tsv').trim().split('\n')) {
  const [kind, ...fields] = line.split('\t')
  if (kind === 'panel') {
    face = fields.map(Number)
    continue
  }
  if (kind === 'ink') {
    const name = fields.shift()
    const [rgba, left, top, right, bottom] = fields.map(Number)
    ink.set(name, { rgba, left, top, right, bottom })
    continue
  }
  const i = Number(fields.shift())
  if (kind === 'pose') {
    controls[i].poses.push(fields.map(Number))
    continue
  }
  const [x, y, w, h] = fields.splice(0, 4).map(Number)
  const id = kind === 'control' ? slots.params[i] : [...slots.inputs.slice(0, 3), slots.outputs[0]][i]
  const binding = panel.bindings[id]
  const cx = x + w / 2, cy = y + h / 2
  near(cx / px, binding.x + 0.24)
  near(cy / px, binding.y)
  assert.equal(fields.shift(), binding.name)
  assert(x >= 0.24 * px && x + w <= 30.24 * px && y >= 0 && y + h <= 128.5 * px)
  for (const b of boxes) {
    assert(x + w <= b.x || y + h <= b.y || b.x + b.w <= x || b.y + b.h <= y, `${id} vs ${b.id}`)
  }
  const box = { id, x, y, w, h, cx, cy, poses: [] }
  boxes.push(box)
  if (kind === 'control') {
    const { min, max, default: initial } = model.params[id]
    const expected = [min, max, initial]
    expected.forEach((v, index) => near(+fields[index], v))
    controls[i] = box
  } else {
    assert.equal(kind, 'jack')
    jacks[i] = box
  }
}
assert.equal(boxes.length, 8)
assert.equal(ink.size, 10)
const expectedFace = [0, 0, 30.48 * px, 128.5 * px]
expectedFace.forEach((v, i) => near(face[i], v))
const metal = ink.get('metal')
near(metal.left / px, 0.24)
near(metal.right / px, 30.24)
near(metal.top, 0)
near(metal.bottom / px, 128.5)
for (const { id } of boxes) {
  const { rgba, left, top, right, bottom } = ink.get('label-' + id)
  assert.equal(rgba, ink.get('print').rgba)
  assert(left > metal.left && right < metal.right && top > 0 && bottom < metal.bottom)
  assert(bottom - top > 6.5)
  for (const b of boxes) {
    assert(right < b.x || bottom < b.y || b.x + b.w < left || b.y + b.h < top, `label ${id} vs ${b.id}`)
  }
}
function luminance(rgba) {
  assert.equal(rgba >>> 24, 255)
  const [r, g, b] = [0, 8, 16].map(shift => {
    const c = ((rgba >>> shift) & 255) / 255
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4
  })
  return 0.2126 * r + 0.7152 * g + 0.0722 * b
}
const contrast = (luminance(ink.get('print').rgba) + 0.05) / (luminance(metal.rgba) + 0.05)
assert(contrast >= 7)
console.log('SDK print to metal contrast', contrast.toFixed(2))

// Keep Rack's 75 dpi SVG coordinates inside the 90 x 380 module grid.
// No CSS sizing rules, no extra stretch to the bottom of the grid.
function svg(data, [x, y, w, h]) {
  return data.replace(/width="[^"]+" height="[^"]+"/,
    `x="${x}" y="${y}" width="${w}" height="${h}"`)
}
function widget({ id, x, y, w, h, poses }, index) {
  const [value, ...motion] = poses[index]
  near(value, model.params[id][['default', 'min', 'max'][index]])
  const translate = `translate(${x} ${y})`
  if (panel.bindings[id].kind === 'slider') {
    const [left, top, width, height] = motion
    near(w, 8 * px)
    near(h, 38 * px)
    near(left + width / 2, w / 2)
    near(top + height / 2, h / 2 + 15 * px * (1 - 2 * value))
    assert(left >= 0 && top >= 0 && left + width <= w && top + height <= h)
    return `<g transform="${translate}">${svg(assets.track, [0, 0, w, h])}${svg(assets.cap, motion)}</g>`
  }
  const [a, b, c, d, e, f] = motion
  near(w, (id === 'bias' ? 10 : 8) * px)
  near(h, w)
  near(Math.atan2(b, a), value * 0.75 * Math.PI)
  near(a * d - b * c, 1)
  near((a * w + c * h) / 2 + e, w / 2)
  near((b * w + d * h) / 2 + f, h / 2)
  return `<g transform="${translate} matrix(${motion.join(' ')})">${svg(assets[id], [0, 0, w, h])}</g>`
}
function port({ id, x, y, w, h }) {
  near(w, 9 * px)
  near(h, w)
  return svg(assets[model.ports[id].direction], [x, y, w, h])
}
function cable({ id, cx, cy }, index) {
  const colour = ['#e6ae42', '#4cc6af', '#7aabff', '#f07372'][index]
  const end = id === 'out' ? 104 : -14
  return `<g transform="translate(0 ${cy})">
    <path d="M${cx} 0 Q${end} 0 ${end} 22" fill="none" stroke="${colour}" stroke-width="6"/>
    <circle cx="${cx}" r="10" fill="${colour}" stroke="#0c0d12" stroke-width="1"/>
    <circle cx="${cx}" r="5" fill="#15171b"/></g>`
}
const original = svg(source, [0.24 * px, 0, 30 * px, face[3]])
const candidate = svg(assets.fold, face)
const pictures = [original, candidate]
for (const patched of [false, true]) {
  for (let index = 0; index < 3; index++) {
    pictures.push(candidate + controls.map(box => widget(box, index)).join('') + jacks.map(port).join('')
      + (patched ? jacks.map(cable).join('') : ''))
  }
}
const browser = await chromium.launch()
try {
  const page = await browser.newPage({ viewport: { width: 4096, height: 2000 } })
  const labels = ['Export', 'Rack face', 'Default', 'Min', 'Max', 'Patched', 'Min', 'Max']
  for (const zoom of [0.75, 1, 2, 4]) {
    const html = pictures.map((body, i) => `<div>${labels[i]}
      <svg width="${118 * zoom}" height="${380 * zoom}" viewBox="-14 0 118 380">
        <rect width="90" height="380" fill="#090a0d"/>${body}
      </svg></div>`).join('')
    await page.setContent(`<style>body{margin:0}main{display:flex;width:max-content;background:#393b41;
      color:white;text-align:center;font:13px/32px sans-serif;padding:8px 0 16px}svg{display:block}</style><main>${html}</main>`)
    const main = page.locator('main')
    const paint = await main.evaluate(node => {
      const print = node.children[1].querySelector('#print')
      return [getComputedStyle(print).fill, print.getScreenCTM().a, print.parentNode.transform.baseVal[0].matrix.e]
    })
    assert.equal(paint[0], 'rgb(238, 238, 234)')
    near(paint[1], zoom * px)
    near(paint[2], 0.24)
    // Compare browser outlines with actual NanoSVG bounds in the SDK.
    const bounds = await main.evaluate(node => {
      const svg = node.children[1].querySelector('svg')
      const origin = svg.querySelector('rect').getBoundingClientRect()
      return [...svg.querySelectorAll('[id]')].map(p => {
        const b = p.getBoundingClientRect()
        return [p.id, b.left - origin.left, b.top - origin.top, b.right - origin.left, b.bottom - origin.top]
      })
    })
    assert.equal(bounds.length, ink.size)
    for (const [name, ...edges] of bounds) {
      const { left, top, right, bottom } = ink.get(name)
      const expected = [left, top, right, bottom]
      edges.forEach((v, i) => assert(Math.abs(v / zoom - expected[i]) < 0.001, name))
    }
    await main.screenshot({ path: join(dir, `panel-${zoom}x.png`) })
  }
  console.log('Verified 8 SDK hit boxes, labels, control transforms, layer and scale at 75%, 100%, 200%, 400%')
} finally {
  await browser.close()
}
