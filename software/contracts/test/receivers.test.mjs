import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import * as law from '../../dsp/receivers.mjs'
import { manifest } from '../../panels/manifest.mjs'
import { descriptor } from '../rack-v3.mjs'
import { receivers } from '../receivers.mjs'
import { registry } from '../registry-v2.mjs'
import { variants } from '../variants.mjs'

const read = path => readFileSync(new URL(path, import.meta.url), 'utf8')
const groups = ['params', 'inputs', 'outputs']
const near = (a, b, e = 1e-9, why) => assert(Math.abs(a - b) <= e, `${a} is not ${b} ${why ?? ''}`)
const base = r => registry.find(({ model, variant }) => variant.model === r.model && model.revision === r.from)

test('the proposal covers exactly the inputs that the newest tuples leave out', () => {
  const { faces } = manifest({ variants, registry, descriptor })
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

test('existing IDs keep their slots, and nothing here is playable', () => {
  for (const r of receivers) {
    const old = base(r)
    for (const g of groups) {
      old.slots[g].forEach((id, i) => assert.equal(r.slots[g][i], id, `${r.model} ${g} ${i}`))
      const added = r.slots[g].slice(old.slots[g].length)
      assert.deepEqual([...added].sort(), Object.keys(r[g]).sort(), `${r.model} ${g}`)
    }
    const depends = Object.values(r.inputs).flatMap(({ spec: { response: x } }) => [x.addTo, x.scaleBy, x.scales]).filter(Boolean)
    for (const id of depends) assert([...r.slots.params, ...r.slots.inputs].includes(id), id)
    assert(!registry.some(({ variant, model }) => variant.model === r.model && model.revision === r.revision))
  }
  assert.equal(registry.length, 8)
  assert(!read('../package.json').includes('receivers'))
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

const rates = [24000, 44100, 48000, 96000]
const run = (unit, frames, knobs, jacks) =>
  Array.from({ length: frames }, (_, i) => unit.process(knobs, typeof jacks === 'function' ? jacks(i) : jacks))

test('an empty jack and a connected 0 V sound the same at full depth, in every model', () => {
  const pairs = [
    [law.Osc3, { hz: 220, fmDepth: 1, pwmDepth: 1, mode: 'hard' }, {}, { fm: 0, pwm: 0, sync: 0 }],
    [law.Ar3, { rise: 0.01, fall: 0.02 }, { sig: 5 }, { sig: 5, riseCv: 0, fallCv: 0 }],
    [law.Vcf2, { resDepth: 1, gain: 0.5, gainDepth: -1 }, { in: 3 }, { in: 3, resCv: 0, gainCv: 0 }],
    [law.Mix42, { levels: [1, 1, 1, 1], depths: [1, 1, 1, 1], masterDepth: 1, master: 0.5 },
      { ins: [1, null, null, null], cvs: [null, null, null, null] }, { ins: [1, 0, 0, 0], cvs: [0, 0, 0, 0], masterCv: 0 }],
  ]
  for (const [Unit, knobs, empty, zero] of pairs)
    assert.deepEqual(run(new Unit(48000), 2000, knobs, empty), run(new Unit(48000), 2000, knobs, zero), Unit.name)
})

test('FM changes the cycle count by the worked ratio', () => {
  for (const rate of rates) for (const [fm, ratio] of [[2, 2], [-2, 0.5], [null, 1]]) {
    const tri = run(new law.Osc3(rate), rate, { hz: 100, fmDepth: 1 }, { fm }).map(x => x.tri)
    const cycles = tri.filter((v, i) => i && v >= 0 && tri[i - 1] < 0).length
    near(cycles, 100 * ratio, 1)
  }
})

test('PWM sets the mean of PUL and leaves the other waves alone', () => {
  const plain = run(new law.Osc3(48000), 48000, { hz: 100 }, {})
  for (const [pwm, width] of [[null, 0.5], [2.5, 0.726], [-2.5, 0.274], [12, 1], [-12, 0]]) {
    const wave = run(new law.Osc3(48000), 48000, { hz: 100, pwmDepth: 1 }, { pwm })
    near(wave.reduce((s, x) => s + x.pul, 0) / 48000, 10 * width - 5, 0.02, pwm)
    assert.deepEqual(wave.map(x => x.tri), plain.map(x => x.tri))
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
  assert.deepEqual(run(new law.Osc3(48000), 500, { hz: 440 }, i => ({ sync: i % 50 < 25 ? 5 : 0 })), run(new law.Osc3(48000), 500, { hz: 440 }, {}))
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
  assert.deepEqual(open.map(x => x.lp), shut.map(x => x.lp))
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
