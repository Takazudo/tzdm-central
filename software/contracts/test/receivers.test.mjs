import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { isDeepStrictEqual } from 'node:util'
import * as law from '../../dsp/receivers.mjs'
import { manifest } from '../../panels/manifest.mjs'
import * as v3 from '../rack-v3.mjs'
import { receivers } from '../receivers.mjs'
import { registry } from '../registry-v2.mjs'
import { createInstance, registry as extended } from '../registry-v3.mjs'
import { variants } from '../variants.mjs'

const read = path => readFileSync(new URL(path, import.meta.url), 'utf8')
const groups = ['params', 'inputs', 'outputs']
const { descriptor } = v3
const near = (a, b, e = 1e-9, why) => assert(Math.abs(a - b) <= e, `${a} is not ${b} ${why ?? ''}`)
const base = r => registry.find(({ model, variant }) => variant.model === r.model && model.revision === r.from)

test('the new tuples bind exactly the inputs that the default tuples leave out', () => {
  const { faces } = manifest({ variants, registry: extended, descriptor })
  const ids = []
  for (const r of receivers) {
    const face = faces[r.variant]
    const bound = new Set(Object.values(base(r).variant.panel.bindings).map(b => b.ref))
    const missing = face.parts.filter(p => p.kind === 'in' && !bound.has(p.ref)).map(p => p.ref)
    assert.deepEqual(Object.values(r.inputs).map(b => b.ref).sort(), missing.sort(), r.model)
    const used = groups.flatMap(g => Object.values(r[g])).map(b => b.ref)
    assert.equal(new Set(used).size, used.length)
    for (const { ref, name } of groups.flatMap(g => Object.values(r[g]))) {
      assert(!bound.has(ref), ref)
      assert.equal(face.parts.find(p => p.ref === ref).name, name)
    }
    for (const [id, { ref, spec }] of Object.entries(r.inputs)) {
      const { jack, signal } = face.parts.find(p => p.ref === ref)
      assert.equal(spec.label, signal)
      assert.deepEqual([...spec.kinds].sort(), [...jack.kinds].sort(), id)
      assert.equal(spec.normalV, 0)
      if (jack.high_v) assert.deepEqual([spec.response.highV, spec.response.lowV], [jack.high_v, jack.low_v])
      if (spec.response.voltsPerUnit) assert.equal(spec.response.voltsPerUnit, jack.full_v)
      ids.push(r.model + '.' + id)
    }
  }
  assert.equal(ids.length, 14)
})

const slots = {
  'tzdm-osc': {
    params: ['hz', null, 'fm-depth', 'pw', 'pwm-depth', 'sync-mode'],
    inputs: [null, 'pitch', 'fm', 'pwm', 'sync'],
    outputs: ['sin', 'tri', 'saw', 'pul', null],
  },
  'tzdm-ar': { params: ['rise', 'fall', null], inputs: [null, 'sig', 'rise-cv', 'fall-cv'], outputs: ['env', null] },
  'tzdm-vcf': {
    params: ['freq', 'res', 'depth', 'res-depth', 'gain', 'gain-depth'],
    inputs: ['in', 'freq-cv', 'res-cv', 'gain-cv'],
    outputs: ['lp', 'out'],
  },
  'tzdm-mix4': {
    params: ['level1', 'depth', 'master', 'level2', 'level3', 'level4', 'depth2', 'depth3', 'depth4', 'master-depth'],
    inputs: ['in1', 'cv1', 'in2', 'in3', 'in4', 'cv2', 'cv3', 'cv4', 'master-cv'],
    outputs: ['out'],
  },
}

