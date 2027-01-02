// Independent nominal voltage fixtures. See utilities.md for sources and limits.
// No production imports. A missing jack is null, a plugged silent jack is 0.
import assert from 'node:assert/strict'
import test from 'node:test'

const clip = (v, limit) => Math.max(-limit, Math.min(limit, v))
function near(v, expected, tolerance = 1e-8) {
  if (!(Math.abs(v - expected) <= tolerance)) assert.fail(`${v} outside ${expected} ± ${tolerance}`)
}

// Offline 48 kHz source. Separate random draws with a small shared component,
// octave-spaced low passes for PINK, a difference for BLUE and a leaky sum for BROWN.
function colours(seed) {
  const random = () => {
    seed ^= seed << 13
    seed ^= seed >>> 17
    seed ^= seed << 5
    return (seed >>> 0) / 2147483648 - 1
  }
  const poles = Array.from({ length: 11 }, (_, i) => 1 - Math.exp(-2 * Math.PI * (20 * 2 ** i) / 48000))
  const state = poles.map(() => 0)
  let prev = 0, brown = 0, dc = 0, dcPink = 0
  return () => {
    const white = random()
    const input = (random() + random() + random() + random()) / 2 + 0.1 * white
    let pink = 0
    for (let i = 0; i < poles.length; i++) {
      state[i] += poles[i] * (input - state[i])
      pink += state[i] / Math.sqrt(poles[i])
    }
    dcPink += poles[0] * (pink - dcPink)
    pink -= dcPink
    const blue = pink - prev
    prev = pink
    dc += poles[0] * (white - dc)
    brown += white - dc - poles[0] * brown
    return [white * 5, clip(pink * 0.41, 6.5), clip(blue * 0.48, 6), clip(brown * 0.27, 7)]
  }
}

function slope(signal) {
  // Goertzel power in 16 bins per octave, 16 windows per bin. The sample
  // count is constant, so summing instead of averaging changes only the intercept.
  const size = 4096
  const levels = [16, 32, 64, 128, 256, 512].map(start => {
    let power = 0
    for (let bin = start; bin < 2 * start; bin += start / 16) {
      const c = 2 * Math.cos(2 * Math.PI * bin / size)
      for (let offset = 0; offset < signal.length; offset += size) {
        let x = 0, y = 0
        for (let i = offset; i < offset + size; i++) {
          const next = signal[i] + c * x - y
          y = x
          x = next
        }
        power += x * x + y * y - c * x * y
      }
    }
    return 10 * Math.log10(power)
  })
  return levels.reduce((sum, level, i) => sum + (i - 2.5) * level, 0) / 17.5
}

test('NOISE J1–4 · simultaneous seeded voltages, DC, peak, RMS and dB/octave', () => {
  const next = colours(12203)
  const replay = colours(12203)
  const channels = Array.from({ length: 4 }, () => new Float64Array(65536))
  for (let i = 0; i < channels[0].length; i++) {
    const frame = next()
    if (i < 256) assert.deepEqual(frame, replay())
    frame.forEach((v, j) => { channels[j][i] = v })
  }
  assert.notEqual(colours(12204)()[0], channels[0][0])
  const first = [2.318863536, 1.875260892, 2.195427386, 0.124891238]
  channels.forEach((signal, j) => {
    near(signal[0], first[j])
    near(signal.reduce((a, v) => a + v, 0) / signal.length, 0, 0.03)
    near(Math.sqrt(signal.reduce((a, v) => a + v * v, 0) / signal.length), [2.9, 1.5, 1.35, 1.5][j], 0.1)
    const peak = signal.reduce((a, v) => Math.max(a, Math.abs(v)), 0)
    assert.ok(peak >= 4.9 && peak <= [5.5, 6.5, 6, 7][j], `J${j + 1}: ${peak} V peak`)
    near(slope(signal), [0, -3, 3, -6][j], 0.5)
  })
})

