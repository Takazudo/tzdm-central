// Offline, nominal voltage oracles for #343. Only comparisons with the
// existing receiver references below exercise any code outside this file.
import assert from 'node:assert/strict'
import test from 'node:test'
import { Ar3, Mix42, Osc3, Vcf2 } from '../dsp/receivers.mjs'

const clip = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const near = (v, expected) => assert.ok(Math.abs(v - expected) <= 1e-8, `${v} vs ${expected}`)
const rates = [8000, 24000, 36000, 44100, 48000, 96000, 384000]

// Sample 0 is the first ready frame. The phase spans a full 0–8 V ramp.
// A direction change preserves the voltage, including on a curved segment.
function envelope(rate) {
  let env = 0, high = false, gate = false, state = 'idle', pulse = 0
  return ({ sig = 0, press = false, mode = 'ar', curved = false, stage = 'rise',
    rise = 0.016, fall = 0.016, riseCv = 0, fallCv = 0 } = {}) => {
    high = sig >= 2 || (high && sig > 1.2)
    const edge = !gate && (high || press)
    gate = high || press
    if (state === 'hold' && mode !== 'asr') state = 'fall'
    if (mode === 'asr' && !gate && (state === 'rise' || state === 'hold')) state = 'fall'
    if (edge && (state === 'fall' || state === 'idle')) {
      if (env < 7.98) state = 'rise'
      else if (mode === 'asr') state = 'hold' // Top still asserted. Resume charging without a stage pulse.
    }
    if (mode === 'loop' && state === 'idle' && !pulse) state = 'rise'
    const sample = {
      env, bip: 1.25 * env - 5, stg: stage === state ? 5 : 0, eoc: pulse ? 5 : 0,
      lamps: ['rise', 'fall'].map(part => part === state ? env / 8 : 0),
    }
    if (pulse) pulse--
    if (state === 'rise' || state === 'fall' || (state === 'hold' && env < 8)) {
      const up = state !== 'fall'
      const duration = up ? rise * 2 ** riseCv : fall * 2 ** fallCv
      const remaining = up ? 1 - env / 8 : env / 8
      const u = (curved ? Math.sqrt(remaining) : remaining) - 1 / (rate * duration)
      if (u > 1e-10) {
        const distance = 8 * (curved ? u * u : u)
        env = up ? 8 - distance : distance
      } else {
        env = up ? 8 : 0
        state = up ? (mode === 'asr' ? 'hold' : 'fall') : 'idle'
        if (!up && !pulse) pulse = Math.round(0.0033 * rate)
      }
    }
    return sample
  }
}

test('AR · held-high one shot, OR gate, retrigger, STG, EOC and delayed downstream edge', () => {
  const step = envelope(8000), downstream = envelope(8000)
  const times = { riseCv: -4, fallCv: -4 } // 1 ms = 8 frames each
  let wire = 0
  const trace = Array.from({ length: 52 }, (_, n) => {
    const source = step({ ...times, sig: n < 10 || n >= 12 ? 5 : 0,
      press: n === 9, stage: n < 8 ? 'rise' : 'fall' })
    const next = downstream({ ...times, sig: wire })
    wire = source.eoc
    return { ...source, next: next.env }
  })
  // No extra launch on button down under SIG. Second edge at 12 interrupts the fall.
  assert.deepEqual(trace.slice(0, 25).map(s => s.env),
    [0,1,2,3,4,5,6,7,8,7,6,5,4,5,6,7,8,7,6,5,4,3,2,1,0])
  assert.deepEqual(trace[4].lamps, [0.5, 0])
  assert.deepEqual(trace[12].lamps, [0.5, 0])
  assert.deepEqual(trace[20].lamps, [0, 0.5])
  for (const [n, s] of trace.entries()) {
    assert.equal(s.stg, n < 12 || (n >= 16 && n < 24) ? 5 : 0)
    assert.equal(s.eoc, n >= 24 && n < 50 ? 5 : 0)
  }
  assert.deepEqual([0, 4, 8, 24].map(n => trace[n].bip), [-5, 0, 5, -5])
  assert.deepEqual(trace.slice(24, 28).map(s => s.next), [0, 0, 1, 2])
})

