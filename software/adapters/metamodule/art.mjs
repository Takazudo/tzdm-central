import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { artwork, model, panel, slots, source } from '../rack/art.mjs'
import mm from './plugin-mm.json' with { type: 'json' }
import rack from '../rack/plugin.json' with { type: 'json' }

assert(!('MetaModuleBrandSlug' in mm))
assert.equal(mm.MetaModuleBrandName, rack.brand)
assert.deepEqual(mm.MetaModuleIncludedModules, rack.modules.map(({slug, name}) => ({slug, name})))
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

const dir = process.argv[2]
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
const placements = {}
for (const group of ['params', 'inputs', 'outputs']) {
  for (const [index, id] of slots[group].entries()) {
    if (!id) continue
    const key = id.toUpperCase().replace('-', '_')
    const { x, y } = panel.bindings[id]
    const type = group === 'params' ? 'Param' : group === 'inputs' ? 'Input' : 'Output'
    const enumLine = cpp.split('\n').find(s => s.includes(`enum ${type}Id`))
    assert(enumLine.includes(` ${key} = ${index}`))
    const line = cpp.split('\n').find(s => s.includes(`add${type}(`) && s.includes(`Fold::${key})`))
    assert(line?.includes(`(at(${x}, ${y}), module,`), id)
    placements[id] = [x + 0.24, y]
  }
}
if (dir) {
  // The proof reads these from the build directory, never the plugin asset directory.
  const proof = { placements, params: model.params, source, rack: artwork()['fold.svg'] }
  writeFileSync(join(dir, '../reference.json'), JSON.stringify(proof))
}
