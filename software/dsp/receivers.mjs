// Offline reference for the inputs in ../contracts/receivers.mjs. It is the
// oracle for later kernels, not a kernel: no engine, worklet or build uses it.
// Names, smoothing and sample order follow processors.hpp and voice.zig.
const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x))
const fraction = x => x - Math.floor(x)

// Same operations as ratio() in voice.zig. 2 ** x differs by up to 2e-13, which
// the oscillator phase adds up to more than 1e-8 V within a second.
export function ratio(octaves) {
  const whole = Math.floor(octaves + 0.5), x = (octaves - whole) * Math.LN2
  let p = 1
  for (let i = 0; i < 10; ++i) p = 1 + x * p / (10 - i)
  return 2 ** whole * p
}

// A jack is null when nothing is plugged in, otherwise a voltage.
export const volts = jack => jack === null || !Number.isFinite(jack) ? 0 : clamp(jack, -12, 12)

export const octaves = (pitch, fmDepth, fm) => volts(pitch) + 0.5 * fmDepth * volts(fm)
export const duty = (pw, pwmDepth, pwm) => clamp(pw + 0.0904 * pwmDepth * volts(pwm), 0, 1)
export const stageSeconds = (seconds, cv) => clamp(seconds * ratio(volts(cv)), 0.001, 10)
export const amount = (level, depth, cv) => clamp(level + depth * volts(cv) / 5, 0, 1)
export const mixSum = (channels, master) =>
  clamp(channels.reduce((sum, { jack, gain }) => sum + volts(jack) * gain, 0), -11, 11) * master

export class Gate {
  constructor(high, low) { Object.assign(this, { highV: high, lowV: low, high: false }) }
  rises(jack) {
    const before = this.high, v = volts(jack)
    if (v >= this.highV) this.high = true
    if (v <= this.lowV) this.high = false
    return this.high && !before
  }
}

class Slew {
  constructor(rate) { this.k = 1 / (1 + 0.004 * rate); this.now = null }
  step(targets) {
    this.now = this.now === null ? { ...targets } : Object.fromEntries(Object.entries(targets).map(([id, to]) => {
      const from = this.now[id]
      return [id, Math.abs(to - from) < 1e-12 ? to : from + this.k * (to - from)]
    }))
    return this.now
  }
}

function blep(phase, step) {
  if (phase < step) return -((1 - phase / step) ** 2)
  if (phase > 1 - step) return (1 - (1 - phase) / step) ** 2
  return 0
}

export class Osc3 {
  constructor(rate) { this.rate = rate; this.phase = 0; this.slew = new Slew(rate); this.gate = new Gate(2, 0.5) }
  process({ mode = 'off', ...knobs }, { pitch = null, fm = null, pwm = null, sync = null }) {
    if (mode !== 'off' && mode !== 'hard') throw new RangeError('No law for this sync mode')
    const k = this.slew.step({ hz: 110, fmDepth: 0, pw: 0.5, pwmDepth: 0, ...knobs })
    // Follow the jack in every mode, so choosing hard cannot invent an edge.
    if (this.gate.rises(sync) && mode === 'hard') this.phase = 0
    const step = Math.min(k.hz * ratio(octaves(pitch, k.fmDepth, fm)), 0.45 * this.rate) / this.rate
    const p = this.phase, width = duty(k.pw, k.pwmDepth, pwm)
    this.phase = fraction(p + step)
    const tri = 1 - 4 * Math.abs(p - 0.5)
    const edge = blep(p, step)
    const pulse = (p < width ? 1 : -1) + edge - blep(fraction(p - width), step)
    return { sin: 5 * Math.sin(tri * Math.PI / 2), tri: 5 * tri, saw: 5 * (2 * p - 1 - edge), pul: 5 * pulse }
  }
}

export class Ar3 {
  constructor(rate) { this.rate = rate; this.env = 0; this.slew = new Slew(rate); this.gate = new Gate(2, 1.2) }
  process({ rise = 0.18, fall = 0.76 }, { sig = null, riseCv = null, fallCv = null }) {
    const k = this.slew.step({ rise, fall })
    this.gate.rises(sig)
    const out = this.env
    this.env += this.gate.high ? 8 / (stageSeconds(k.rise, riseCv) * this.rate) : -8 / (stageSeconds(k.fall, fallCv) * this.rate)
    if (this.env >= 8 - 1e-9) this.env = 8
    if (this.env <= 1e-9) this.env = 0
    return out
  }
}

export class Vcf2 {
  constructor(rate) { this.rate = rate; this.band = 0; this.low = 0; this.slew = new Slew(rate) }
  process(knobs, { in: jack = null, freqCv = null, resCv = null, gainCv = null }) {
    const k = this.slew.step({ freq: 0.35, res: 0.3, depth: 0.3, resDepth: 0, gain: 0, gainDepth: 0, ...knobs })
    const hz = clamp(20 * ratio(k.freq * Math.log2(900) + k.depth * volts(freqCv)), 20, Math.min(18000, 0.45 * this.rate))
    const g = Math.tan(Math.PI * hz / this.rate)
    const damping = 2 - 1.75 * amount(k.res, k.resDepth, resCv)
    const bp = (this.band + g * (volts(jack) - this.low)) / (1 + g * (g + damping))
    const lp = this.low + g * bp
    this.band = clamp(2 * bp - this.band, -48, 48)
    this.low = clamp(2 * lp - this.low, -48, 48)
    return { lp: clamp(lp, -12, 12), out: volts(jack) * amount(k.gain, k.gainDepth, gainCv) }
  }
}

export class Mix42 {
  constructor(rate) { this.slew = new Slew(rate) }
  // Four entries each in levels, depths, ins and cvs, channel 1 first.
  process({ levels, depths, master = 1, masterDepth = 0 }, { ins, cvs, masterCv = null }) {
    const k = this.slew.step({ ...levels, ...Object.fromEntries(depths.map((v, i) => ['d' + i, v])), master, masterDepth })
    const channels = ins.map((jack, i) => ({ jack, gain: amount(k[i], k['d' + i], cvs[i]) }))
    return mixSum(channels, amount(k.master, k.masterDepth, masterCv))
  }
}