test('existing IDs keep their slots, and the eight default tuples stay as they are', () => {
  for (const r of receivers) {
    const old = base(r)
    for (const g of groups) {
      // Both lists in full and in order. A moved slot would change saved host bindings.
      assert.deepEqual(r.slots[g], slots[r.model][g], `${r.model} ${g}`)
      assert.deepEqual(r.slots[g].slice(0, old.slots[g].length), old.slots[g], `${r.model} ${g}`)
      const added = r.slots[g].slice(old.slots[g].length)
      assert.deepEqual(new Set(added), new Set(Object.keys(r[g])), `${r.model} ${g}`)
      assert.equal(added.length, Object.keys(r[g]).length)
    }
    const depends = Object.values(r.inputs).flatMap(({ spec: { response: x } }) => [x.addTo, x.scaleBy, x.scales]).filter(Boolean)
    for (const id of depends) assert([...r.slots.params, ...r.slots.inputs].includes(id), id)
    assert(!registry.some(({ variant, model }) => variant.model === r.model && model.revision === r.revision))
  }
  assert.equal(registry.length, 8)
  assert.deepEqual(extended.slice(0, 8), registry)
  assert.deepEqual(extended.slice(8).map(e => e.code), [13, 14, 15, 16])
  const source = read('../../engine/wide.h')
  assert(source.includes('TZDM_OSC3 = 13, TZDM_AR3, TZDM_VCF2, TZDM_MIX42'))
})

test('all four exceed ABI 2 and fit the private 12/8/12 plan, so none needs feature 0x10000', () => {
  const source = read('../../engine/wide.h')
  const limit = name => Number(source.match(new RegExp(name + ' = (\\d+)'))[1])
  const wide = { inputs: limit('TZDM_WIDE_INPUTS'), outputs: 8, params: limit('TZDM_WIDE_PARAMS') }
  const size = r => groups.map(g => r.slots[g].length)
  assert.deepEqual(receivers.map(size), [[6, 5, 5], [3, 4, 2], [6, 4, 2], [10, 9, 1]])
  for (const r of receivers) {
    assert(r.slots.inputs.length > 3)
    for (const g of groups) assert(r.slots[g].length <= wide[g], r.model)
  }
})

test('static laws match the hand-worked vectors', () => {
  const { note, ...sets } = JSON.parse(read('vectors-receivers.json'))
  let count = 0
  for (const [name, cases] of Object.entries(sets)) for (const { args, is, why } of cases) {
    near(law[name](...args), is, 1e-12, `${name}: ${why}`)
    ++count
  }
  assert.equal(count, 31)
  for (const bad of [NaN, Infinity, -Infinity]) assert.equal(law.volts(bad), 0)
})

test('the contract states each law, and the reference uses the same numbers', () => {
  const unit = (addTo, scaleBy) => ({ addTo, scaleBy, voltsPerUnit: 5 })
  const signal = { signal: 'bipolar' }
  const response = Object.fromEntries(receivers.map(r =>
    [r.model.slice(5), Object.fromEntries(Object.entries(r.inputs).map(([id, { spec }]) => [id, spec.response]))]))
  assert.deepEqual(response, {
    osc: {
      fm: { addTo: 'pitch', scaleBy: 'fm-depth', octavesPerVolt: 0.5 },
      pwm: { addTo: 'pw', scaleBy: 'pwm-depth', dutyPerVolt: 0.0904 },
      sync: { highV: 2, lowV: 0.5, edge: 'rising' },
    },
    ar: { 'rise-cv': { scales: 'rise', octavesPerVolt: 1 }, 'fall-cv': { scales: 'fall', octavesPerVolt: 1 } },
    vcf: { 'res-cv': unit('res', 'res-depth'), 'gain-cv': unit('gain', 'gain-depth') },
    mix4: {
      in2: signal, in3: signal, in4: signal,
      cv2: unit('level2', 'depth2'), cv3: unit('level3', 'depth3'), cv4: unit('level4', 'depth4'),
      'master-cv': unit('master', 'master-depth'),
    },
  })
  const { osc, ar, vcf, mix4 } = response
  near(law.octaves(null, 1, 1), osc.fm.octavesPerVolt)
  near(law.duty(0.5, 1, 1) - 0.5, osc.pwm.dutyPerVolt)
  for (const id of ['rise-cv', 'fall-cv']) near(Math.log2(law.stageSeconds(0.1, 1) / 0.1), ar[id].octavesPerVolt)
  for (const { voltsPerUnit } of [...Object.values(vcf), mix4.cv2, mix4.cv3, mix4.cv4, mix4['master-cv']])
    near(law.amount(0, 1, 1), 1 / voltsPerUnit)
  const { gate } = new law.Osc3(48000)
  assert.deepEqual([gate.highV, gate.lowV], [osc.sync.highV, osc.sync.lowV])

  const [o, , v] = receivers
  assert.deepEqual([o.params['sync-mode'].spec.values, o.params['sync-mode'].spec.default], [['off', 'hard'], 0])
  const { min, max, default: initial } = o.params.pw.spec
  assert.deepEqual([min, max, initial], [0.036, 0.94, 0.5])
  assert.deepEqual(Object.values(v.outputs).map(b => [b.ref, b.name, b.spec.kinds]), [['J8', 'OUT', ['audio', 'cv']]])
  for (const r of receivers) for (const [id, { spec }] of Object.entries(r.params)) {
    if (id.includes('depth')) assert.deepEqual([spec.min, spec.max, spec.default, spec.centreClick], [-1, 1, 0, true], id)
    else if (/gain|level/.test(id)) assert.deepEqual([spec.min, spec.max, spec.default], [0, 1, 0], id)
  }
})

