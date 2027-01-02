import assert from 'node:assert/strict'
import { manifest } from '@tzdm/panels/manifest'
import { variants } from '@tzdm/contracts/variants'
import { registry } from '@tzdm/contracts/registry-v3'
import { descriptor } from '@tzdm/contracts/rack-v3'
import { panelParts } from '@tzdm/editor/commands'

const index = manifest({ variants, registry, descriptor })

export async function geometry(page, rack) {
  const records = rack.sound.modules.map(m => {
    const { w, h } = index.faces[m.variant]
    return { id: m.id, w, h, parts: panelParts(index, m), params: m.params }
  })
  const { maximum, count, plugs } = await page.evaluate(records => {
    const deltas = []
    const centre = el => {
      const r = el.getBoundingClientRect()
      return [r.x + r.width / 2, r.y + r.height / 2]
    }
    const compare = ([ax, ay], [bx, by]) => deltas.push(Math.abs(ax - bx), Math.abs(ay - by))
    const world = document.querySelector('#world')
    const scale = new DOMMatrix(getComputedStyle(world).transform).a * 10
    let count = 0
    for (const m of records) {
      const face = world.querySelector('[data-instance="' + m.id + '"]')
      const r = face.querySelector('img').getBoundingClientRect()
      compare([r.width, r.height], [m.w * scale, m.h * scale])
      for (const p of m.parts) {
        const hit = face.querySelector('[data-ref="' + p.ref + '"]')
        if (hit.dataset.state !== p.state) throw Error(p.ref)
        const x = r.x + p.x * scale, y = r.y + p.y * scale
        compare(centre(hit), [x, y])
        const cap = hit.querySelector('.cap')
        if (p.group === 'params') {
          const { min, max, taper } = p.spec
          const v = m.params[p.id]
          const t = taper === 'log' ? Math.log(v / min) / Math.log(max / min) : (v - min) / (max - min)
          if (p.kind === 'slider') {
            compare(centre(cap), [x, r.y + (p.motion.min[1] - 30 * t) * scale])
          } else {
            compare(centre(cap), [x, y])
            const matrix = new DOMMatrix(getComputedStyle(cap).transform)
            if (Math.abs(Math.atan2(matrix.b, matrix.a) * 180 / Math.PI - (t * 280 - 140)) > .001)
              throw Error('Rotary angle ' + p.address)
          }
        } else compare(centre(cap), [x, y])
        ++count
      }
    }
    const plugs = [...world.querySelectorAll('[data-plug]')]
    for (const end of plugs) compare(centre(end), centre(world.querySelector('[data-port="' + end.dataset.plug + '"]')))
    return { maximum: Math.max(...deltas), count, plugs: plugs.length }
  }, records)
  assert(Number.isFinite(maximum) && maximum <= 1, 'geometry error ' + maximum)
  assert.equal(count, records.reduce((n, m) => n + m.parts.length, 0))
  assert.equal(plugs, rack.sound.cables.length * 2)
  return maximum
}
