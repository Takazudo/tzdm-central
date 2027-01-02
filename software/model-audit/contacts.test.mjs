// Independent, offline expectations for #348. No engine, renderer or firmware imports.
import assert from 'node:assert/strict'
import test from 'node:test'

const banks = [
  ['p.J1', 'p.J2', 'p.J3', 'p.J4'], ['p.J5', 'p.J6', 'p.J7', 'p.J8'], // P-MULT 3U
  ['q.J1', 'q.J2', 'q.J3', 'q.J4'], // P-MULT 1U
  ['s.J1', 's.J2'], ['s.J3', 's.J4'], ['s.J5', 's.J6'], ['s.J7', 's.J8'], // SCOPES 3U
]
const sources = {
  audio: [-5, 5, -2, 3, 0], gate: [0, 5, 5, 0, 0],
  silent: [0, 0, 0, 0, 0], cv: [1, 2, -3, 4, -5],
}

// Collapse each piece of copper to a vertex. Measure cable distance by
// walking from each observation point, including undriven components.
function trace(cables, signals = sources) {
  const vertex = new Map(banks.flatMap((refs, i) => refs.map(ref => [ref, i])))
  for (const end of [...Object.keys(signals), 'in1', 'in2', 'in3', 'in4']) vertex.set(end, end)
  const neighbours = new Map([...vertex.values()].map(v => [v, []]))
  const plugs = new Set()
  for (const [a, b] of cables) {
    for (const ref of [a, b]) {
      if (!vertex.has(ref) || plugs.has(ref)) throw Error('invalid plug')
      plugs.add(ref)
    }
    neighbours.get(vertex.get(a)).push(vertex.get(b))
    neighbours.get(vertex.get(b)).push(vertex.get(a))
  }
  const routes = new Map()
  for (const start of neighbours.keys()) {
    const seen = new Set()
    let driver
    function visit(node, parent, delay) {
      if (seen.has(node)) throw Error('cycle')
      seen.add(node)
      if (Object.hasOwn(signals, node)) {
        if (driver) throw Error('driver clash')
        driver = { samples: signals[node], delay }
      }
      for (const next of neighbours.get(node)) if (next !== parent) visit(next, node, delay + 1)
    }
    visit(start, null, 0)
    routes.set(start, driver)
  }
  return (ref, frames = 7) => {
    assert(vertex.has(ref))
    const driver = routes.get(vertex.get(ref))
    return {
      plugged: plugs.has(ref), floating: !driver,
      volts: Array.from({ length: frames }, (_, i) => driver?.samples[i - driver.delay] ?? 0),
    }
  }
}

test('P-MULT accepts all twelve source positions and three distinct loads per bank', () => {
  for (const bank of banks.slice(0, 3)) for (const source of bank) {
    const others = bank.filter(ref => ref !== source)
    const cables = [['audio', source], ...others.map((ref, i) => [ref, 'in' + (i + 1)])]
    for (const order of [cables, cables.toReversed().map(pair => pair.toReversed())]) {
      const read = trace(order)
      for (const ref of bank) assert.deepEqual(read(ref).volts, [0, -5, 5, -2, 3, 0, 0])
      for (const ref of ['in1', 'in2', 'in3']) assert.deepEqual(read(ref).volts, [0, 0, -5, 5, -2, 3, 0])
    }
  }
})

test('P-MULT has no A→B normal. Floating, unplugged and driven zero are distinct', () => {
  const leads = [['audio', 'p.J1'], ['p.J8', 'in1']]
  const read = trace(leads)
  assert.deepEqual(read('p.J2', 2), { plugged: false, floating: false, volts: [0, -5] })
  assert.deepEqual(read('p.J5', 2), { plugged: false, floating: true, volts: [0, 0] })
  assert.deepEqual(read('p.J8', 2), { plugged: true, floating: true, volts: [0, 0] })
  const zero = trace([...leads, ['silent', 'p.J6']])
  assert.deepEqual(zero('p.J8', 2), { plugged: true, floating: false, volts: [0, 0] })
  assert.throws(() => trace([['q.J5', 'gate']]), /invalid plug/)
})

