import { freeze } from './models.mjs'

export const playable = freeze({
  'tzdm-osc': 'tzdm-osc-3u',
  'tzdm-ar': 'tzdm-ar-3u',
  'tzdm-fold': 'tzdm-fold-3u',
})

// Front view, millimetres from top left. Bind by ref, never by array position.
function part(ref, name, kind, x, y, centred = false) {
  return { ref, name, kind, x, y, centred }
}

function panel(model, units, hp, width, boardRevision, boards, sha256, bindings, banks = []) {
  const id = model + '-' + units + 'u'
  return {
    id, revision: 1, model, modelRevision: 1,
    playable: playable[model] === id,
    boardRevision, boards, units, hp,
    panel: {
      revision: 1, asset: '/panels/' + id + '.svg', sha256, unit: 'mm',
      width, height: units === 3 ? 128.5 : 39.65, bindings,
    },
    banks,
  }
}

const osc = panel('tzdm-osc', 3, 8, 40.3,
  'e26115494f79c6295a6682dd0b89a139df8b0171', ['tzdm-osc-control', 'tzdm-osc-core'],
  '11e96912fa7f3082a235f0269c2bcbf322d932597dc49c847837341c3aa85971', {
    hz: part('RV1', 'TUNE', 'knob', 31.75, 22, true),
    sin: part('J5', 'SIN', 'out', 5, 112.2),
    tri: part('J6', 'TRI', 'out', 15.1, 112.2),
    saw: part('J7', 'SAW', 'out', 25.2, 112.2),
    pul: part('J8', 'PUL', 'out', 35.3, 112.2),
  })

const ar = panel('tzdm-ar', 3, 6, 30,
  '1312067a19f3621bbef1624a6eede21ef1bd256c', ['tzdm-ar-3u'],
  'd42e03240153ca029a8893e9b99ed5766eb6f4630da2a433bdde0dffc65240b8', {
    rise: part('RV1', 'RISE', 'slider', 6.6, 32.15),
    fall: part('RV2', 'FALL', 'slider', 23.4, 32.15),
    mode: part('SW1', 'MODE', 'toggle', 15, 17.6),
    shape: part('SW2', 'SHAPE', 'toggle', 15, 32.7),
    env: part('J6', 'ENV', 'out', 6.6, 103.44),
  })

const fold = panel('tzdm-fold', 3, 6, 30,
  'e7bf9d379f25f5083e48a01325a3d28e2dbe7775', ['tzdm-fold-3u'],
  '7813dfc72853c62b4975fbdba122c36045b3bffde9f552fab7bb6aca2a6fc65a', {
    fold: part('RV1', 'FOLD', 'slider', 6.6, 32.15),
    depth: part('RV2', 'CV DEPTH', 'trimmer', 23.4, 64.5, true),
    bias: part('RV3', 'BIAS', 'knob', 23.4, 80.5, true),
    level: part('RV4', 'LEVEL', 'slider', 23.4, 32.15),
    in: part('J1', 'IN', 'in', 6.6, 96.5),
    'fold-cv': part('J2', 'FOLD CV', 'in', 6.6, 64.5),
    'bias-cv': part('J3', 'BIAS CV', 'in', 6.6, 80.5),
    out: part('J4', 'OUT', 'out', 23.4, 99.7),
  })

// Each passive bank is one copper net. A buffered bank has one driver and
// three separate outputs. The B input's switch opens when a plug is inserted.
function multiple(model, units, sha256) {
  const dual = units === 3
  const passive = model === 'tzdm-p-mult'
  const bindings = {}
  const banks = []
  const centres = dual
    ? [17.07, 30.75, 44.43, 58.11, 71.79, 85.47, 99.15, 112.83].map(y => [4.9, y])
    : [[6.4, 13.775], [18.6, 15.875], [6.4, 23.775], [18.6, 25.875]]
  for (const id of dual ? ['a', 'b'] : ['a']) {
    const first = id === 'a' ? 0 : 4
    const ports = {}
    const jack = (offset, name, direction, signal, key) => {
      const port = id + '-' + key
      ports[port] = { direction, signal }
      const index = first + offset
      bindings[port] = part('J' + (index + 1), name, direction, ...centres[index])
    }
    if (passive) {
      for (let n = 1; n <= 4; n++) jack(n - 1, '', 'link', String(n), 'link-' + n)
      banks.push({ id, type: 'passive-net', ports })
    } else {
      jack(0, dual ? 'IN ' + id.toUpperCase() : 'IN', 'in', 'IN', 'in')
      for (let n = 1; n <= 3; n++) jack(n, 'OUT', 'out', 'OUT ' + n, 'out-' + n)
      const normal = id === 'b' ? { from: 'a-in' } : { volts: 0 }
      banks.push({ id, type: 'buffered', ports, input: id + '-in', normal })
    }
  }
  const boards = [model + '-' + units + 'u']
  if (dual && !passive) boards.push('tzdm-b-mult-3u-core')
  const revision = passive ? 'b3cd063bb1994854b807e2a98bd3b998edf878b2' : 'c75aec9cd8eb5ad33bb1f137b6b522e1eda3d17e'
  return panel(model, units, dual ? 2 : passive ? 5 : 6, dual ? 9.8 : passive ? 25 : 30,
    revision, boards, sha256, bindings, banks)
}

const records = [
  osc, ar, fold,
  multiple('tzdm-b-mult', 1, '5280893b1f53179d9173941c7c48ae081851b0f328ebc7bceccd8b420613b685'),
  multiple('tzdm-b-mult', 3, '69687a6e57d7052fc67a73782c01ba78118e768f2639fd1677a5e77773a2b760'),
  multiple('tzdm-p-mult', 1, '7b4ef97654c47186e9a12b20580736760951b4db4d195531eab1cbd3b626a39e'),
  multiple('tzdm-p-mult', 3, '54a1a85f3087035066ac7ac925bdf7f38f1a7fe9d88868667470c3061577ccca'),
]

export const variants = freeze(Object.fromEntries(records.map(v => [v.id, v])))
