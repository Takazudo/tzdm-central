import { freeze } from './models.mjs'

export const playable = freeze({
  'tzdm-osc': 'tzdm-osc-3u',
  'tzdm-ar': 'tzdm-ar-3u',
  'tzdm-fold': 'tzdm-fold-3u',
})

// Front view, millimetres from top left. Bind by ref, never by array position.
export function part(ref, name, kind, x, y, centred = false) {
  return { ref, name, kind, x, y, centred }
}

export function panel(model, units, hp, width, boardRevision, boards, sha256, bindings, banks = []) {
  const id = model + '-' + units + 'u'
  return {
    id, revision: 1, model, modelRevision: 1,
    playable: playable[model] === id,
    boardRevision, boards, units, hp,
    panel: {
      revision: 2, asset: '/panels/' + id + '.svg', sha256, unit: 'mm',
      width, height: units === 3 ? 128.5 : 39.65, bindings,
    },
    banks,
  }
}

const osc = panel('tzdm-osc', 3, 8, 40.3,
  '2e0950b3a1c04dd80961a5caf01032ab18595d7f', ['tzdm-osc-control', 'tzdm-osc-core'],
  '31bfa38a97b33a75fe6752db9018afd08419b081bfc33aaa07fedc9405caab2e', {
    hz: part('RV1', 'TUNE', 'knob', 31.75, 22, true),
    sin: part('J5', 'SIN', 'out', 5, 112.2),
    tri: part('J6', 'TRI', 'out', 15.1, 112.2),
    saw: part('J7', 'SAW', 'out', 25.2, 112.2),
    pul: part('J8', 'PUL', 'out', 35.3, 112.2),
  })

const ar = panel('tzdm-ar', 3, 6, 30,
  'dd86868c7ba8e03e56fef7b8ef21479731575e82', ['tzdm-ar-3u'],
  '9718e4c757482b6de86b3c147d4576946fd9afc57906d92cb83616ae5c0c537e', {
    rise: part('RV1', 'RISE', 'slider', 6.6, 32.15),
    fall: part('RV2', 'FALL', 'slider', 23.4, 32.15),
    mode: part('SW1', 'MODE', 'toggle', 15, 17.6),
    shape: part('SW2', 'SHAPE', 'toggle', 15, 32.7),
    env: part('J6', 'ENV', 'out', 6.6, 103.44),
  })

const fold = panel('tzdm-fold', 3, 6, 30,
  'b596fdf611a311e560cc1772e1f7b0b1bd314581', ['tzdm-fold-3u'],
  'a9f87e37a2cf9c9b701ec7eda583de74af2c52ea0e2a2493bfd2c3a21edddb9c', {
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
  const revision = passive ? 'f05713334a127d8bd55acc58e0fe1339948aab82' : '855633fca7ed7482081aec8048e0c6250c60bbce'
  return panel(model, units, dual ? 2 : passive ? 5 : 6, dual ? 9.8 : passive ? 25 : 30,
    revision, boards, sha256, bindings, banks)
}

const records = [
  osc, ar, fold,
  multiple('tzdm-b-mult', 1, '288bdfe026ab3cdbd06371cb393c54599194326a431fdf4f5246d415c4102bc3'),
  multiple('tzdm-b-mult', 3, '71acc1e474e9f74c890ce0b99c43c3e02f66c4c5f309c4b1d4f48f8e252bd294'),
  multiple('tzdm-p-mult', 1, '65405444b65288a3b20a78bd1fadb364435a0d8b2d1ed234c057ffaad18b4f50'),
  multiple('tzdm-p-mult', 3, 'a19427003a935bd726d9293a397b6df592f4e5bfe50b615b35d0256fe2d34f0a'),
]

export const variants = freeze(Object.fromEntries(records.map(v => [v.id, v])))
