import { test } from 'node:test'
import assert from 'node:assert/strict'
import { receiver, defaults, decode } from './input.mjs'

const ids = { session: 2, generation: 3, targetEpoch: 4 }
const calibration = { ms: 100, frame: 480, rate: 48000 }
function fixture(config = {}) {
  const rx = receiver()
  const { scope } = rx.select(ids, calibration, { ...defaults(), ...config })
  let frame = 480
  function play(...messages) {
    for (const bytes of messages) rx.receive(scope, bytes, 100 + (frame - 480) / 48)
    return rx.drain(scope, frame++).flatMap(r => r.intents)
  }
  return { rx, scope, play }
}
const on = [144, 60, 127], high = [144, 72, 64], off = [128, 60, 50]
const start = [250], tick = [248], stop = [252], resume = [251]

test('complete packets only, count malformed and unsupported separately', () => {
  const { rx, play } = fixture()
  const bad = [null, [], [60], [144, 1], [176], [128, 0, 128], [144, -1, 0],
    [144, 1.1, 0], [...on, 0], [256], [248, 0], [242, 1], [144,,1]]
  const ignored = [[240, 1, 247], [242, 1, 2], [192, 1], [224, 0, 0], [176, 122, 0]]
  assert.deepEqual(play(...bad, ...ignored), [])
  assert.equal(rx.counts.malformed, bad.length)
  assert.equal(rx.counts.unsupported, ignored.length)
  assert.deepEqual(decode(Uint8Array.of(159, 0, 0)), { kind: 'off', channel: 16, key: 0, value: 0 })
})

test('last held wins, restores velocity and pitch, ignores duplicate and unmatched releases', () => {
  const { rx, play } = fixture()
  const events = play(on, high, on, [144, 72, 0], off, off)
  assert.deepEqual(events.map(e => [e.owner, e.pitch, e.gate, e.velocityV]),
    [[2, 0, 5, 5], [3, 1, 5, 320 / 127], [3, 0, 5, 5], [2, 0, 0, 0]])
  assert.equal(rx.counts.duplicate, 1)
  assert.equal(rx.counts.orphan, 1)
  assert.deepEqual(play(on, high, off, [128, 72, 0]).map(e => e.pitch), [0, 1, 1, 1])
})

test('channel isolation, identical notes, all sound/notes off, transport shared', () => {
  for (let ch = 1; ch <= 16; ch++) {
    const { play } = fixture({ notes: [ch] })
    for (let i = 1; i <= 16; i++) assert.equal(play([143 + i, 60, 1]).length, +(i === ch))
  }
  const { play } = fixture({ notes: [1, 2], source: 'external' })
  const events = play(on, [145, 60, 1], high, start, [177, 123, 0], [176, 120, 0])
  assert.deepEqual(events.map(e => e.owner ?? e.run), [2, 3, 4, 5, 3, 2, 4])
  assert.deepEqual(events.slice(-3).map(e => e.gate), [5, 5, 0])
})

test('14 leases leave two manual slots and excess cannot steal a release', () => {
  const { rx, play } = fixture()
  const ids = Array.from({ length: 14 }, (_, i) => i + 2)
  assert.deepEqual(play(...ids.map(n => [144, n, 1]), on, off).map(e => e.owner), ids)
  assert.equal(rx.counts.refused, 1)
  assert.equal(rx.counts.orphan, 1)
  assert.deepEqual(play([128, 7, 0], on).map(e => e.owner), [7, 7])
})

test('four independent lanes, channel 2 CC74, bounded FOLD offset, controller reset', () => {
  const { lanes } = defaults()
  Object.assign(lanes[1], { channel: 2, cc: 74, mode: 'parameter', target: 'fold1.fold', depth: .5 })
  lanes[2].polarity = 'bipolar'
  lanes[3].channel = 16
  const { play } = fixture({ lanes })
  for (const n of [0, 64, 127]) {
    const events = play([176, 1, n], [177, 74, n], [176, 3, n], [191, 4, n], [176, 74, n])
    assert.deepEqual(events.map(e => e.value), [5 * (n / 127), .5 * n / 127, 5 * (2 * n / 127 - 1), 5 * (n / 127)])
    assert.equal(events[1].kind, 'parameter')
  }
  assert.deepEqual(play([176, 121, 0]).map(e => [e.lane, e.value]), [[0, 0], [2, 0]])
})

