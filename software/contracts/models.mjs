// The record keys are persistent IDs. Labels and panel locations are presentation data.
export function freeze(record) {
  if (record && typeof record === 'object' && !Object.isFrozen(record)) {
    for (const value of Object.values(record)) freeze(value)
    Object.freeze(record)
  }
  return record
}

export function control(label, unit, min, max, initial, taper, centreClick = false) {
  return { label, unit, min, max, default: initial, taper, centreClick, type: 'continuous' }
}

export function output(label, kinds, nominalV) {
  return { label, direction: 'out', kinds, unit: 'V', nominalV, fanOut: true }
}

export function input(label, kinds, response) {
  return { label, direction: 'in', kinds: Array.isArray(kinds) ? kinds : [kinds], unit: 'V', normalV: 0, writers: 1, response }
}

// Digital sketches. Nominal voltages and control tapers are software conventions.
export const models = freeze({
  'tzdm-osc': {
    revision: 1, dspRevision: 1,
    params: { hz: control('TUNE', 'Hz', 55, 440, 110, 'log', true) },
    fixed: { pulseDuty: 0.5 },
    ports: {
      sin: output('SIN', ['audio'], [-5, 5]),
      tri: output('TRI', ['audio'], [-5, 5]),
      saw: output('SAW', ['audio'], [-5, 5]),
      pul: output('PUL', ['audio', 'gate'], [-5, 5]),
    },
    aliases: { sine: 'sin', triangle: 'tri', pulse: 'pul' },
  },
  'tzdm-ar': {
    revision: 1, dspRevision: 1,
    params: {
      rise: control('RISE', 's', 0.01, 3, 0.18, 'log'),
      fall: control('FALL', 's', 0.01, 3, 0.76, 'log'),
    },
    fixed: { mode: 'loop', shape: 'linear' },
    ports: { env: output('ENV', ['cv'], [0, 8]) },
    aliases: { envelope: 'env' },
  },
  'tzdm-fold': {
    revision: 1, dspRevision: 1,
    params: {
      fold: control('FOLD', 'travel', 0, 1, 0.28, 'linear'),
      depth: control('CV DEPTH', 'bipolar', -1, 1, 0.38, 'linear', true),
      bias: control('BIAS', 'bipolar', -1, 1, 0, 'linear', true),
      level: control('LEVEL', 'travel', 0, 1, 0.68, 'linear'),
    },
    fixed: {},
    ports: {
      in: input('IN', 'audio', { signal: 'bipolar' }),
      'fold-cv': input('FOLD CV', 'cv', { addTo: 'fold', voltsPerUnit: 5, scaleBy: 'depth' }),
      'bias-cv': input('BIAS CV', 'cv', { addTo: 'bias', voltsPerUnit: 5, provisional: true }),
      out: output('OUT', ['audio'], null), // AC signal, level depends on drive and gain
    },
    aliases: { 'cv-depth': 'depth' },
  },
})

// Explicit lookup for clients. Aliases are never legal wire IDs or host slots.
export function resolveId(model, id) {
  if (typeof id !== 'string') return undefined
  if (Object.hasOwn(model.params, id) || Object.hasOwn(model.ports, id)) return id
  return Object.hasOwn(model.aliases, id) ? model.aliases[id] : undefined
}
