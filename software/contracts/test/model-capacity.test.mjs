import assert from 'node:assert/strict'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import test from 'node:test'
import { limits, openPatch, saveRack } from '../rack-v3.mjs'
import { compilePhysicalRack } from '../../engine/compile-v3.mjs'
import { compileReceiverRack, receiverRuntime } from '../../engine/compile-receivers.mjs'
import { replay, target } from '../../engine/wide-test.mjs'
import { capacityRack, displayCost, loads, positions } from '../../model-audit/capacity.mjs'

test('twenty faces fit the address ranges with holes, four-screen capture needs a separate budget', () => {
  const rows = positions()
  assert.equal(rows.length, 20)
  const maxima = ['inputs', 'outputs', 'params', 'contacts'].map(key => Math.max(...rows.map(row => row[key])))
  assert.deepEqual(maxima, [9, 6, 10, 8])
  assert(maxima.every((value, i) => value <= [12, 8, 12, 8][i]))
  assert.deepEqual(rows.filter(row => row.buttons).map(row => row.id), ['tzdm-ar-3u', 'tzdm-sh-3u'])
  const scopes = rows.find(row => row.id === 'tzdm-scopes-3u')
  assert.deepEqual([scopes.inputs, scopes.outputs, scopes.contacts, scopes.screens], [0, 0, 8, 4])
  const screens = limits.modules * scopes.screens
  assert.equal(screens, 128)
  assert.deepEqual(displayCost(screens, 384000), {
    packet: 327680, bytesPerSecond: 7864320, samplesPerSecond: 49152000, rawTenSeconds: 1966080000,
  })
  assert.equal(displayCost(screens, 48000).rawTenSeconds, 245760000)
})

test('the three full-size v3 receiver racks round-trip and require the 5,408-byte feature 2 image', () => {
  for (const codes of Object.values(loads)) {
    const { rack } = capacityRack(codes)
    const text = saveRack(rack), reopened = openPatch(text).rack
    assert.equal(saveRack(reopened), text)
    const image = compileReceiverRack(reopened, 1)
    assert.equal(image.length, 5408)
    assert.deepEqual([...new Uint32Array(image.buffer, 0, 8)], [3, 5408, 1, 32, 1, 64, 2, 0])
    assert.throws(() => compilePhysicalRack(rack, 1), /Unsupported model/)
    for (const items of [rack.sound.modules, rack.sound.cables]) {
      items.push(items[0])
      assert.throws(() => compileReceiverRack(rack, 2), { code: 'CAPACITY' })
      items.pop()
    }
  }
})

// Replay compares raw, monitor and probe bytes with the native driver.
// Compare both partitions separately as a guard against shared block-size bugs.
function splitTrace({ plan, command, render, read, select }) {
  const { rack, probes } = capacityRack(loads.mixed)
  const pitch = receiverRuntime.probeAddress(rack.sound.modules, 'n0.pitch')
  const run = (generation, blocks) => {
    plan('X', compileReceiverRack(rack, generation))
    command('R', 2, 2049)
    render(0)
    command('G', generation - 1)
    const initial = render(1)
    command('G', generation)
    select(generation, [pitch, ...probes.slice(0, 7)])
    // Schedule TUNE changes across block boundaries. Fill the release reserve.
    for (let i = 0; i < 128; ++i) command('K', 0, generation, i * 32, 0, 0, i % 2 ? 440 : 55)
    if (generation === 2) command('C', 2, generation, 0, 1)
    for (let owner = 0; owner < 16; ++owner) command('F', 0, generation, 4097, owner, 60)
    if (generation === 2) {
      // Only disturb the second run. Refusal must preserve the selected probes,
      // queued controls and sounding graph from the clean reference.
      select(generation, [pitch, ...probes], 2)
      const next = compileReceiverRack(rack, generation + 1)
      for (const length of [3088, 5407, 5409, 10528]) plan('M', next, 1, length)
      // Header words for image size, nodes, cables and required features.
      for (const [word, value, status] of [[1, 10528, 1], [3, 33, 2], [5, 65, 2], [6, 0, 1], [6, 0x10000, 1]]) {
        const bad = next.slice()
        new DataView(bad.buffer).setUint32(word * 4, value, true)
        plan('M', bad, status)
      }
    }
    const raw = new Float64Array(4099), audio = new Float32Array(4099)
    let cursor = 0
    for (const frames of blocks) {
      const trace = render(frames)
      raw.set(trace.raw, cursor)
      audio.set(trace.audio, cursor)
      cursor += frames
      const [feedback, source] = read()
      assert.equal(feedback.frames, frames)
      assert.equal(feedback.last, cursor === 1 ? initial.raw[0] : raw[cursor - 2])
      assert.equal(source.last, raw[cursor - 1])
    }
    assert.equal(cursor, raw.length)
    assert(raw.every(v => Math.abs(v) <= 12) && raw.some(v => Math.abs(v) > 1))
    assert(audio.every(v => Math.abs(v) <= 0.25) && audio.some(v => v !== 0))
    return { initial, raw, audio }
  }
  const reference = run(1, [2048, 2048, 3])
  const variable = run(2, [1, 16, 64, 128, 192, 257, 512, 2048, 881])
  assert.deepEqual(variable, reference)
  // A control-free reset must differ. Otherwise losing both event streams
  // would still produce identical traces.
  plan('X', compileReceiverRack(rack, 3))
  render(1)
  assert.notDeepEqual(render(128).raw, reference.raw.slice(0, 128))
}

test('feature 2 native and Wasm preserve 32-node feedback through split renders and refused edits',
  { skip: process.env.ZIG ? false : 'NOT RUN without ZIG 0.14.1' }, () => {
    const dir = mkdtempSync(join(tmpdir(), 'tzdm-receivers-'))
    try {
      const runtime = target(dir, 2) // also checks byte negotiation, fixed memory and four handles
      for (const rate of [8000, 24000, 36000, 44100, 48000, 96000, 384000]) replay(runtime, rate, splitTrace)
    } finally {
      rmSync(dir, { recursive: true, force: true })
    }
  })
