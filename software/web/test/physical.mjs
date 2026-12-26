import assert from 'node:assert/strict'
import { setImmediate } from 'node:timers/promises'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { openPatch } from '../../contracts/rack-v3.mjs'
import { physicalRuntime as physical } from '../../engine/compile-v3.mjs'
import { mountRack } from '../rack.mjs'
import { processor } from './processor.mjs'

const initial = openPatch(JSON.stringify(voiceLesson.patch)).rack
const ids = ['source.tri', 'tone.in', '@test.gate', 'motion.sig', 'split.b-in', 'split.a-out-1', 'tone.out', 'mix.out']

export async function testPhysicalHost(nextConnection) {
  const legacy = structuredClone(voiceLesson.patch)
  legacy.sound.cables.push({ from: '@test.gate', to: 'split.b-in' })
  assert.throws(() => mountRack(JSON.stringify(legacy), { physical }), /fan-out/)
  assert.throws(() => mountRack(initial, { notes: true }))
  const audio = mountRack(initial, { physical, sampleRate: 48000 })
  const packets = []
  audio.onProbes(data => packets.push(data))
  let node, p
  const flush = () => {
    for (const data of node.sent.splice(0)) p.port.onmessage({ data: structuredClone(data) })
  }
  const reply = () => { for (const data of p.messages.splice(0)) node.reply(data) }
  function render(length = 128, deliver = true) {
    flush()
    const out = new Float32Array(length)
    assert(p.process([], [[out]]))
    if (deliver) reply()
    return out
  }
  async function play() {
    // Module compilation is asynchronous. Wait for the connection itself,
    // then drive the first render that unblocks start().
    const connected = nextConnection()
    const boot = audio.start()
    node = await Promise.race([connected, boot])
    p = processor(node.options.module, node.context.sampleRate, node.options)
    render()
    await boot
  }
  async function receive(promise) {
    flush()
    reply()
    return promise
  }
  await play()
  const { active, undo } = audio.state
  await assert.rejects(audio.selectProbes([...ids, 'filter.in']), RangeError)
  await assert.rejects(audio.selectProbes(['source.tri', 'source.tri']), RangeError)
  await assert.rejects(audio.selectProbes(['source.bad']), RangeError)
  const selected = await receive(audio.selectProbes(ids))
  await receive(audio.noteOn(0, 60))
  const n = Math.ceil(node.context.sampleRate / 24)
  const first = render(n * 4 + 10, false)
  assert.equal(p.messages.filter(m => m.type === 'probes').length, 1)
  reply()
  assert.deepEqual(packets[0].readings.map(r => r.id), ids)
  const packet = packets[0]
  assert.equal(packet.sampleRate, 44100)
  assert.equal(packet.frame, selected.frame)
  assert.equal(packet.session, selected.session)
  assert.equal(packet.selection, selected.sequence)
  assert.equal(packet.readings[2].min, 5)
  assert.equal(packet.readings[3].min, 0)
  assert.equal(packet.readings[3].high, true)
  assert.equal(packet.readings[4].normal, 'a-in')
  assert.equal(packet.readings[4].connected, false)
  assert.equal(packet.readings[5].last, packet.readings[4].last)
  assert.equal(packet.readings[7].connected, false)
  assert.equal(Math.fround(packet.readings[7].last * 0.04), first[n - 1])
  render(n - 10)
  assert.equal(packets[1].dropped, 3)
  assert.equal(packets[1].frame, packet.frame + 4 * n)
  flush()

  const tune = audio.beginAudition('source', 'hz')
  await assert.rejects(tune.preview(441), RangeError)
  await assert.rejects(audio.commit(active), /busy/)
  assert.throws(() => audio.beginAudition('tone', 'fold'), /unavailable/)
  const one = tune.preview(110)
  const next = tune.preview(120)
  for (let i = 0; i < 2000; i++) assert.equal(tune.preview(330), next)
  assert.equal(node.sent.length, 1)
  render(0, false)
  assert.equal(p.messages.length, 0)
  render(128, false)
  const receipt = p.messages.pop()
  node.reply({ ...receipt, generation: 8 })
  await setImmediate()
  assert.equal(node.sent.length, 0)
  node.reply(receipt)
  assert.equal((await one).value, 110)
  await setImmediate()
  assert.equal(node.sent.length, 1)
  render()
  assert.equal((await next).value, 330)
  const cancel = tune.cancel()
  await setImmediate()
  render()
  assert((await cancel).frame > receipt.frame)
  assert.equal(audio.state.active, active)
  assert.equal(audio.state.undo, undo)
  await assert.rejects(tune.preview(220), { name: 'AbortError' })

  // Reject a commit after a heard preview by forging a second gate consumer.
  const fold = audio.beginAudition('tone', 'fold')
  const heard = fold.preview(0.7)
  render()
  await heard
  const refusal = assert.rejects(fold.commit(0.8), /Graph refused/)
  await setImmediate()
  const edit = node.sent.find(m => m.type === 'edit')
  new DataView(edit.plan.buffer).setUint32(16 + 2 * 96 + 56, 258, true)
  flush()
  reply()
  await setImmediate()
  assert.equal(node.sent.at(-1).type, 'cancelPreview')
  render()
  await refusal
  assert.equal(audio.state.active, active)
  assert.equal(audio.state.undo, undo)
  assert.equal(audio.state.generation, 1)

  // Hold a valid probe packet across a swap. It returns credit and cannot
  // mask the next selection or arrive under the new generation.
  render(n, false)
  const late = p.messages.find(m => m.type === 'probes')
  p.messages = p.messages.filter(m => m !== late)
  reply()
  const final = audio.beginAudition('tone', 'fold')
  const live = final.preview(0.5)
  const last = final.preview(0.6)
  const commit = final.commit(0.9)
  assert.deepEqual(await last, { superseded: true })
  render()
  await live
  await setImmediate()
  assert(audio.state.pending)
  const off = audio.noteOff(0, 60)
  render()
  await Promise.all([commit, off])
  assert.equal(audio.state.generation, 3)
  assert.equal(audio.state.active.sound.modules[3].params.fold, 0.9)
  assert.deepEqual(audio.state.undo, [active])
  const before = packets.length
  node.reply(late)
  assert.equal(packets.length, before)
  await receive(audio.selectProbes(['mix.out']))
  render(n)
  assert.equal(packets.length, before + 1)
  assert.equal(packets.at(-1).generation, 3)
  assert.equal(packets.at(-1).readings.length, 1)
  assert.throws(() => audio.beginAudition('source', 'hz', active), /unavailable/)
  await assert.rejects(audio.selectProbes(ids, active), /changed/)
  await receive(audio.selectProbes([]))

  const panic = audio.beginAudition('source', 'hz')
  const pending = assert.rejects(panic.preview(300), /refused/)
  await receive(audio.panic())
  await pending
  assert(render().every(v => !v))
  await receive(audio.resume())
  assert(render(4099).every(v => !v))

  // Saturating the ordinary lane never consumes a reserved release.
  await receive(Promise.all(Array.from({ length: 128 }, () => audio.cc1(127, 8192))))
  const saturated = audio.beginAudition('tone', 'fold')
  await assert.rejects(receive(saturated.preview(0.3)), /refused \(2\)/)
  await saturated.cancel()
  await receive(Promise.all(Array.from({ length: 16 }, (_, i) => audio.noteOff(i, 60))))
  render()
  await receive(audio.panic())
  await receive(audio.resume())

  const snapshot = audio.state.active
  const lost = audio.beginAudition('tone', 'fold')
  const timeout = assert.rejects(lost.preview(0.7), /timed out/)
  render(128, false)
  p.messages.length = 0
  await timeout
  assert.equal(audio.state.phase, 'error')
  assert.equal(audio.state.active, snapshot)
  flush()
  assert.equal(p.engine, 0)
  await play()
  assert(audio.state.muted)
  assert(render(512).every(v => !v))
  await receive(audio.resume())
  const cannotRestore = audio.beginAudition('source', 'hz')
  const value = cannotRestore.preview(400)
  render()
  await value
  await receive(Promise.all(Array.from({ length: 128 }, () => audio.cc1(127, 8192))))
  await assert.rejects(receive(cannotRestore.cancel()), /refused/)
  assert.equal(audio.state.phase, 'error')
  assert.equal(audio.state.active, snapshot)
  audio.dispose()
  console.log('PASS physical worklet receipts, 2000 coalesced previews, 3 dropped windows, stale generation, panic, loss and muted recovery')
}