test('learn once after arming, leaves releases intact, cancellable', () => {
  const { rx, scope, play } = fixture()
  rx.receive(scope, [176, 1, 1], 100)
  rx.learn(scope, 2)
  assert.deepEqual(play(on, off, [177, 74, 0], [176, 1, 7]).map(e => e.kind),
    ['cv', 'on', 'off', 'learn', 'cv'])
  rx.learn(scope, 1)
  rx.learn(scope)
  assert.equal(play([176, 1, 1])[0].kind, 'cv')
})

test('reject bad maps before replacing a live epoch', () => {
  const { rx, scope, play } = fixture()
  play(on)
  for (const change of [{ channel: 17 }, { cc: 120 }, { polarity: 'x' }, { mode: 'x' },
    { target: 'cc2' }, { depth: NaN }, { depth: 1.1 }]) {
    const map = defaults()
    Object.assign(map.lanes[0], change)
    assert.throws(() => rx.select(ids, calibration, map), RangeError)
  }
  assert.equal(play(off)[0].gate, 0)
  assert.ok(rx.clear(scope))
})

test('loss during hold, remap and out-of-order disconnect invalidate future work', () => {
  for (const reason of ['replace', 'disconnect', 'blur', 'pagehide', 'interruption', 'permission', 'reset', 'logout', 'panic']) {
    const { rx, scope, play } = fixture()
    play(on, [176, 1, 127])
    rx.learn(scope, 0)
    rx.receive(scope, high, 102)
    const cleared = reason === 'replace' ? null : rx.clear(scope, reason)
    const next = rx.select(ids, calibration)
    assert.equal((cleared ?? next.previous).allSources, reason === 'panic')
    rx.clear(scope, 'disconnect')
    rx.receive(scope, on, 100)
    rx.receive({ ...next.scope, generation: 0 }, on, 100)
    rx.receive(next.scope, off, 100)
    rx.receive(next.scope, [176, 1, 10], 101)
    assert.deepEqual(rx.drain(next.scope, 600).flatMap(r => r.intents.map(i => i.kind)), ['cv'])
    assert.equal(rx.counts.stale, 3)
  }
})

test('frame calibration, late clamp, stable ties and adjacent CC replacement only', () => {
  const { rx, scope } = fixture()
  for (const [ms, msg] of [[102, off], [99, on], [101, [176, 1, 1]], [101, [176, 1, 2]],
    [101, high], [101, [176, 1, 3]]]) rx.receive(scope, msg, ms)
  const actual = rx.drain(scope, 600, 490)
  assert.deepEqual(actual.map(r => [r.order, r.requested, r.accepted, r.applied, r.late]),
    [[2, 432, 480, 490, 58], [4, 528, 528, 528, 0], [5, 528, 528, 528, 0],
      [6, 528, 528, 528, 0], [1, 576, 576, 576, 0]])
  assert.equal(rx.counts.coalesced, 1)
  assert.equal(rx.counts.late, 1)
})

test('overflow or extreme timestamp fails closed, cannot strand a held key', () => {
  for (const reason of ['overflow', 'lookahead']) {
    const { rx, scope, play } = fixture()
    play(on)
    if (reason === 'overflow') for (let i = 0; i < 128; i++) rx.receive(scope, tick, 101)
    assert.equal(rx.receive(scope, off, reason === 'overflow' ? 101 : 200).reason, reason)
    assert.deepEqual(rx.drain(scope, 1000), [])
  }
})

for (const [bpm, spacing, division] of [[120, 1000, 6], [150, 800, 24]]) {
  test(bpm + ' BPM with ±1 frame jitter, two quarters and ordered transport', () => {
    const { rx, scope } = fixture({ source: 'external', division })
    for (let i = 0; i <= 48; i++) {
      const offset = spacing * i + [0, 1, -1][i % 3]
      const frame = 480 + offset
      for (const msg of i ? [tick] : [start, tick]) rx.receive(scope, msg, 100 + offset / 48, Math.max(480, frame - 10))
      const results = rx.drain(scope, frame)
      if (!i) assert.equal(results[0].intents[0].resetFrames, 96)
      const last = results.at(-1)
      assert.equal(last.applied, frame)
      const clock = last.intents[0]
      assert.equal(clock.phase, i % 24)
      assert.equal(clock.pulseFrames, i % division ? 0 : 96)
      assert.equal(clock.bpm, i >= 24 ? bpm : null)
    }
  })
}

