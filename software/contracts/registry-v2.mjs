// Explicit opt-in. The R01 registry and web host do not import these descriptors.
import { control, freeze, input, models, output } from './models.mjs'
import { panel, part, variants } from './variants.mjs'

const osc = models['tzdm-osc']
const ar = models['tzdm-ar']
const fold = models['tzdm-fold']
const oscFace = variants['tzdm-osc-3u']
const arFace = variants['tzdm-ar-3u']
const multFace = variants['tzdm-b-mult-3u']

// New software bindings on the same boards and the same panel art.
function extend(face, modelRevision, bindings = {}) {
  return {
    ...face, revision: 2, modelRevision, playable: true,
    panel: { ...face.panel, bindings: { ...face.panel.bindings, ...bindings } },
  }
}

const pitched = {
  ...osc, revision: 2, dspRevision: 2,
  ports: {
    ...osc.ports,
    pitch: input('1V/OCT', ['pitch', 'cv'], { voltsPerOctave: 1 }),
  },
}
const asr = {
  ...ar, revision: 2, dspRevision: 2, fixed: { mode: 'asr', shape: 'linear' },
  ports: { ...ar.ports, sig: input('SIG', 'gate', { highV: 2, lowV: 1.2 }) },
}

// The jack record describes one bank. Map both sets of physical refs to it.
// A normal is selected by the connection flag, never by testing the voltage.
const multPorts = {}
const kinds = ['audio', 'cv', 'pitch', 'gate']
for (const bank of multFace.banks) {
  for (const [id, { direction, signal }] of Object.entries(bank.ports)) {
    const label = multFace.panel.bindings[id].name
    multPorts[id] = direction === 'in'
      ? { label, direction, signal, kinds, unit: 'V', writers: 1, response: { limitV: 10 },
          ...('from' in bank.normal ? { normalFrom: bank.normal.from } : { normalV: bank.normal.volts }) }
      : { ...output(label, kinds, [-10, 10]), signal, follows: bank.input }
  }
}
const mult = { revision: 1, dspRevision: 1, params: {}, fixed: {}, ports: multPorts, aliases: {} }

const vcf = {
  revision: 1, dspRevision: 1, fixed: {}, aliases: {},
  params: {
    freq: control('FREQ', 'travel', 0, 1, 0.35, 'linear'),
    res: control('RES', 'travel', 0, 1, 0.3, 'linear'),
    depth: control('CV DEPTH', 'bipolar', -1, 1, 0.3, 'linear', true),
  },
  ports: {
    in: input('IN', 'audio', { signal: 'bipolar' }),
    'freq-cv': input('FREQ CV', ['cv', 'audio'], { addTo: 'freq', scaleBy: 'depth', provisional: true }),
    lp: output('LP', ['audio'], null),
  },
}
const vcfFace = panel('tzdm-vcf', 3, 8, 40.3,
  '15f1b52fbbfab224eea35e2113ea3c004e3ee043', ['tzdm-vcf-3u'],
  'b3145c79fd90b63a476eb550a54a24a36c26699724cd91cc05130e3c348eda7a', {
    freq: part('RV1', 'FREQ', 'slider', 7, 32.15),
    res: part('RV2', 'RES', 'slider', 20.15, 32.15),
    depth: part('RV4', 'CV DEPTH', 'trimmer', 7, 61.2, true),
    in: part('J1', 'IN', 'in', 7, 90.6),
    'freq-cv': part('J2', 'FREQ CV', 'in', 7, 76.9),
    lp: part('J5', 'LP', 'out', 7, 104.3),
  })

const mix = {
  revision: 1, dspRevision: 1, fixed: {}, aliases: {},
  params: {
    level1: control('LEVEL 1', 'travel', 0, 1, 0, 'linear'),
    depth: control('DEPTH', 'bipolar', -1, 1, 0.625, 'linear', true),
    master: control('MASTER', 'travel', 0, 1, 1, 'linear'),
  },
  ports: {
    in1: input('IN 1', ['audio', 'cv'], { signal: 'bipolar' }),
    cv1: input('CV 1', ['audio', 'cv'], { addTo: 'level1', scaleBy: 'depth', voltsPerUnit: 5, provisional: true }),
    out: output('OUT', ['audio', 'cv'], null),
  },
}
const mixFace = panel('tzdm-mix4', 3, 10, 50.5,
  'a24906b5b331c93e070d04627c90f950235e4f4f', ['tzdm-mix4-3u'],
  '5e611a5a950fd3c75e3cdecc80e56c9fa5b634de1b08eb085de8e2ec729f4acb', {
    level1: part('RV1', 'LEVEL 1', 'slider', 6.05, 32.15),
    depth: part('RV6', 'DEPTH', 'trimmer', 6.15, 61.2, true),
    master: part('RV5', 'MASTER', 'slider', 44.45, 32.15),
    in1: part('J1', 'IN 1', 'in', 6.05, 102.2),
    cv1: part('J6', 'CV 1', 'in', 6.05, 88.4),
    out: part('J5', 'OUT', 'out', 44.45, 102.2),
  })

// Exact host indices, including permanent holes. Skipping a null must not
// renumber any valid slot. Codes 1–3 retain their ABI 1 meanings.
const oscSlots = { params: ['hz', null], inputs: [null], outputs: ['sin', 'tri', 'saw', 'pul', null] }
const arSlots = { params: ['rise', 'fall', null], inputs: [null], outputs: ['env', null] }
export const registry = freeze([
  { code: 1, model: osc, variant: oscFace, slots: oscSlots },
  { code: 2, model: ar, variant: arFace, slots: arSlots },
  { code: 3, model: fold, variant: variants['tzdm-fold-3u'], slots: {
    params: ['fold', 'depth', 'bias', 'level', null], inputs: ['in', 'fold-cv', 'bias-cv', null], outputs: ['out', null],
  } },
  { code: 4, model: pitched, variant: extend(oscFace, 2, { pitch: part('J1', '1V/OCT', 'in', 5, 97.4) }),
    slots: { ...oscSlots, inputs: [...oscSlots.inputs, 'pitch'] } },
  { code: 5, model: asr, variant: extend(arFace, 2, { sig: part('J1', 'SIG', 'in', 6.6, 62.4) }),
    slots: { ...arSlots, inputs: [...arSlots.inputs, 'sig'] } },
  { code: 6, model: mult, variant: extend(multFace, 1), slots: {
    params: [], inputs: ['a-in', 'b-in'],
    outputs: ['a-out-1', 'a-out-2', 'a-out-3', 'b-out-1', 'b-out-2', 'b-out-3'],
  } },
  { code: 7, model: vcf, variant: { ...vcfFace, playable: true }, slots: {
    params: ['freq', 'res', 'depth'], inputs: ['in', 'freq-cv'], outputs: ['lp'],
  } },
  { code: 8, model: mix, variant: { ...mixFace, playable: true }, slots: {
    params: ['level1', 'depth', 'master'], inputs: ['in1', 'cv1'], outputs: ['out'],
  } },
])

export function descriptorFor(name, revision) {
  const entry = registry.find(({ variant, model }) => variant.model === name && model.revision === revision)
  if (!entry) throw new TypeError('Unsupported model or revision')
  return entry
}
