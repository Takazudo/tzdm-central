import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { variants } from '../../contracts/variants.mjs'
import { registry } from '../../contracts/registry-v3.mjs'
import { descriptor } from '../../contracts/rack-v3.mjs'
import { manifest as panels } from '../../panels/manifest.mjs'
import { models } from '../../contracts/models.mjs'
import map from '../../contracts/host-map.json' with { type: 'json' }
import manifest from './plugin.json' with { type: 'json' }

export const { panel, hp } = variants['tzdm-fold-3u']
export const model = models['tzdm-fold']
export const slots = map.models['tzdm-fold']
export const sha = data => createHash('sha256').update(data).digest('hex')
export const source = readFileSync(new URL('../../../doc/public' + panel.asset, import.meta.url), 'utf8')

const face = panels({ variants, registry, descriptor }).faces['tzdm-fold-3u']
export const margin = (face.hp * 5.08 - face.w) / 2

function rackBindings(candidate) {
  const capability = candidate.capabilities[3]
  assert.equal(capability?.code, 3)
  assert.equal(capability.targets.rack, true)
  assert.deepEqual(capability.tuple, {
    model: 'tzdm-fold', revision: 1, dspRevision: 1, variant: 'tzdm-fold-3u', variantRevision: 1,
  })
  const { revision, ...groups } = slots
  assert.equal(revision, capability.tuple.revision)
  assert.deepEqual(capability.slots, groups)
  assert.deepEqual([candidate.hp, candidate.w, candidate.h, capability.panelRevision],
    [hp, panel.width, panel.height, panel.revision])
  assert.deepEqual(candidate.asset, { path: panel.asset, sha256: sha(source) })
  const result = {}
  for (const part of candidate.parts) {
    const { id, enabled, state, group, slot, spec } = capability.parts[part.ref]
    assert.deepEqual([enabled, state, groups[group]?.[slot]], [true, 'editable', id])
    const binding = panel.bindings[id]
    assert(binding)
    for (const key of Object.keys(binding)) assert.equal(part[key], binding[key], id + '.' + key)
    // V3 restricts cable use. Rack owns its own graph and may fan out.
    const expected = group === 'params' ? model.params[id] : model.ports[id]
    assert.deepEqual(spec, group === 'outputs' ? { ...expected, fanOut: false } : expected)
    if (group === 'inputs') assert.equal(spec.normalV, 0)
    if (group !== 'params') assert.equal(part.jack.direction, spec.direction)
    const { motion } = part
    if (part.kind === 'slider') {
      assert.equal(motion.axis, 'y')
      assert.deepEqual(motion.min, [part.x, part.y + 15])
      assert.deepEqual(motion.max, [part.x, part.y - 15])
    } else if (group === 'params') {
      assert.equal(motion.axis, 'rotation')
      assert.deepEqual(motion.degrees, [-140, 140])
    } else assert.equal(motion.axis, 'none')
    result[id] = part
  }
  assert.deepEqual(Object.keys(result).sort(), Object.keys(panel.bindings).sort())
  return result
}

export const bindings = rackBindings(face)

function svg(w, h, body) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}mm" height="${h}mm" viewBox="0 0 ${w} ${h}">
${body}
</svg>
`
}

// Artwork for the moving parts is independent of the outlined metal and print.
function dial(size, face) {
  const r = size / 2
  return svg(size, size, `<circle cx="${r}" cy="${r}" r="${r}" fill="#080a0c"/>
<circle cx="${r}" cy="${r}" r="${r - 0.42}" fill="${face}" stroke="#91959e" stroke-width=".35"/>
<path d="M${r} .6 V${r}" stroke="#fff" stroke-width=".9" stroke-linecap="round"/>`)
}

function jack(nut) {
  return svg(9, 9, `<circle cx="4.5" cy="4.5" r="4.5" fill="#b7bcc3"/>
