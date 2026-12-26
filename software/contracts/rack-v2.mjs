import { freeze, models } from './models.mjs'
import { limits, rackContract } from './patch.mjs'
import { descriptorFor } from './registry-v2.mjs'

export { limits, migrateStudy, readStudy, toStudy } from './patch.mjs'
export { descriptorFor, registry } from './registry-v2.mjs'

// 0 is disconnected. ABI 2 reserves 1..256 for 32 nodes at stride 8.
// Only these four addresses may originate outside the graph.
export const outputStride = 8
const base = limits.modules * outputStride
export const sources = freeze({
  '@test.pitch': { address: base + 1, kinds: ['pitch', 'cv'], nominalV: [-5, 67 / 12] },
  '@test.gate': { address: base + 2, kinds: ['gate'], nominalV: [0, 5] },
  '@test.velocity': { address: base + 3, kinds: ['cv'], nominalV: [0, 5] },
  '@test.cc1': { address: base + 4, kinds: ['cv'], nominalV: [0, 5] },
})

// Pure reference mapping for a transient test-source snapshot. No device access.
export function testVoltages(note, gate, velocity, cc1) {
  for (const value of [note, velocity, cc1]) {
    if (!Number.isInteger(value) || value < 0 || value > 127) throw new RangeError('Expected a 7-bit value')
  }
  if (typeof gate !== 'boolean') throw new TypeError('Expected a boolean gate')
  return {
    '@test.pitch': (note - 60) / 12, '@test.gate': gate ? 5 : 0,
    '@test.velocity': velocity * 5 / 127, '@test.cc1': cc1 * 5 / 127,
  }
}

export const { createInstance, validateRack, openPatch, saveRack, importState } =
  rackContract(descriptorFor, sources)

// Only an explicit edit can promote an existing rack. Keep the original tuple
// for every untouched module, including LOOP AR alongside a new ASR.
export function editRack(rack, edit) {
  const next = structuredClone(validateRack(rack))
  edit(next)
  if (next.version !== rack.version) throw new TypeError('Cannot change rack version directly')
  if (rack.version === 1) {
    next.version = 2
    const { modules, cables } = validateRack(next).sound
    if (modules.every(m => models[m.model]?.revision === m.revision) &&
        cables.every(c => !Object.hasOwn(sources, c.from))) next.version = 1
  }
  saveRack(next)
  return next
}