test('the shared octave polynomial is within 3e-13 of the exact power', () => {
  for (let v = -18; v <= 22; v += 1 / 64) near(law.ratio(v) / 2 ** v, 1, 3e-13, v)
  for (let v = -18; v <= 18; ++v) assert.equal(law.ratio(v), 2 ** v)
})

const rates = [24000, 44100, 48000, 96000]
const run = (unit, frames, knobs, jacks) =>
  Array.from({ length: frames }, (_, i) => unit.process(knobs, typeof jacks === 'function' ? jacks(i) : jacks))

// Report one frame. The diff of two long traces takes gigabytes.
function same(actual, expected, label = '') {
  assert.equal(actual.length, expected.length, label)
  const i = actual.findIndex((x, n) => !isDeepStrictEqual(x, expected[n]))
  if (i >= 0) assert.deepEqual(actual[i], expected[i], `${label} frame ${i}`)
}

test('an empty jack and a connected 0 V sound the same at full depth, in every model', () => {
  const pairs = [
    [law.Osc3, { hz: 220, fmDepth: 1, pwmDepth: 1, mode: 'hard' }, {}, { fm: 0, pwm: 0, sync: 0 }],
    [law.Ar3, { rise: 0.01, fall: 0.02 }, { sig: 5 }, { sig: 5, riseCv: 0, fallCv: 0 }],
    [law.Vcf2, { resDepth: 1, gain: 0.5, gainDepth: -1 }, { in: 3 }, { in: 3, resCv: 0, gainCv: 0 }],
    [law.Mix42, { levels: [1, 1, 1, 1], depths: [1, 1, 1, 1], masterDepth: 1, master: 0.5 },
      { ins: [1, null, null, null], cvs: [null, null, null, null] }, { ins: [1, 0, 0, 0], cvs: [0, 0, 0, 0], masterCv: 0 }],
  ]
  for (const [Unit, knobs, empty, zero] of pairs)
    same(run(new Unit(48000), 2000, knobs, empty), run(new Unit(48000), 2000, knobs, zero), Unit.name)
})

test('FM changes the cycle count by the worked ratio', () => {
  for (const rate of rates) for (const [fm, ratio] of [[2, 2], [-2, 0.5], [null, 1]]) {
    const tri = run(new law.Osc3(rate), rate, { hz: 100, fmDepth: 1 }, { fm }).map(x => x.tri)
    const cycles = tri.filter((v, i) => i && v >= 0 && tri[i - 1] < 0).length
    near(cycles, 100 * ratio, 1)
  }
})