function sampleHold(rate) {
  const frames = Math.ceil(rate * 0.00026)
  let clock = false, pressed = false, trigLeft = 0, buttonLeft = 0, target = 0, out = 0
  return (input, trig, sample = false, travel = 0) => {
    if (!clock && trig >= 1.83 && !trigLeft) trigLeft = frames
    if (!pressed && sample && !buttonLeft) buttonLeft = frames
    clock = clock ? trig > 1.33 : trig >= 1.83
    pressed = sample
    if (trigLeft || buttonLeft) target = clip(input ?? 0, 10)
    if (trigLeft) trigLeft--
    if (buttonLeft) buttonLeft--
    const [a, b, t] = travel <= 0.5
      ? [0.00135, 0.044, travel * 2]
      : [0.044, 1.53, travel * 2 - 1]
    const step = 8 / (rate * a * (b / a) ** t)
    out += clip(target - out, step)
    return { target, out, lamp: Math.max(0, out) }
  }
}

test('SH · J1 hysteresis, aperture closes on time, separate SW1 pulse and release', () => {
  const tick = sampleHold(48000)
  assert.equal(tick(4, 1.82).target, 0)
  for (let i = 0; i < 13; i++) {
    // A low then high inside the first pulse cannot extend the aperture.
    assert.equal(tick(i / 2, i === 1 ? 0 : 1.83).target, i / 2)
  }
  for (const v of [5, 1.34, 5]) assert.equal(tick(-7, v).target, 6)
  assert.equal(tick(-7, 1.33).target, 6)
  assert.equal(tick(-7, 2).target, -7)
  for (let i = 0; i < 13; i++) assert.equal(tick(4, 5, true).target, 4)
  assert.equal(tick(8, 5, true).target, 4)
  assert.equal(tick(8, 5, false).target, 4)
  assert.equal(tick(null, 5, true).target, 0)
})

test('SH · RV1 linear slew at each speed, interrupted ramp, J3 lamp and stable hold', () => {
  for (const rate of [8000, 24000, 36000, 44100, 48000, 96000, 384000]) {
    for (const [travel, seconds] of [[0, 0.00135], [0.5, 0.044], [1, 1.53]]) {
      const tick = sampleHold(rate)
      for (let i = 1; i <= Math.ceil(rate * seconds * 1.25); i++) {
        const { out, lamp } = tick(10, 5, false, travel)
        near(out, Math.min(10, i * 8 / (seconds * rate)))
        near(lamp, out)
      }
    }
  }
  const tick = sampleHold(48000)
  for (let i = 0; i < 132; i++) tick(5, 0, true, 0.5)
  near(tick(-5, 2, false, 0.5).out, 131 / 264)
  for (let i = 0; i < 1500; i++) tick(-5, 2, false, 0.5)
  for (let i = 0; i < 48000; i++) {
    const { out, lamp } = tick(10, 2)
    assert.equal(out, -5)
    assert.equal(lamp, 0)
  }
})

test('AO · RV1 signed scale, RV2 ±5 V, unity J2, magnitude lights and CLIP', () => {
  function ao(input, gain, offsetV, cv) {
    const sum = (input ?? 0) * gain + offsetV + (cv ?? 0)
    const out = clip(sum, 10)
    return [out, Math.abs(input ?? 0), Math.abs(cv ?? 0), Math.abs(out), Math.abs(sum) >= 10]
  }
  assert.deepEqual(ao(8, 0.625, 0, null), [5, 8, 0, 5, false])
  assert.deepEqual(ao(-4, -0.5, 2, -3), [1, 4, 3, 1, false])
  assert.deepEqual(ao(-4, 0, 0, 1), [1, 4, 1, 1, false])
  assert.deepEqual(ao(null, 1, -5, 0), [-5, 0, 0, 5, false])
  assert.deepEqual(ao(6, 1, 5, 0), [10, 6, 0, 10, true])
  assert.deepEqual(ao(-8, 1, -5, -1), [-10, 8, 1, 10, true])
})

