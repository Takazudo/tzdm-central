// Offline evidence for the physical models. Never consumed by the app.
import assert from 'node:assert/strict'
import { variants } from '../contracts/variants.mjs'
import { registry } from '../contracts/registry-v3.mjs'
import { descriptor } from '../contracts/rack-v3.mjs'
import { manifest } from '../panels/manifest.mjs'
import { models } from '../../apps/playground/src/models.mjs'
import designs from './designs.json' with { type: 'json' }

// Current delivery owners. The source notes and voltage fixtures use the
// same file stem. Deliberately separate from registry order and display names.
const groups = [
  ['M2', 'original', ['ar', 'osc', 'fold', 'b-mult', 'vcf', 'mix4']],
  ['M3', 'utilities', ['noise', 'sh', 'ao']],
  ['M4', 'utilities', ['minmax', 'ab', 'mix5', 'sel-v']],
  ['M5', 'contacts', ['p-mult', 'scopes']],
]

export function audit() {
  const { faces } = manifest({ variants, registry, descriptor })
  const rows = []
  for (const [owner, notes, families] of groups) for (const name of families) {
    const family = 'tzdm-' + name
    const { commit, guide, panels } = designs[family]
    const base = 'https://github.com/Takazudo/' + family + '/blob/' + commit + '/'
    const model = Object.values(models).find(m => m.id === family)
    for (const [id, { drawing, sha256 }] of Object.entries(panels)) {
      const face = faces[id]
      assert.equal(face.family, family)
      assert.equal(face.asset.sha256, sha256, id)
      const panel = model.panels.find(p => p.id === id)
      assert.deepEqual([panel.u, panel.hp], [face.units, face.hp], id)
      // Only an exact physical tuple with this target can enable a part.
      const current = Object.values(face.capabilities).filter(c => c.targets.playground)
        .sort((a, b) => b.tuple.revision - a.tuple.revision)[0]
      const parts = face.parts.map(({ ref, kind, name, x, y, jack, motion, state, reason, signal }) => {
        const binding = current?.parts[ref] ?? { state, reason, enabled: false }
        const point = panel.points.find(p => p.ref === ref)
        return {
          ref, kind, name, x, y, motion, signal, jack, binding,
          listed: panel.ports.includes(ref) || panel.controls.includes(ref),
          point: point ? { id: point.id, x: point.x, y: point.y } : null,
        }
      })
      rows.push({
        owner, notes: notes + '.md', oracle: notes + '.test.mjs',
        family, id, units: face.units, hp: face.hp, width: face.w, height: face.h,
        board: face.boardRevision, guide: base + 'doc/src/content/docs/project/' + guide,
        drawing: base + drawing, sha256,
        tuple: current?.tuple ?? null, code: current?.code ?? null, parts,
      })
    }
  }
  assert.deepEqual(rows.map(r => r.id).sort(), Object.keys(faces).sort())
  return rows
}

if (import.meta.main) console.log(JSON.stringify(audit(), null, 2))