test('AR · a fall during EOC leaves the first pulse width unchanged, then EOC re-arms', () => {
  const step = envelope(48000)
  // 1 ms rise and fall. Trigger every 2.5 ms, faster than the 3.3 ms one-shot.
  const bottoms = []
  let previous = 0
  for (let n = 0; n <= 500; n++) {
    const { env, eoc } = step({ sig: [0, 120, 240].includes(n) ? 5 : 0, riseCv: -4, fallCv: -4 })
    if (env === 0 && previous > 0) bottoms.push(n)
    previous = env
    assert.equal(eoc, (n >= 96 && n < 254) || (n >= 336 && n < 494) ? 5 : 0, `frame ${n}`)
  }
  assert.deepEqual(bottoms, [96, 216, 336])
})

test('AR · only ASR accepts a new gate within 20 mV of the peak', () => {
  for (const mode of ['ar', 'loop', 'asr']) {
    const step = envelope(48000)
    const tick = press => step({ mode, rise: 0.01, fall: 1, press })
    for (let n = 0; n < 481; n++) tick(true)
    const trace = [false, true, true, true, true].map(tick)
    const drop = 8 / 48000
    for (const [n, s] of trace.entries()) {
      const fallingFrames = mode === 'asr' ? (n === 1 ? 1 : 0) : n + 1
      near(s.env, 8 - drop * fallingFrames)
      assert.equal(s.eoc, 0)
      assert.equal(s.stg, 0)
      if (mode === 'asr' && n > 0) assert.deepEqual(s.lamps, [0, 0])
    }
  }
})

test('AR · early ASR release, manual hold, mode changes and curved segments', () => {
  const step = envelope(8000)
  const tick = (press, mode = 'asr') => step({ press, mode, riseCv: -4, fallCv: -4 })
  assert.deepEqual([true, true, false, true, true].map(p => tick(p).env), [0, 1, 2, 1, 2])
  for (let n = 0; n < 5; n++) tick(true)
  assert.deepEqual(tick(true), { env: 8, bip: 5, stg: 0, eoc: 0, lamps: [0, 0] })
  assert.equal(tick(true, 'ar').env, 8)
  assert.equal(tick(true, 'ar').env, 7)
  const curve = envelope(8000)
  const samples = Array.from({ length: 17 }, (_, n) =>
    curve({ sig: n === 0 ? 5 : 0, riseCv: -4, fallCv: -4, curved: true }))
  for (const [i, v] of [[0, 0], [4, 6], [8, 8], [12, 2], [16, 0]]) near(samples[i].env, v)
})

test('AR · automatic LOOP waits for EOC at each rate, ASR agrees with revision 3', () => {
  for (const rate of rates) {
    const loop = envelope(rate), asr = envelope(rate), shipped = new Ar3(rate)
    const rise = 0.01, fall = 0.02, riseCv = 1, fallCv = -1
    const end = Math.round(0.03 * rate), restart = end + Math.round(0.0033 * rate)
    for (let n = 0; n <= restart; n++) {
      const sig = n < 0.02 * rate ? 2 : 1.2
      const args = { rise, fall, riseCv, fallCv }
      const s = loop({ ...args, mode: 'loop' })
      assert.equal(s.eoc, n >= end && n < restart ? 5 : 0)
      assert.equal(s.stg, n < 0.02 * rate || n === restart ? 5 : 0)
      near(asr({ ...args, mode: 'asr', sig }).env, shipped.process({ rise, fall }, { sig, riseCv, fallCv }))
    }
  }
})

// Nominal design pitch around C2. For soft sync, an edge close to a wrap
// halves the phase error. The capture width and correction are project choices.
function pitch({ oct = 0, tune = 0, fine = 0, lfo = false, cv = 0, fm = 0, depth = 0 }, rate = 48000) {
  const octaves = oct + tune * 250 / 124 + fine * 250 / 2490 + cv + 0.5 * fm * depth
  return Math.min(0.45 * rate, 65.41 * 2 ** octaves / (lfo ? 101 : 1))
}
function syncPhase(p, mode, edge) {
  if (!edge || mode === 'off') return p
  if (mode === 'hard') return 0
  const error = p - Math.round(p)
  return Math.abs(error) <= 0.125 ? p - error / 2 : p
}