test('joined banks reject the whole invalid candidate and go cold on driver removal', () => {
  const branch = [['p.J3', 's.J1'], ['s.J2', 'q.J2'], ['q.J1', 'in1']]
  const valid = [['audio', 'p.J4'], ...branch]
  let active = trace(valid)
  for (const [lead, reason] of [
    [['silent', 'q.J3'], /driver clash/], [['p.J1', 'q.J4'], /cycle/],
    [['q.J3', 'q.J4'], /cycle/], [['p.J4', 'in2'], /invalid plug/],
  ]) {
    for (const attempt of [[lead, ...valid], [...valid, lead.toReversed()]]) {
      assert.throws(() => { active = trace(attempt) }, reason)
      assert.deepEqual(active('in1', 9).volts, [0, 0, 0, 0, -5, 5, -2, 3, 0])
    }
  }
  active = trace(branch)
  for (const ref of ['p.J4', 's.J2', 'q.J2']) {
    assert.equal(active(ref).floating, true)
    assert.deepEqual(active(ref, 3).volts, [0, 0, 0])
  }
  assert.deepEqual(trace([['gate', 'p.J1'], ...branch])('in1').volts, [0, 0, 0, 0, 0, 5, 5])
})

test('SCOPES observes each copper pair, including a source on OUT and four rows in series', () => {
  const read = trace([
    ['audio', 's.J1'], ['s.J2', 'in1'], ['gate', 's.J4'], ['s.J3', 'in2'],
    ['silent', 's.J5'], ['s.J6', 'in3'], ['cv', 's.J8'], ['s.J7', 'in4'],
  ])
  for (const [row, samples] of Object.values(sources).entries()) {
    for (const ref of banks[3 + row]) assert.deepEqual(read(ref).volts, [0, ...samples, 0])
    assert.deepEqual(read('in' + (row + 1)).volts, [0, 0, ...samples])
  }
  const chain = trace([['audio', 's.J1'], ['s.J2', 's.J3'], ['s.J4', 's.J5'],
    ['s.J6', 's.J7'], ['s.J8', 'in1']])
  assert.deepEqual(chain('in1', 10).volts, [0, 0, 0, 0, 0, ...sources.audio])
})

const spans = [1, 2, 5, 10] // volts each side of centre
const widths = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000] // ms
const rates = [8000, 24000, 36000, 44100, 48000, 96000, 384000]
const columns = 320

// Ideal voltage comparisons. The firmware reserves six dots above nominal full scale.
function mark(lo, hi, span) {
  const peak = Math.max(-lo, hi)
  return peak > 12 ? 'OVER 12 V' : peak > span * 86 / 80 ? 'CLIP' : ''
}

test('SCOPES voltage ranges and warning priority on both polarities', () => {
  for (const [i, limit] of [1.075, 2.15, 5.375, 10.75].entries()) {
    const span = spans[i]
    assert.equal(mark(-limit, limit, span), '')
    assert.equal(mark(-limit - 0.01, 0, span), 'CLIP')
    assert.equal(mark(0, limit + 0.01, span), 'CLIP')
    assert.equal(mark(-12, 12, span), 'CLIP')
    assert.equal(mark(-12.01, 0, span), 'OVER 12 V')
    assert.equal(mark(0, 12.01, span), 'OVER 12 V')
  }
})

// For known recent extrema, find a rearmed rising edge in a short excerpt.
// This fixture works in volts without quantising to a converter code.
function capture(ms, rate, lo, hi, samples, sinceEdgeMs) {
  if (ms >= 1000) return 'roll'
  if (hi - lo < 0.1) return 'free'
  const level = (lo + hi) / 2
  const arm = level - Math.max((hi - lo) / 8, 6 * 3.2 / (4096 * 0.12))
  let ready = false
  for (const [i, v] of samples.entries()) {
    if (v <= arm) ready = true
    if (ready && v >= level) {
      const fraction = (level - samples[i - 1]) / (v - samples[i - 1])
      return i - 1 + fraction - rate * ms / 10000 // left edge, in sample frames
    }
  }
  return sinceEdgeMs > 600 + ms ? 'free' : 'hold'
}

