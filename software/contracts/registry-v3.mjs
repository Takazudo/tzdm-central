// The eight v2 tuples as they are, then the receiver revisions. Only a v3
// document can hold codes above 8, and only the wide engine plays them.
import { freeze } from './models.mjs'
import { rackContract } from './patch.mjs'
import { receivers } from './receivers.mjs'
import { registry as tuples } from './registry-v2.mjs'
import { part } from './variants.mjs'

// Same numbers as TZDM_OSC3, TZDM_AR3, TZDM_VCF2 and TZDM_MIX42 in wide.h.
export const receiverCodes = freeze({ 'tzdm-osc': 13, 'tzdm-ar': 14, 'tzdm-vcf': 15, 'tzdm-mix4': 16 })

// Positions of the new parts on the reviewed panels. The manifest compares each one.
const at = {
  'tzdm-osc': { J2: [15.1, 97.4], J3: [25.2, 97.4], J4: [35.3, 97.4],
    RV3: [32.55, 47], RV4: [7.75, 67], RV5: [32.55, 67], SW3: [20.15, 68.4] },
  'tzdm-ar': { J2: [6.6, 76.08], J3: [23.4, 76.08] },
  'tzdm-vcf': { J3: [20.15, 76.9], J4: [33.3, 76.9], J8: [33.3, 90.6],
    RV3: [33.3, 32.15], RV5: [20.15, 61.2], RV6: [33.3, 61.2] },
  'tzdm-mix4': { J2: [15.65, 102.2], J3: [25.25, 102.2], J4: [34.85, 102.2],
    J7: [15.65, 88.4], J8: [25.25, 88.4], J9: [34.85, 88.4], J10: [44.45, 88.4],
    RV2: [15.65, 32.15], RV3: [25.25, 32.15], RV4: [34.85, 32.15],
    RV7: [15.65, 72.8], RV8: [25.25, 61.2], RV9: [34.85, 72.8], RV10: [44.35, 61.2] },
}
const kind = (model, { ref, spec }) => ref.startsWith('SW') ? 'toggle' : spec.centreClick ? 'trimmer'
  : model === 'tzdm-osc' ? 'trimmer' : 'slider'
const specs = group => Object.fromEntries(Object.entries(group).map(([id, { spec }]) => [id, spec]))

function extend({ model: name, from, revision, inputs, outputs, params, slots }) {
  const { model, variant } = tuples.find(t => t.variant.model === name && t.model.revision === from)
  const place = (group, kindOf) => Object.entries(group).map(([id, b]) =>
    [id, part(b.ref, b.name, kindOf(b), ...at[name][b.ref], !!b.spec?.centreClick)])
  // PW is a control now. It is the only fixed setting that any of them frees.
  const fixed = Object.fromEntries(Object.entries(model.fixed).filter(([id]) => id !== 'pulseDuty'))
  return {
    code: receiverCodes[name], slots,
    model: {
      ...model, revision, dspRevision: revision, fixed,
      params: { ...model.params, ...specs(params) },
      ports: { ...model.ports, ...specs(inputs), ...specs(outputs) },
    },
    variant: {
      ...variant, revision: variant.revision + 1, modelRevision: revision,
      panel: { ...variant.panel, bindings: { ...variant.panel.bindings, ...Object.fromEntries([
        ...place(params, b => kind(name, b)), ...place(inputs, () => 'in'), ...place(outputs, () => 'out'),
      ]) } },
    },
  }
}

export const registry = freeze([...tuples, ...receivers.map(extend)])

export function descriptorFor(name, revision) {
  const entry = registry.find(({ variant, model }) => variant.model === name && model.revision === revision)
  if (!entry) throw new TypeError('Unsupported model or revision')
  return entry
}

export const { createInstance } = rackContract(descriptorFor, {})