test('AB · up=A and down=B per bank, mute and independent gate switching', () => {
  const bank = (a, b, lever) => {
    assert.ok(lever === 'A' || lever === 'B')
    return (lever === 'A' ? a : b) ?? 0
  }
  assert.equal(bank(null, 4, 'A'), 0)
  assert.equal(bank(-5, 0, 'B'), 0)
  assert.throws(() => bank(2, 3, 'centre'))
  const trace = ['A', 'B', 'B', 'A'].map(sw1 => [bank(-1, 5, sw1), bank(10, -7, 'B')])
  assert.deepEqual(trace, [[-1, -7], [5, -7], [5, -7], [-1, -7]])
})

test('MINMAX · reciprocal normals, inserted zero, independent crossings and OR/AND', () => {
  const pair = (a, b) => a == null || b == null ? [a ?? b ?? 0, a ?? b ?? 0] : [Math.max(a, b), Math.min(a, b)]
  assert.deepEqual(pair(null, null), [0, 0])
  assert.deepEqual(pair(null, -5), [-5, -5])
  assert.deepEqual(pair(-5, null), [-5, -5])
  assert.deepEqual(pair(-5, 0), [0, -5])
  const trace = [-2, -1, 1, 2].map((v, i) => [...pair(v, -v), ...pair(i & 1 ? 5 : 0, i & 2 ? 5 : 0)])
  assert.deepEqual(trace, [[2, -2, 0, 0], [1, -1, 5, 0], [1, -1, 5, 0], [2, -2, 5, 5]])
})

test('MIX5 · loaded taper, cancellation, clip before RV6, bipolar D3 onset and recovery', () => {
  function mix(inputs, travel, level) {
    const sum = travel.reduce((v, w, i) => v + (inputs[i] ?? 0) * 1.07 * (2 * w - 1) / (1 + w * (1 - w)), 0)
    return [clip(sum, 11) * level, Math.abs(sum) >= 10.5]
  }
  const gains = [1, 0, 0.5, 0.75, 0.25]
  assert.deepEqual(mix([5, 5, 9, 4, 4], gains, 1), [0, false])
  near(mix([null, null, 0, 1, null], gains, 1)[0], 0.450526316)
  near(mix([null, 5], gains, 1)[0], -5.35)
  for (const sign of [-1, 1]) {
    const full = Array(5).fill(1)
    assert.deepEqual(mix([sign * 5, sign * 5], full, 0), [sign * 0, true])
    assert.deepEqual(mix(Array(5).fill(sign * 5), full, 0.5), [sign * 5.5, true])
    assert.deepEqual(mix([], full, 1), [0, false])
  }
})

test('SEL-V · loaded sliders, three audio/CV detents, positive lamps and MAIN-only OFFSET', () => {
  function select(sliders, inputs, gains, position, offset, depth) {
    const outputs = sliders.map((x, i) => clip(5 * x / (1 + 0.1 * x * (1 - x)) + (inputs[i] ?? 0) * gains[i], 11))
    const main = clip(outputs[position - 1] + (offset ?? 0) * depth, 11)
    return [outputs, main, outputs.map(v => Math.max(0, v))]
  }
  const [fixed, mid] = select([0, 0.5, 1], [], [1, 1, 1], 2, null, 1)
  near(mid, 2.43902439)
  assert.deepEqual(fixed, [0, mid, 5])
  for (const sign of [-1, 1]) {
    for (const [position, value] of [[1, 2 * sign], [2, -sign], [3, 5]]) {
      for (const depth of [-1, 0, 1]) {
        const frame = select([0, 0, 1], [2 * sign, 2 * sign, -3], [1, -0.5, 0], position, 2, depth)
        assert.deepEqual(frame, [[2 * sign, -sign, 5], value + 2 * depth, sign > 0 ? [2, 0, 5] : [0, 1, 5]])
      }
    }
  }
  assert.deepEqual(select([1, 0, 0], [9, 0, 0], [1, 0, 0], 1, 5, 1), [[11, 0, 0], 11, [11, 0, 0]])
})
