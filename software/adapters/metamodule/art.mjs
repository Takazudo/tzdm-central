import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { artwork, bindings, margin, model, panel, slots, source } from '../rack/art.mjs'
import { variants } from '../../contracts/variants.mjs'
import { registry } from '../../contracts/registry-v2.mjs'
import { descriptor } from '../../contracts/rack-v3.mjs'
import { manifest } from '../../panels/manifest.mjs'
import mm from './plugin-mm.json' with { type: 'json' }
import rack from '../rack/plugin.json' with { type: 'json' }

assert(!('MetaModuleBrandSlug' in mm))
assert.equal(mm.MetaModuleBrandName, rack.brand)
assert.deepEqual(mm.MetaModuleIncludedModules, rack.modules.map(({slug, name}) => ({slug, name})))

// The same Rack widget source is compiled for the device. Require its own
// target grant and compare by ref and slot, independent of drawing order.
const fold = manifest({ variants, registry, descriptor }).faces['tzdm-fold-3u']
function layout(candidate) {
  const c = candidate.capabilities[3]
  assert.equal(c?.code, 3)
  assert.equal(c.targets.metamodule, true)
  assert.deepEqual(c.tuple, {
    model: 'tzdm-fold', revision: 1, dspRevision: 1, variant: 'tzdm-fold-3u', variantRevision: 1,
  })
  assert.equal(c.panelRevision, panel.revision)
  assert.equal(candidate.asset.sha256, panel.sha256)
  const { revision, ...groups } = slots
  assert.equal(c.tuple.revision, revision)
  assert.deepEqual(c.slots, groups)
  const result = {}
  for (const part of candidate.parts) {
    const { id, group, slot, enabled, state, spec } = c.parts[part.ref]
    assert.deepEqual([enabled, state, groups[group]?.[slot]], [true, 'editable', id])
    assert.deepEqual(part, bindings[id], id)
    const { x, y, name, kind, motion } = part
    const item = { x: x + margin, y, name, kind, group, slot }
    if (group === 'params') {
      assert.deepEqual(spec, model.params[id])
      item.initial = (spec.default - spec.min) / (spec.max - spec.min)
      if (kind === 'slider') item.travel = [motion.min[1], motion.max[1]]
    } else {
      const port = model.ports[id]
      assert.deepEqual(spec, group === 'outputs' ? { ...port, fanOut: false } : port)
      assert.equal(spec.direction, kind)
      if (group === 'inputs') assert.equal(spec.normalV, 0)
    }
    result[id] = item
  }
  assert.equal(candidate.parts.length, 8)
  assert.deepEqual(Object.keys(result).sort(), Object.keys(bindings).sort())
  assert.deepEqual(groups.params.filter(Boolean).map(id => result[id].initial), [0.28, 0.69, 0.5, 0.68])
  return result
}
const elements = layout(fold)

for (const mutate of [
  f => { f.parts.find(p => p.ref === 'J1').x++ },
  f => { f.parts.find(p => p.ref === 'RV4').motion.axis = 'x' },
  f => { f.asset.sha256 = '0'.repeat(64) },
  (_, c) => { c.parts.J2.id = 'bias-cv' },
  (_, c) => { c.parts.J4.spec.direction = 'in' },
  (_, c) => { c.parts.J1.spec.normalV = 5 },
  (_, c) => { c.parts.RV2.slot = 2 },
  (_, c) => { c.slots.params[4] = 'bias' },
  (_, c) => { c.targets.metamodule = false },
  (_, c) => { c.tuple.dspRevision++ },
  (_, c) => { c.parts.RV3.enabled = false },
]) {
  const candidate = structuredClone(fold)
  mutate(candidate, candidate.capabilities[3])
  assert.throws(() => layout(candidate), assert.AssertionError)
}