test('PWM sets the mean of PUL and leaves SIN, TRI and SAW alone', () => {
  const plain = run(new law.Osc3(48000), 48000, { hz: 100 }, {})
  for (const [pwm, width] of [[null, 0.5], [2.5, 0.726], [-2.5, 0.274], [12, 1], [-12, 0]]) {
    const wave = run(new law.Osc3(48000), 48000, { hz: 100, pwmDepth: 1 }, { pwm })
    near(wave.reduce((s, x) => s + x.pul, 0) / 48000, 10 * width - 5, 0.02, pwm)
    for (const id of ['sin', 'tri', 'saw']) same(wave.map(x => x[id]), plain.map(x => x[id]), id)
  }
})

test('hard sync restarts once per rising edge, with hysteresis and no edge from the switch', () => {
  const levels = [0, 1.9, 2, 5, 1, 2.5, 0.5, 1.9, 2, null, 5]
  const unit = new law.Osc3(48000)
  const starts = levels.map(sync => unit.process({ hz: 440, mode: 'hard' }, { sync }).tri === -5)
  // Frame 0 is the natural start. 1 V does not rearm. 0.5 V and an unplugged cable do.
  assert.deepEqual(starts.flatMap((s, i) => s ? [i] : []), [0, 2, 8, 10])
  const late = new law.Osc3(48000)
  run(late, 10, { hz: 440 }, { sync: 5 })
  assert.notEqual(late.process({ hz: 440, mode: 'hard' }, { sync: 5 }).tri, -5)
  same(run(new law.Osc3(48000), 500, { hz: 440 }, i => ({ sync: i % 50 < 25 ? 5 : 0 })), run(new law.Osc3(48000), 500, { hz: 440 }, {}))
  assert.throws(() => unit.process({ mode: 'soft' }, {}), RangeError)
})

test('AR CV scales only its own stage and can move during it', () => {
  for (const rate of rates) {
    const stages = jacks => {
      const env = run(new law.Ar3(rate), Math.round(rate * 0.3), { rise: 0.02, fall: 0.04 }, i => ({ sig: i < rate * 0.1 ? 5 : 0, ...jacks }))
      return [env.indexOf(8) / rate, (env.indexOf(0, rate * 0.1) - Math.ceil(rate * 0.1)) / rate]
    }
    for (const [jacks, rise, fall] of [[{}, 0.02, 0.04], [{ riseCv: 1 }, 0.04, 0.04], [{ riseCv: -1 }, 0.01, 0.04], [{ fallCv: 1 }, 0.02, 0.08], [{ fallCv: -2 }, 0.02, 0.01]]) {
      const [a, b] = stages(jacks)
      near(a, rise, 2.01 / rate)
      near(b, fall, 2.01 / rate)
    }
  }
  // 10 ms at 8 V / 20 ms, then the same knob at twice the time.
  const moved = run(new law.Ar3(48000), 961, { rise: 0.02 }, i => ({ sig: 5, riseCv: i < 480 ? 0 : 1 }))
  near(moved[480], 4)
  near(moved[960], 6)
})

test('RES CV sets LP at the cutoff to 1 / damping, GAIN CV moves OUT only', () => {
  const freq = Math.log(1000 / 20) / Math.log(900), rate = 48000
  const sine = i => Math.sin(2 * Math.PI * 1000 * i / rate)
  for (const [resCv, damping] of [[null, 2], [0, 2], [2.5, 1.125], [5, 0.25]]) {
    const out = run(new law.Vcf2(rate), rate / 2, { freq, res: 0, resDepth: 1 }, i => ({ in: sine(i), resCv }))
    near(Math.max(...out.slice(-4800).map(x => Math.abs(x.lp))), 1 / damping, 0.01, resCv)
  }
  const shut = run(new law.Vcf2(rate), 2000, { gainDepth: 1 }, i => ({ in: sine(i), gainCv: 0 }))
  const open = run(new law.Vcf2(rate), 2000, { gainDepth: 1 }, i => ({ in: sine(i), gainCv: 5 }))
  same(open.map(x => x.lp), shut.map(x => x.lp))
  assert(shut.every(x => x.out === 0))
  open.forEach((x, i) => near(x.out, sine(i)))
})