<circle cx="4.5" cy="4.5" r="4.1" fill="${nut}"/>
<circle cx="4.5" cy="4.5" r="2.7" fill="#dcdee2"/>
<circle cx="4.5" cy="4.5" r="1.85" fill="#06070a"/>`)
}

// The revision 2 export is one compound path of closed polygons. Give only
// the eight small legends more cap height at Rack zoom. Keep letter counters
// with their surrounding outlines and leave the logo and ornament untouched.
function rackPrint(path) {
  const shapes = path.match(/ d="([^"]+)"/)[1].match(/M[^z]+z/g)
  const legends = []
  for (const [id, y, count, stretch] of [
    ['fold', 53.25, 6, 1.34], ['level', 53.25, 5, 1.34],
    ['fold-cv', 57.95, 8, 1.32], ['depth', 71.05, 9, 1.5],
    ['bias-cv', 73.95, 9, 1.32], ['bias', 88.4, 7, 1.32],
    ['in', 89.95, 2, 1.32], ['out', 93.15, 4, 1.32],
  ]) {
    const x = panel.bindings[id].x
    const letters = shapes.filter(shape => {
      const coords = shape.slice(1, -1).split(' ').map(Number)
      return coords.every((v, i) => i % 2 ? Math.abs(v - y) < 1 : Math.abs(v - x) < 6.1)
    })
    assert.equal(letters.length, count, id)
    for (const letter of letters) shapes.splice(shapes.indexOf(letter), 1)
    const transform = `translate(0 ${y}) scale(1 ${stretch}) translate(0 -${y})`
    legends.push(`<path id="label-${id}" fill="#eeeeea" fill-rule="evenodd" transform="${transform}" d="${letters.join('')}"/>`)
  }
  return [path.replace(/ d="[^"]+"/, ` d="${shapes.join('')}"`), ...legends].join('\n')
}

export function artwork() {
  assert.deepEqual([manifest.slug, manifest.brand, manifest.modules.map(m => m.slug)],
    ['tzdm', 'tzdm', ['tzdm-fold']])
  assert.equal(manifest.license, 'NOASSERTION')
  assert.deepEqual(slots, { revision: 1,
    params: ['fold', 'depth', 'bias', 'level', null],
    inputs: ['in', 'fold-cv', 'bias-cv', null], outputs: ['out', null] })
  assert.deepEqual([model.revision, model.dspRevision, panel.revision], [1, 1, 2])
  assert.deepEqual([hp, panel.unit, panel.width, panel.height], [6, 'mm', 30, 128.5])
  assert.equal(sha(source), panel.sha256)
  assert.match(source, /width="30.0mm" height="128.5mm" viewBox="0 0 30.0 128.5"/)
  const paths = source.match(/^<path .*\/>$/gm)
  assert.equal(paths.length, 2)
  assert.match(paths[0], /id="metal" fill="#1b1c1f"/)
  assert.match(paths[1], /id="print" fill="#eeeeea"/)
  paths[1] = rackPrint(paths[1])
  const width = hp * 5.08
  assert.equal(margin.toFixed(2), '0.24')
  const assets = {
    'fold.svg': svg(width, panel.height, `<rect width="${width}" height="${panel.height}" fill="#090a0d"/>
<g transform="translate(${margin.toFixed(2)} 0)">
${paths.join('\n')}
</g>`),
    'track.svg': svg(8, 38, '<rect x="2.5" width="3" height="38" rx="1.5" fill="#07080a"/>'),
    'cap.svg': svg(7.6, 4.8, `<rect width="7.6" height="4.8" rx=".9" fill="#070809"/>
<rect x=".3" y=".3" width="7" height="4.2" rx=".65" fill="#535861"/>
<path d="M.5 2.4 H7.1" stroke="#fff" stroke-width=".85"/>
<rect x="3" y="1.2" width="1.6" height="2.4" rx=".3" fill="#ff604f"/>`),
    'depth.svg': dial(8, '#24272c'),
    'bias.svg': dial(10, '#363941'),
    'in.svg': jack('#222429'),
    'out.svg': jack('#bc1725'),
  }
  for (const asset of Object.values(assets)) assert.doesNotMatch(asset, /<(text|image|style|use)\b|href=/)
  return assets
}

if (import.meta.main) {
  for (const mutate of [
    f => { f.parts.find(p => p.ref === 'J1').x++ },
    f => { f.parts.find(p => p.ref === 'RV1').motion.axis = 'x' },
    f => { f.asset.sha256 = '0'.repeat(64) },
    (_, c) => { c.parts.J1.id = 'out' },
    (_, c) => { c.parts.J1.spec.direction = 'out' },
    (_, c) => { c.parts.J1.spec.normalV = 5 },
    (_, c) => { c.parts.J2.slot = 2 },
    (_, c) => { c.targets.rack = false },
    (_, c) => { c.tuple.variantRevision++ },
    (_, c) => { c.parts.RV3.enabled = false },
  ]) {
    const candidate = structuredClone(face)
    mutate(candidate, candidate.capabilities[3])
    assert.throws(() => rackBindings(candidate), assert.AssertionError)
  }
  console.log('FOLD Rack artwork and host slots verified:', sha(artwork()['fold.svg']))
}