// Rows of three bits, drawn directly on the 240 px grid. No font dependency.
const glyphs = {
  A: '25755', B: '65656', C: '34443', D: '65556', E: '74647', F: '74644',
  H: '55755', I: '72227', L: '44447', N: '57775', O: '25552', P: '65644',
  S: '34216', T: '72222', U: '55557', V: '55552', ' ': '00000',
}
function face(svg) {
  const labels = [
    [13, 99, 'FOLD'], [44, 99, 'LEVEL'], [14, 108, 'FOLD CV'], [44, 133, 'DEPTH'],
    [14, 138, 'BIAS CV'], [44, 165, 'BIAS'], [13, 168, 'IN'], [44, 174, 'OUT'],
  ]
  assert.equal(svg.match(/id="label-/g).length, labels.length)
  const body = svg.replace(/<path id="label-[^>]+\/>/g, '')
    .replace(/<svg [^>]+>/, `<g transform="scale(${57/30.48} ${240/128.5})">`)
    .replace('</svg>', '</g>')
  const ink = [], masks = []
  for (const [cx, cy, word] of labels) {
    let x = cx - 2 * word.length + (word.includes(' ') ? 1 : 0)
    const left = x
    for (const letter of word) {
      const rows = glyphs[letter]
      for (let y = 0; y < 5; y++) {
        for (let bit = 0; bit < 3; bit++) {
          if (rows[y] & (4 >> bit)) ink.push(`M${x + bit} ${cy + y - 2}h1v1h-1z`)
        }
      }
      x += letter === ' ' ? 2 : 4
    }
    assert(left >= 1 && x <= 57)
    masks.push(`M${left - 1} ${cy - 3}h${x-left+1}v7H${left-1}z`)
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="57" height="240">
<rect width="57" height="240" fill="#090a0d"/>${body}
<path fill="#1b1c1f" d="${masks.join('')}"/>
<path fill="#eeeeea" d="${ink.join('')}"/></svg>`
}

const layoutOnly = process.argv[2] === '--layout'
const dir = layoutOnly ? undefined : process.argv[2]
if (dir) mkdirSync(dir, { recursive: true })
for (const [name, svg] of Object.entries(artwork())) {
  const [, w, h] = svg.match(/width="([\d.]+)mm" height="([\d.]+)mm"/)
  const pixels = [w, h].map(mm => Math.round(mm * 240 / 128.5))
  const input = name === 'fold.svg' ? face(svg) : svg
  // Firmware traverses the full track minus cap height. 65 - 9 = 56 px (30 mm).
  if (name === 'track.svg') pixels[1] = 65
  if (name === 'fold.svg') assert.deepEqual(pixels, [57, 240])
  if (dir) execFileSync('python3', ['-c', `
import cairosvg, sys
cairosvg.svg2png(bytestring=sys.stdin.buffer.read(), write_to=sys.argv[1],
    output_width=int(sys.argv[2]), output_height=int(sys.argv[3]))
`, join(dir, name.replace('.svg', '.png')), ...pixels.map(String)], { input })
}

// Check production placements before projecting graphics. The adapter adds a 0.24 mm margin.
const cpp = readFileSync(new URL('../rack/plugin.cpp', import.meta.url), 'utf8')
assert.match(cpp, /mm2px\(Vec\(x \+ 0\.24f, y\)\)/)
for (const group of ['params', 'inputs', 'outputs']) {
  for (const [index, id] of slots[group].entries()) {
    if (!id) continue
    const key = id.toUpperCase().replace('-', '_')
    const { x, y, kind } = bindings[id]
    const type = group === 'params' ? 'Param' : group === 'inputs' ? 'Input' : 'Output'
    const enumLine = cpp.split('\n').find(s => s.includes(`enum ${type}Id`))
    assert(enumLine.includes(` ${key} = ${index}`))
    const line = cpp.split('\n').find(s => s.includes(`add${type}(`) && s.includes(`Fold::${key})`))
    const widget = { slider: 'Fader', trimmer: 'Depth', knob: 'Bias', in: 'In', out: 'Out' }[kind]
    assert(line?.includes(`create${type}Centered<${widget}>(at(${x}, ${y}), module,`), id)
  }
}
if (dir) {
  // The proof reads these from the build directory, never the plugin asset directory.
  const proof = { elements, source, rack: artwork()['fold.svg'] }
  writeFileSync(join(dir, '../reference.json'), JSON.stringify(proof))
} else if (layoutOnly) console.log(JSON.stringify(elements))
else console.log('Verified MetaModule FOLD code 3, eight mapped elements and reserved slots')