test('OSC · octave, TUNE, FINE, LFO, edge pull, signed FM and PWM', () => {
  near(pitch({ oct: -2 }), 16.3525)
  near(pitch({ oct: 3 }), 523.28)
  near(pitch({ tune: 124 / 250 }), 130.82)
  near(pitch({ fine: -0.996 }), 65.41 * 2 ** -0.1)
  near(pitch({ cv: 1, lfo: true }), 130.82 / 101)
  assert.equal(pitch({ cv: 12 }), 21600)
  assert.deepEqual([0.1, 0.5, 0.9].map(p => syncPhase(p, 'soft', true)), [0.05, 0.5, 0.95])
  assert.equal(syncPhase(0.1, 'soft', false), 0.1)
  assert.equal(syncPhase(0.5, 'off', true), 0.5)
  assert.equal(syncPhase(0.5, 'hard', true), 0)
  for (const [depth, ratio, duty] of [[-1, 0.5, 0.048], [0, 1, 0.5], [1, 2, 0.952]]) {
    near(pitch({ fm: 2, depth }), 65.41 * ratio)
    const osc = new Osc3(48000)
    const period = 480 / ratio
    let positive = 0
    for (let n = 0; n < period; n++) {
      const s = osc.process({ hz: 100, fmDepth: depth, pwmDepth: depth }, { fm: 2, pwm: 5 })
      if (s.pul > 0) positive++
      near(s.sin, -5 * Math.cos(2 * Math.PI * n / period))
      near(s.tri, 5 - 20 * Math.abs(n / period - 0.5))
      if (n === period / 4) near(s.saw, -2.5)
    }
    assert.ok(Math.abs(positive - period * duty) <= 1)
  }
})

test('OSC 3 · hard resets once, re-arms at 0.5 V or unplug, off still follows the edge', () => {
  const osc = new Osc3(48000)
  const trace = [0, 1.8, 2, 2, 0.7, 2, 0.5, 2, null, 2, 2].map((sync, n) =>
    osc.process({ hz: 120, mode: n === 9 ? 'off' : 'hard' }, { sync }).tri)
  const steps = [0, 1, 0, 1, 2, 3, 4, 0, 1, 2, 3]
  trace.forEach((v, n) => near(v, -5 + 0.05 * steps[n]))
})

// Four piecewise-linear turns at the simulated DRV voltages. Beyond the
// fourth turn, use the final slope and a smooth approach to the 11 V rail.
function turns(v) {
  const knots = [[0, 0], [0.4, 3.5], [1.4, -3.5], [2.4, 3.5], [3.5, -3.5]]
  const x = Math.abs(v)
  for (let i = 1; i < knots.length; i++) {
    const [a, start] = knots[i - 1], [b, end] = knots[i]
    if (x <= b) return Math.sign(v) * (start + (end - start) * (x - a) / (b - a))
  }
  return Math.sign(v) * (-3.5 + 14.5 * Math.tanh((x - 3.5) * 7 / (1.1 * 14.5)))
}
function folder(input, { fold = 1, depth = 0, cv = 0, bias = 0, biasCv = 0, level = 1 } = {}) {
  const drive = clip(fold + depth * cv / 5, 0, 1.4)
  const offset = -(5 * bias + biasCv) / 11
  const out = level * (turns(0.75 * input * drive + offset) - turns(offset))
  return { drive, out }
}

test('FOLD · internal turns, polarity, detent, bias, overdrive and silence before DC removal', () => {
  for (const [x, v] of [[0.4, 3.5], [1.4, -3.5], [2.4, 3.5], [3.5, -3.5]]) {
    for (const sign of [1, -1]) {
      near(folder(sign * x / 0.75).out, sign * v)
      for (const delta of [-0.01, 0.01]) assert.ok(Math.abs(turns(sign * (x + delta))) < 3.5)
    }
  }
  near(folder(1, { cv: -5 }).out, 1.05)
  near(folder(1, { cv: 5, depth: -1 }).out, 0)
  near(folder(1, { cv: 5, depth: 1, fold: 0, level: 0.5 }).out, 0.525)
  near(folder(0, { bias: 1, biasCv: -2 }).out, 0)
  near(folder(1, { bias: 0.22 }).out, folder(1, { biasCv: 1.1 }).out)
  assert.ok(folder(1, { bias: 0.22 }).out > -folder(-1, { bias: 0.22 }).out)
  const hot = folder(12, { cv: 5, depth: 1 })
  assert.equal(hot.drive, 1.4)
  assert.ok(hot.out > 10 && hot.out <= 11)
})

