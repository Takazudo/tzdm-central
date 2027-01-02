import assert from 'node:assert/strict'
import test from 'node:test'
import { Capture, History } from '../../model-audit/capture.mjs'

test('128 screens can retain 64 distinct delayed rows within the proposed storage budget', () => {
  // @test.gate feeds 64 pairs in series using 64 cables and no extra node.
  const screens = Array.from({ length: 128 }, (_, i) => ({
    id: 's' + Math.floor(i / 4) + '.W' + (i % 4 + 1),
    plugs: i < 63 ? 3 : i === 63 ? 1 : 0, floating: i >= 64,
  }))
  const capture = new Capture(8000, screens)
  assert.deepEqual(capture.rows.map(row => row.id), screens.map(row => row.id))
  assert.equal(capture.histories.length, 64)
  let bytes = 0
  for (const { history } of capture.histories) {
    bytes += history.raw.byteLength
    for (const { pairs } of history.tiers) bytes += pairs.byteLength
  }
  assert.equal(bytes, 13 * 1024 ** 2)
  assert.equal(capture.buffers.length, 2)
  for (const buffer of capture.buffers) assert.equal(buffer.ranges.byteLength, 160 * 1024)
  // Feed the resolved row voltages for a one-sample pulse at frame 250.
  // All rows must show the same snapshot time despite staggered copying.
  const values = new Float32Array(64)
  let packet
  for (let frame = 0; frame < 2 * capture.period; ++frame) {
    values.copyWithin(1, 0)
    values[0] = frame === 251 ? 5 : 0
    packet = capture.push(values)
  }
  assert.equal(packet.frame, 334)
  for (let row = 0; row < 64; ++row) {
    // 20 ms at 8 kHz, first visible sample 174, two columns per sample.
    const slice = packet.ranges.subarray(row * 640, (row + 1) * 640)
    assert.equal(slice.indexOf(5), 4 * (251 + row - 174))
  }
  assert.throws(() => new Capture(48000, screens.concat({ id: 'extra' })), /inventory/)
  assert.throws(() => new Capture(48000, screens.with(64, { ...screens[64], plugs: 1, floating: false })), /capacity/)
})

test('switching between all 13 widths retains single-frame extrema across seven rates', () => {
  const ranges = new Float32Array(640)
  for (const rate of [8000, 24000, 36000, 44100, 48000, 96000, 384000]) {
    const history = new History(rate)
    // Wrap even the longest ring at two rates. At the others also test
    // startup padding, where the selected window can predate the rack.
    const wrap = rate === 8000 || rate === 44100
    const end = rate * (wrap ? 13 : 1)
    for (let frame = 0; frame < end; ++frame) {
      const age = end - frame
      history.push(age === 2 ? -3 : age === 4 ? 5 : age === rate * 9 ? 7 : age === rate * 13 ? 11 : 0)
    }
    for (const ms of [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]) {
      history.picture(ms, ranges)
      assert.equal(Math.min(...ranges), -3, rate + '/' + ms)
      assert.equal(Math.max(...ranges), wrap && ms === 10000 ? 7 : 5, rate + '/' + ms)
      for (let i = 0; i < ranges.length; i += 2) assert(ranges[i] <= ranges[i + 1])
    }
  }
})

test('44.1 kHz uses absolute frame boundaries on all tiers and excludes the unfinished bin', () => {
  const rate = 44100, end = rate + 139
  for (const ms of [10, 100, 1000]) {
    const hz = 320000 / ms
    const last = Math.floor(end * hz / rate)
    const centre = Math.ceil((last - 160) * rate / hz)
    const cutoff = Math.ceil(last * rate / hz)
    assert(cutoff < end)
    const history = new History(rate), ranges = new Float32Array(640)
    for (let i = 0; i < end; ++i) history.push(i === centre - 1 ? -9 : i === centre ? 8 : i >= cutoff ? 12 : 0)
    history.picture(ms, ranges)
    assert.equal(ranges[318], -9)
    assert.equal(ranges[321], 8)
    assert.equal(Math.max(...ranges), 8)
  }
})

test('staggered snapshots retain distinct delays, plug states and history during a half-second stall', () => {
  const capture = new Capture(8000, [
    { id: 'first', plugs: 3, floating: false }, { id: 'second', plugs: 1, floating: false },
    { id: 'silent', plugs: 2, floating: false }, { id: 'load', plugs: 1, floating: true },
    { id: 'empty', plugs: 0, floating: true },
  ])
  assert.deepEqual(capture.rows.map(r => [r.plugs, r.floating, r.slot]), [
    [3, false, 0], [1, false, 1], [2, false, 2], [1, true, -1], [0, true, -1],
  ])
  assert.equal(capture.period, 334)
  const values = new Float32Array(3)
  const advance = () => {
    let packet
    for (let i = 0; i < capture.period; ++i) {
      const next = capture.push(values)
      if (next) assert.equal(i, capture.period - 1)
      packet = next
      // A single source impulse at frame 330, already delayed once per cable.
      values[1] = values[0]
      values[0] = capture.generation === 1 && capture.frame === 331 ? 5 : 0
    }
    return packet
  }
  assert.equal(advance(), null)
  const first = advance()
  assert.equal(first.frame, 334)
  assert.equal(first.ranges.indexOf(5), 314 * 2)
  assert.equal(first.ranges.indexOf(5, 640), 640 + 316 * 2)
  assert(first.ranges.subarray(1280).every(v => !v))
  const saved = first.ranges.slice()
  capture.setTime(0, 1000)
  capture.setTime(2, 1)
  for (let i = 0; i < 12; ++i) assert.equal(advance(), null)
  assert.deepEqual(first.ranges, saved)
  assert.equal(capture.acknowledge(2, first.serial), false)
  assert.equal(capture.acknowledge(1, first.serial), true)
  const mixed = advance()
  assert.deepEqual([...mixed.widths], [1000, 20, 1, 20, 20])
  assert.equal(mixed.dropped, 12)
  assert.equal(Math.max(...mixed.ranges.subarray(0, 640)), 5)
  assert(mixed.ranges.subarray(640).every(v => !v))
  capture.reset(2)
  assert.throws(() => capture.reset(2), /Stale/)
  assert.equal(advance(), null)
  assert.equal(advance(), null) // previous generation still owns the one credit
  assert.equal(capture.acknowledge(1, first.serial), false)
  assert.equal(capture.acknowledge(1, mixed.serial), true)
  const fresh = advance()
  assert.equal(fresh.generation, 2)
  assert(fresh.ranges.every(v => v === 0))
  assert.equal(capture.acknowledge(1, mixed.serial), false)
  assert.equal(fresh.dropped, 1)
})