test('internal ignores transport, external timeout requires fresh Start', () => {
  assert.deepEqual(fixture().play(start, tick, stop), [])
  const { rx, scope, play } = fixture({ source: 'external' })
  const events = play(tick, start, tick, stop, tick, resume, tick)
  assert.deepEqual(events.map(e => e.run), [0, 5, 5, 0, 0, 5, 5])
  assert.equal(events[3].releaseSequence, true)
  assert.equal(events.at(-1).phase, 1)
  assert.deepEqual(rx.drain(scope, 24479), [])
  const loss = rx.drain(scope, 24480)[0]
  assert.equal(loss.intents[0].syncLost, true)
  assert.equal(loss.intents[0].releaseSequence, true)
  for (const msg of [tick, resume, start, tick]) rx.receive(scope, msg, 601)
  const clocks = rx.drain(scope, 24528).map(r => r.intents[0])
  assert.deepEqual(clocks.map(c => c.run), [0, 0, 5, 5])
  assert.equal(clocks.at(-1).phase, 0)
})

const zero = { ms: 0, frame: 0, rate: 48000 }
const pairs = [
  ['Note Off', on, [128, 60, 0], 'gate'],
  ['velocity zero', on, [144, 60, 0], 'gate'],
  ['all sound off', on, [176, 120, 0], 'gate'],
  ['all notes off', on, [176, 123, 0], 'gate'],
  ['reset controllers', [176, 1, 127], [176, 121, 0], 'value'],
  ['stop transport', start, stop, 'run']
]
for (const [timing, feasible] of [['implicit', undefined], ['regressed', 0], ['equal', 1], ['increasing', 2]]) {
  for (const [name, press, release, field] of pairs) {
    test(name + ' at same timestamp with ' + timing + ' feasibility', () => {
      const rx = receiver()
      const { scope } = rx.select(ids, zero, { ...defaults(), source: 'external' })
      rx.receive(scope, press, 0, 1)
      rx.receive(scope, release, 0, feasible)
      const events = rx.drain(scope, 2)
      const values = events.flatMap(e => e.intents.filter(i => field in i && (field !== 'value' || i.lane === 0)).map(i => i[field]))
      assert.deepEqual(values, [5, 0])
      assert.equal(rx.counts.orphan, 0)
      assert.deepEqual(events.map(e => e.order), [1, 2])
      const last = timing === 'increasing' ? 2 : 1
      assert.deepEqual(events.map(e => [e.accepted, e.applied, e.late]), [[1, 1, 1], [last, last, last]])
    })
  }
}

test('writable floor survives short drains, leaves future timestamps sortable and resets per epoch', () => {
  const rx = receiver()
  const { scope } = rx.select(ids, zero)
  rx.receive(scope, off, 1, 10)
  assert.deepEqual(rx.drain(scope, 3), [])
  rx.receive(scope, on, 0, 0)
  assert.deepEqual(rx.drain(scope, 48).map(e => [e.accepted, e.intents[0].gate]), [[10, 5], [48, 0]])
  assert.equal(rx.receive(scope, on, 0, 0).accepted, 49)
  const next = rx.select(ids, zero)
  assert.equal(rx.receive(next.scope, on, 0).accepted, 0)
})

test('positive uint32 generation only, failed replacement leaves live scope intact', () => {
  const rx = receiver()
  for (const generation of [1, 0xffffffff]) {
    const { scope } = rx.select({ ...ids, generation }, zero)
    assert.equal(scope.generation, generation)
    rx.receive(scope, on, 0)
    for (const invalid of [0, -1, 1.5, NaN, '1', 0x100000000, 0x100000001]) {
      assert.throws(() => rx.select({ ...ids, generation: invalid }, zero), RangeError)
    }
    rx.receive(scope, off, 0)
    assert.deepEqual(rx.drain(scope, 0).map(e => e.intents[0].gate), [5, 0])
  }
})
