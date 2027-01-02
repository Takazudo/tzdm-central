// Bindings for the last 14 inputs of #104. registry-v3.mjs turns them into
// tuples. See receivers.md for the sources and the open decisions.
import { control, freeze, input, output } from './models.mjs'

const travel = (label, initial) => control(label, 'travel', 0, 1, initial, 'linear')
const depth = label => control(label, 'bipolar', -1, 1, 0, 'linear', true)
const cv = (label, addTo, scaleBy, rest) => input(label, ['audio', 'cv'], { addTo, scaleBy, ...rest })
// Saved and sent as the number of the position, like every other control.
const choice = (label, values) =>
  ({ ...control(label, 'position', 0, values.length - 1, 0, 'linear'), type: 'choice', values })
const bind = (ref, name, spec) => ({ ref, name, spec })

// `from` is the newest tuple of the default engine. Its IDs and slot numbers stay as they are.
// `outputs` and `params` list only what the new inputs need to have an effect.
export const receivers = freeze([
  {
    model: 'tzdm-osc', from: 2, revision: 3, variant: 'tzdm-osc-3u',
    inputs: {
      fm: bind('J2', 'FM', cv('FM', 'pitch', 'fm-depth', { octavesPerVolt: 0.5 })),
      // PW moves 3.6 to 94 % over 5 V through 100 k. PWM joins through 200 k.
      pwm: bind('J3', 'PWM', cv('PWM', 'pw', 'pwm-depth', { dutyPerVolt: 0.0904 })),
      sync: bind('J4', 'SYNC', input('SYNC', 'gate', { highV: 2, lowV: 0.5, edge: 'rising' })),
    },
    params: {
      'fm-depth': bind('RV3', 'FM', depth('FM')),
      pw: bind('RV4', 'PW', control('PW', 'duty', 0.036, 0.94, 0.5, 'linear')),
      'pwm-depth': bind('RV5', 'PWM', depth('PWM')),
      // The panel also has a soft position. No source gives its law.
      'sync-mode': bind('SW3', 'SYNC', choice('SYNC', ['off', 'hard'])),
    },
    outputs: {},
    slots: {
      params: ['hz', null, 'fm-depth', 'pw', 'pwm-depth', 'sync-mode'],
      inputs: [null, 'pitch', 'fm', 'pwm', 'sync'],
      outputs: ['sin', 'tri', 'saw', 'pul', null],
    },
  },
  {
    model: 'tzdm-ar', from: 2, revision: 3, variant: 'tzdm-ar-3u',
    inputs: {
      'rise-cv': bind('J2', 'RISE CV', input('RISE CV', 'cv', { scales: 'rise', octavesPerVolt: 1 })),
      'fall-cv': bind('J3', 'FALL CV', input('FALL CV', 'cv', { scales: 'fall', octavesPerVolt: 1 })),
    },
    params: {}, outputs: {},
    slots: {
      params: ['rise', 'fall', null],
      inputs: [null, 'sig', 'rise-cv', 'fall-cv'],
      outputs: ['env', null],
    },
  },
  {
    model: 'tzdm-vcf', from: 1, revision: 2, variant: 'tzdm-vcf-3u',
    inputs: {
      'res-cv': bind('J3', 'RES CV', input('RES CV', 'cv', { addTo: 'res', scaleBy: 'res-depth', voltsPerUnit: 5 })),
      'gain-cv': bind('J4', 'GAIN CV', input('GAIN CV', 'cv', { addTo: 'gain', scaleBy: 'gain-depth', voltsPerUnit: 5 })),
    },
    params: {
      'res-depth': bind('RV5', 'CV DEPTH', depth('RES CV DEPTH')),
      gain: bind('RV3', 'GAIN', travel('GAIN', 0)),
      'gain-depth': bind('RV6', 'CV DEPTH', depth('GAIN CV DEPTH')),
    },
    // GAIN acts on the dry path only, so GAIN CV is silent without this jack.
    outputs: { out: bind('J8', 'OUT', output('OUT', ['audio', 'cv'], null)) },
    slots: {
      params: ['freq', 'res', 'depth', 'res-depth', 'gain', 'gain-depth'],
      inputs: ['in', 'freq-cv', 'res-cv', 'gain-cv'],
      outputs: ['lp', 'out'],
    },
  },
  {
    model: 'tzdm-mix4', from: 1, revision: 2, variant: 'tzdm-mix4-3u',
    inputs: {
      ...Object.fromEntries([2, 3, 4].map(n =>
        ['in' + n, bind('J' + n, 'IN ' + n, input('IN ' + n, ['audio', 'cv'], { signal: 'bipolar' }))])),
      ...Object.fromEntries([2, 3, 4].map(n =>
        ['cv' + n, bind('J' + (n + 5), 'CV ' + n, cv('CV ' + n, 'level' + n, 'depth' + n, { voltsPerUnit: 5 }))])),
      'master-cv': bind('J10', 'M CV', cv('MASTER CV', 'master', 'master-depth', { voltsPerUnit: 5 })),
    },
    params: {
      ...Object.fromEntries([2, 3, 4].map(n => ['level' + n, bind('RV' + n, 'LEVEL ' + n, travel('LEVEL ' + n, 0))])),
      ...Object.fromEntries([2, 3, 4].map(n => ['depth' + n, bind('RV' + (n + 5), 'DEPTH', depth('DEPTH ' + n))])),
      'master-depth': bind('RV10', 'DEPTH', depth('MASTER DEPTH')),
    },
    outputs: {},
    slots: {
      params: ['level1', 'depth', 'master', 'level2', 'level3', 'level4', 'depth2', 'depth3', 'depth4', 'master-depth'],
      inputs: ['in1', 'cv1', 'in2', 'in3', 'in4', 'cv2', 'cv3', 'cv4', 'master-cv'],
      outputs: ['out'],
    },
  },
])
