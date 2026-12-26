import assert from 'node:assert/strict'
import { setImmediate } from 'node:timers/promises'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { saveRack } from '../../contracts/rack-v2.mjs'
import { mountRack } from '../rack.mjs'
import { processor } from './processor.mjs'

// Join the real host and production processor around the mock node. Control
// delivery and rendering independently so each race has a deterministic test.
export async function testTransactions(wasm, nodes, legacy) {
  const initial = voiceLesson.patch
  assert.throws(() => mountRack(initial))
  const audio = mountRack(initial, { notes: true, sampleRate: 48000 })
  if (!process.env.ZIG) {
    audio.dispose()
    return
  }
  const module = await WebAssembly.compile(wasm)
  const reversed = structuredClone(initial)
  reversed.sound.modules.reverse()
  let node, p
  function send(message) { p.port.onmessage({ data: structuredClone(message) }) }
  function flush() { for (const message of node.sent.splice(0)) send(message) }
  function replies() { for (const message of p.messages.splice(0)) node.reply(message) }
  function render(length = 128) {
    flush()
    const out = new Float32Array(length)
    assert.ok(p.process([], [[out]]))
    replies()
    return Math.max(...out.map(Math.abs))
  }
  async function run(promise) {
    flush()
    replies()
    return promise
  }
  async function play() {
    const count = nodes.length
    const boot = audio.start()
    const deadline = Date.now() + 3000
    while (nodes.length === count && Date.now() < deadline) await setImmediate()
    assert.equal(nodes.length, count + 1)
    node = nodes.at(-1)
    p = processor(module, node.context.sampleRate)
    assert.equal(render(), 0)
    await boot
    assert.equal(audio.state.generation, 1)
  }

  const starting = audio.start()
  await audio.panic()
  await assert.rejects(starting, { name: 'AbortError' })
  assert.equal(audio.state.phase, 'stopped')
  await play()
  const { active, undo } = audio.state
  for (const args of [[16, 60], [-1, 60], [0, 128], [0, 0.1], [0, 60, NaN], [0, 60, 1, 2 ** 32]])
    await assert.rejects(audio.noteOn(...args), RangeError)
  await assert.rejects(audio.cc1(128), RangeError)
  await assert.rejects(audio.schedule('motion', null, 0), RangeError)
  await assert.rejects(audio.commit({ ...initial, held: [60] }))
  assert.equal(node.sent.length, 0)
  await run(audio.noteOn(0, 60))
  await run(audio.cc1(100, 1))
  await run(audio.schedule('filter', 'depth', -0.5, 4097))
  assert.ok(render(2048) > 0)
  assert.equal(audio.state.active, active)
  assert.equal(audio.state.undo, undo)

  // Re-entrant key-up after posting, before swap. Velocity zero is key-up.
  let up
  const off = audio.subscribe(state => { if (state.pending) up = audio.noteOn(0, 60, 0, 127) })
  const swap = audio.commit(reversed)
  off()
  assert.deepEqual(node.sent.slice(-2).map(m => m.type), ['edit', 'noteOff'])
  await assert.rejects(audio.noteOn(0, 72), /busy/)
  flush()
  assert.equal(p.pending.generation, 2)
  replies()
  assert.deepEqual(await up, { frame: 128 + 2048 + 127, generation: 2 })
  assert.ok(audio.state.pending)
  assert.ok(render(4099) > 0)
  await swap
  render(512)
  assert.equal(render(512), 0)

  // A key-up must also work after the swap but before the host gets its ACK.
  await run(audio.noteOn(1, 72))
  assert.ok(render(2048) > 0)
  const back = audio.undo()
  flush()
  assert.ok(p.process([], [[new Float32Array(128)]]))
  assert.equal(audio.state.generation, 2)
  const after = audio.noteOff(1, 72)
  flush()
  p.messages.reverse()
  replies()
  assert.equal((await after).generation, 3)
  await back
  assert.ok(render(4800) > 0)
  assert.equal(render(), 0)

  // Refusal leaves the current voice and history intact. Release it on the
  // original generation, then inject a late success from the refused edit.
  await run(audio.noteOn(2, 60))
  assert.ok(render(2048) > 0)
  await run(audio.schedule('filter', 'depth', -0.5, 512))
  await run(Promise.all(Array.from({ length: 127 }, (_, i) => audio.cc1(i, 512))))
  const refused = assert.rejects(audio.commit(reversed), /Graph refused/)
  node.sent.at(-1).plan[12] = 255
  const release = audio.noteOff(2, 60)
  flush()
  replies()
  await refused
  assert.equal((await release).generation, 3)
  assert.equal(audio.state.active, active)
  assert.ok(render(4800) > 0)
  assert.equal(render(), 0)

  // Panic cancels an actual staged edit, a held key, a future key, and
  // remapped automation. Neither the old plan nor the old ACK may replay.
  await run(audio.noteOn(3, 60))
  await run(audio.noteOn(4, 72, 100, 2048))
  await run(audio.schedule('mix', 'level1', 1, 2048))
  assert.ok(render(1024) > 0)
  // Fill all remaining ordinary and reserved entries before the panic race.
  await run(Promise.all(Array.from({ length: 126 }, (_, i) => audio.cc1(i, 4097))))
  await run(Promise.all(Array.from({ length: 16 }, (_, i) => audio.noteOff(i, 60, 4097))))
  const cancelled = assert.rejects(audio.commit(reversed), { name: 'AbortError' })
  const stale = node.sent.at(-1)
  node.reply({ type: 'applied', abi: 2, generation: 4, frame: 0 })
  assert.equal(audio.state.generation, 3)
  const panic = audio.panic()
  flush()
  assert.equal(p.pending, null)
  assert.equal(p.api.tzdm_generation(p.engine), 3)
  replies()
  await cancelled
  assert.equal((await panic).generation, 3)
  assert.equal(audio.state.muted, true)
  await assert.rejects(audio.noteOn(0, 60), /muted/)
  assert.equal(audio.state.undo.length, 0)
  const resuming = audio.resume()
  const newer = audio.panic()
  flush()
  p.messages.reverse()
  replies()
  await Promise.all([resuming, newer])
  assert.ok(audio.state.muted, 'older resume acknowledgement cannot override panic')
  await run(audio.resume())
  assert.equal(audio.state.muted, false)
  send(stale)
  send({ ...stale, generation: 7 })
  assert.deepEqual(p.messages.pop(), { type: 'rejected', generation: 7, code: 3 })
  assert.equal(render(4099), 0)
  await run(audio.noteOn(1, 60))
  assert.ok(render(512) > 0)
  const retry = audio.commit(reversed)
  node.reply({ type: 'applied', abi: 2, generation: 5, frame: 0 })
  assert.ok(audio.state.pending)
  assert.ok(render() > 0)
  await retry
  assert.equal(audio.state.generation, 6)

  // Even identical imports/reset must clear keys. A different import and
  // undo across it must each reset, with no event data in either snapshot.
  for (const change of [() => audio.reset(), () => audio.commit(saveRack(reversed)),
    () => audio.commit(saveRack(initial)), () => audio.undo()]) {
    await run(audio.noteOn(2, 72))
    assert.ok(render(512) > 0)
    const edit = change()
    assert.equal(node.sent.at(-1).reset, true)
    assert.equal(render(2048), 0)
    await edit
  }
  assert.equal(saveRack(audio.state.active), saveRack(reversed))
  assert.deepEqual(audio.state.undo, [initial])
  const v1 = audio.reset(legacy)
  const last = audio.noteOff(2, 72)
  render()
  await Promise.all([v1, last])
  await assert.rejects(audio.noteOn(0, 60), /v2/)
  const restore = audio.undo()
  assert.equal(render(), 0)
  await restore

  // Saturate both the host and C queues. Key-up still gets through.
  await run(audio.noteOn(0, 60))
  assert.ok(render(1024) > 0)
  const full = Array.from({ length: 128 }, () => audio.cc1(0, 8192))
  await assert.rejects(audio.cc1(0), /queue/)
  const reserved = audio.noteOff(0, 60)
  await run(Promise.all([...full, reserved]))
  await assert.rejects(run(audio.cc1(0)), /refused/)
  assert.ok(render(4800) > 0)
  assert.equal(render(), 0)

  // A lost key-up response cannot leave the owner playing indefinitely.
  const lost = audio.noteOff(0, 60)
  flush()
  const ack = p.messages.pop()
  node.reply({ ...ack, generation: 1 })
  await assert.rejects(lost, /timed out/)
  assert.ok(node.closed && !node.connected)
  flush()
  assert.equal(p.engine, 0)
  await play()
  await run(audio.noteOn(0, 60))
  assert.ok(render(256) > 0)
  const dropped = audio.noteOff(0, 60)
  node.sent.pop()
  const later = audio.noteOn(0, 72)
  flush()
  replies()
  await Promise.all([dropped, later].map(promise => assert.rejects(promise, /Missing rack command/)))
  assert.equal(audio.state.phase, 'error')
  flush()
  assert.equal(p.engine, 0)
  // Exhaust the engine's 16 additional releases after the ordinary queue.
  // The C API panics, the processor fails closed, and the next start is fresh.
  await play()
  await run(audio.noteOn(0, 60))
  assert.ok(render(256) > 0)
  await run(Promise.all(Array.from({ length: 128 }, () => audio.cc1(0, 10000))))
  await run(Promise.all(Array.from({ length: 16 }, (_, owner) => audio.noteOff(owner, 72, 9000))))
  await assert.rejects(run(audio.noteOff(0, 60)), /reserve exhausted/)
  assert.equal(audio.state.phase, 'error')
  const failed = new Float32Array(128).fill(1)
  assert.equal(p.process([], [[failed]]), false)
  assert.ok(failed.every(sample => sample === 0))
  flush()
  assert.equal(p.engine, 0)
  await play()
  const pending = audio.commit(initial)
  const unacked = audio.noteOff(0, 60)
  window.dispatchEvent(new Event('blur'))
  await Promise.all([pending, unacked].map(promise => assert.rejects(promise, { name: 'AbortError' })))
  flush()
  assert.equal(p.engine, 0)
  audio.dispose()
  console.log('PASS R02 staged, applied and refused key-up, panic cancellation, reset, queues and lost messages')
}