test('SCOPES 13 full-width settings, rising-edge alignment, flat signal and timeout', () => {
  const frames48k = [48, 96, 240, 480, 960, 2400, 4800, 9600, 24000, 48000, 96000, 240000, 480000]
  for (const [step, ms] of widths.entries()) for (const rate of rates) {
    const width = frames48k[step] * rate / 48000
    const left = capture(ms, rate, -1, 5, [5, 1.9, 2.1, -1, 3], 0)
    if (step >= 9) {
      assert.equal(left, 'roll')
      continue
    }
    // Midpoint 2 V, crossing 3.75 samples into this excerpt. Ignore early jitter.
    assert(Math.abs((3.75 - left) * columns / width - 32) < 1e-9)
    assert.equal(capture(ms, rate, 0, 0.09, [0, 0.09], 0), 'free')
    assert.equal(capture(ms, rate, 0, 5, [5, 0, 0], 600 + ms), 'hold')
    assert.equal(capture(ms, rate, 0, 5, [5, 0, 0], 601 + ms), 'free')
  }
})

// Slow-window reference. Keep extrema, even when several pulses fall in one column.
function picture(samples) {
  const ranges = new Float32Array(2 * columns)
  for (let x = 0; x < columns; x++) {
    const first = Math.floor(x * samples.length / columns)
    const end = Math.floor((x + 1) * samples.length / columns)
    let lo = Infinity, hi = -Infinity
    for (let i = first; i < end; i++) {
      lo = Math.min(lo, samples[i])
      hi = Math.max(hi, samples[i])
    }
    ranges[2 * x] = lo
    ranges[2 * x + 1] = hi
  }
  return ranges
}

test('SCOPES retains opposite single-sample peaks at 500 ms and at every rolling width', () => {
  for (const rate of rates) for (const ms of widths.slice(8)) {
    const samples = new Float32Array(rate * ms / 1000)
    samples.set([-4, 8], samples.length / 2)
    const ranges = picture(samples)
    assert.deepEqual([...ranges.slice(318, 324)], [0, 0, -4, 8, 0, 0])
    assert(ranges.every(Number.isFinite))
  }
})

test('SCOPES proposed 24 Hz one-credit display budget tolerates a stalled consumer', () => {
  const cables = [], signals = {}
  for (const [row, refs] of banks.slice(3).entries()) {
    const name = 'src' + row
    signals[name] = Float32Array.from({ length: 48000 }, (_, i) => (row + 1) * (i % 5 - 2))
    cables.push([name, refs[0]], [refs[1], 'in' + (row + 1)])
  }
  const read = trace(cables, signals)
  const rows = banks.slice(3).map(([ref]) => read(ref, 48000).volts)
  const packet = new Float32Array(4 * columns * 2)
  assert.equal(packet.byteLength, 10240)
  const sent = []
  let busy = false
  for (let frame = 0; frame < 48000; frame += 2000) {
    // The first picture has no acknowledgement for half a second.
    if (frame >= 24000) busy = false
    if (busy) continue
    for (const [row, samples] of rows.entries()) {
      const offset = row * columns * 2
      packet.set(picture(samples.slice(frame, frame + 960)), offset) // 20 ms at 48 kHz
      const peak = 2 * (row + 1)
      // Three samples per column. At startup the previous source sample
      // is zero. Later packets begin on the positive peak of the prior cycle.
      assert.deepEqual([...packet.slice(offset, offset + 4)], [-peak, frame ? peak : 0, 0, peak])
    }
    busy = true
    sent.push(frame)
  }
  assert.deepEqual(sent, [0, 24000, 26000, 28000, 30000, 32000, 34000, 36000, 38000, 40000, 42000, 44000, 46000])
  for (const [row, source] of Object.values(signals).entries()) {
    const thru = read('in' + (row + 1), 48000).volts
    assert.deepEqual(thru, [0, 0, ...source.subarray(0, -2)])
  }
  assert.equal(packet.byteLength * 24, 245760)
})