test('B-MULT · hot insertion of silent B opens the normal, the single bank cannot retain B', () => {
  const triple = v => Array(3).fill(clip(v, -10, 10))
  const banks = (units, a, b = null) => {
    if (units === 1 && b !== null) throw new RangeError('No B input')
    const first = triple(a ?? 0)
    return units === 1 ? first : first.concat(triple(b ?? a ?? 0))
  }
  assert.deepEqual(banks(1, null), [0, 0, 0])
  assert.deepEqual(banks(1, -12), [-10, -10, -10])
  assert.throws(() => banks(1, 2, 0), /No B input/)
  assert.deepEqual([null, 0, -5, null].map(b => banks(3, 2, b)), [
    [2, 2, 2, 2, 2, 2], [2, 2, 2, 0, 0, 0], [2, 2, 2, -5, -5, -5], [2, 2, 2, 2, 2, 2],
  ])
})

// Steady-state complex response of the two inverting integrators, obtained
// independently of the sample update by the bilinear transform.
function response(hz, cutoff, res, rate) {
  const w = Math.tan(Math.PI * hz / rate) / Math.tan(Math.PI * cutoff / rate)
  const a = 1 - w * w, b = (2 - 1.75 * res) * w, d = a * a + b * b
  const lp = [a / d, -b / d]
  return { lp, bp: [w * lp[1], -w * lp[0]], hp: lp.map(x => -w * w * x) }
}

test('VCF · spectral separation, BP polarity, independent OUT, signed RES and FREQ CV', () => {
  const rate = 48000
  for (const res of [0, 0.5, 1]) {
    const centre = response(1200, 1200, res, rate)
    near(centre.bp[0], -1 / (2 - 1.75 * res))
    near(centre.lp[1] + centre.hp[1], 0)
    for (const hz of [120, 1200, 12000]) {
      const { lp, bp, hp } = response(hz, 1200, res, rate)
      if (hz < 1200) assert.ok(Math.hypot(...lp) > 90 * Math.hypot(...hp))
      if (hz > 1200) assert.ok(Math.hypot(...hp) > 90 * Math.hypot(...lp))
      if (hz !== 1200) assert.ok(Math.hypot(...bp) < Math.hypot(...centre.bp))
      const filter = new Vcf2(rate)
      const knobs = { freq: 0.5, depth: 1, res: 1, resDepth: -1, gain: 0.5, gainDepth: 1 }
      for (let i = 0; i < 3200; i++) {
        const phase = 2 * Math.PI * hz * i / rate, input = Math.cos(phase)
        const gainCv = [null, 0, 2.5, -2.5][i % 4]
        const s = filter.process(knobs, { in: input, freqCv: 1, resCv: 5 * (1 - res), gainCv })
        near(s.out, input * [0.5, 0.5, 1, 0][i % 4])
        if (i >= 2800) near(s.lp, lp[0] * input - lp[1] * Math.sin(phase))
      }
    }
  }
})

test('MIX4 · independent gains, master only, pre-master limit, clip and recovery', () => {
  const gains = [1, 0.75, 0.5, 0.25]
  const knobs = { levels: [0, 1, 0.5, 0], depths: [1, -1, 0, 0.5], master: 0.5, masterDepth: -1 }
  const mix = new Mix42(48000)
  const checks = (ins, masterCv, expected, clipLamp) => {
    const sum = ins.reduce((s, v, i) => s + (v ?? 0) * gains[i], 0)
    assert.equal(Math.abs(sum) >= 10.5, clipLamp)
    near(mix.process(knobs, { ins, cvs: [5, 1.25, 10, 2.5], masterCv }), expected)
  }
  for (const [i, expected] of [4, 3, 2, 1].entries()) {
    const ins = Array(4).fill(null)
    ins[i] = 4
    checks(ins, -2.5, expected, false)
    checks(ins, 2.5, 0, false)
  }
  checks([5, 4, 2, 4], null, 5, false)
  checks([5, 4, 2, 4], 0, 5, false)
  checks([5, 4, 2, 6], 2.5, 0, true)
  checks([5, 4, 6, 4], 0, 5.5, true)
  checks([-5, -4, -6, -4], 0, -5.5, true)
  checks([3, -4, null, null], 0, 0, false)
  checks([null, null, null, null], -2.5, 0, false)
})