test('each MIX4 channel has its own gain, and the master CV scales all of them', () => {
  const none = [null, null, null, null]
  for (let n = 0; n < 4; ++n) {
    const only = (v, rest = null) => none.map((_, i) => i === n ? v : rest)
    const mix = (ins, cvs, masterCv = null, masterDepth = 0, master = 1) =>
      new law.Mix42(48000).process({ levels: [0, 0, 0, 0], depths: [1, 1, 1, 1], master, masterDepth }, { ins, cvs, masterCv })
    near(mix(only(4), only(2.5)), 2)
    near(mix(only(null, 4), only(5)), 0)
    near(mix([4, 4, 4, 4], only(5)), 4)
    near(mix(only(4), only(5), 2.5, 1, 0), 2)
    near(mix(only(4), only(5), 5, -1), 0)
  }
})

// The arithmetic of Osc2 in voice.zig, kept here so a change of the reference shows
// without Zig. receiver-test.mjs compares the real kernels on the site workflow.
function osc2Tri(rate, hz, pitch, frames) {
  const whole = Math.floor(pitch + 0.5), x = (pitch - whole) * Math.LN2
  let p = 1
  for (let i = 0; i < 10; ++i) p = 1 + x * p / (10 - i)
  const step = Math.min(hz * (2 ** whole * p), 0.45 * rate) / rate
  let phase = 0
  return Array.from({ length: frames }, () => {
    const tri = 5 * (1 - 4 * Math.abs(phase - 0.5))
    phase += step
    if (phase >= 1) phase -= 1
    return tri
  })
}

test('with the new jacks empty, OSC keeps the pitch arithmetic of revision 2 for a full second', () => {
  for (const [rate, hz, pitch] of [[48000, 440, 5.5], [48000, 440, -5.5], [44100, 110, 7 / 12], [96000, 440, 5.5], [48000, 55, 12]]) {
    const old = osc2Tri(rate, hz, pitch, rate)
    const now = run(new law.Osc3(rate), rate, { hz }, { pitch })
    const worst = old.reduce((e, v, i) => Math.max(e, Math.abs(v - now[i].tri)), 0)
    assert(worst <= 1e-8, `${rate} Hz, ${hz} Hz, ${pitch} V: ${worst} V`)
  }
})

test('saved racks hold a switch as a whole position, and every new control in range', () => {
  const { saveRack } = v3
  const rack = (model, params) => {
    const m = createInstance('a', model, receivers.find(r => r.model === model).revision)
    return { format: 'tzdm.rack', version: 3,
      sound: { modules: [{ ...m, params: { ...m.params, ...params } }], cables: [], monitor: null },
      bindings: { macros: [], legacy: [] },
      layout: { cameras: { rack: { panX: 0, panY: 0, zoom: 1 }, diagram: { panX: 0, panY: 0, zoom: 1 } },
        diagram: { positions: [{ id: 'a', x: 0, y: 0 }] },
        rack: { rows: [{ id: 'r', u: 3, hp: 84 }], placements: [{ id: 'a', row: 'r', left: 0, locked: false }] } } }
  }
  for (const r of receivers) for (const [id, { spec }] of Object.entries(r.params)) {
    for (const value of [spec.min, spec.max, spec.default]) {
      const text = saveRack(rack(r.model, { [id]: value }))
      assert.equal(v3.openPatch(text).rack.sound.modules[0].params[id], value)
    }
    for (const value of [spec.min - .01, spec.max + .01, NaN, null, 'off', ...spec.type === 'choice' ? [.5] : []])
      assert.throws(() => saveRack(rack(r.model, { [id]: value })), { code: 'RANGE' }, id)
  }
  const old = rack('tzdm-osc', {})
  old.sound.modules[0].revision = 4
  assert.throws(() => saveRack(old), { code: 'TUPLE' })
})
