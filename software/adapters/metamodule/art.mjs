import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdirSync } from 'node:fs'
import { join } from 'node:path'
import { artwork } from '../rack/art.mjs'
import mm from './plugin-mm.json' with { type: 'json' }
import rack from '../rack/plugin.json' with { type: 'json' }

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
    .replace(/<svg [^>]+>/, '<g transform="scale(1.87007874 1.86770428)">')
    .replace('</svg>', '</g>')
  const ink = []
  for (const [cx, cy, word] of labels) {
    let x = cx - 2 * word.length + (word.includes(' ') ? 1 : 0)
    for (const letter of word) {
      const rows = glyphs[letter]
      for (let y = 0; y < 5; y++) {
        for (let bit = 0; bit < 3; bit++) {
          if (rows[y] & (4 >> bit)) ink.push(`M${x + bit} ${cy + y - 2}h1v1h-1z`)
        }
      }
      x += letter === ' ' ? 2 : 4
    }
    assert(x <= 58)
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="57" height="240">
<rect width="57" height="240" fill="#090a0d"/>${body}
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
