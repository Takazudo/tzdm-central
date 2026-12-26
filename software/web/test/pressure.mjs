import assert from 'node:assert/strict'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { compileRack } from '../../engine/compile-v2.mjs'
import { compareWindows } from './voice.mjs'

function cases(sweep = false) {
  const initial = voiceLesson.patch
  const held = [['noteOn', 0, 60, 127, 0]]
  const depth = (value, offset) => ['schedule', 'filter', 'depth', value, offset]
  const burst = (control, cc, offset) => [
    ...(control ? [depth(-0.5, offset)] : []),
    ...Array.from({ length: cc }, (_, i) => ['cc1', i, offset]),
    ['noteOff', 0, 60, offset],
  ]
  // Give every CC, depth change and release an observable effect. Submit
  // automation out of time order, with both staggered and equal offsets.
  const patched = structuredClone(initial)
  patched.sound.cables.find(c => c.to === 'filter.freq-cv').from = '@test.cc1'
  const keys = Array.from({ length: 16 }, (_, i) => ['noteOn', i, 60 + i, 127, 0])
  const mixed = []
  for (let i = 63; i >= 0; --i) {
    const at = 16000 + 64 * Math.min(62, i) // first two depth changes tie
    mixed.push(depth(i % 2 ? -0.25 : 0.625, at), ['cc1', 1 + i * 2, at + (i % 2 ? 0 : 32)])
  }
  const scenarios = [
    { rack: initial, held, commands: burst(true, 126, 16000) },
    { rack: initial, held, commands: burst(true, 127, 480000) }, // original ten-second failure
    { rack: initial, held, commands: burst(false, 128, 16000) },
  ]
  for (let n = sweep ? 2 : 16; n <= 16; ++n) {
    const commands = [...mixed]
    for (let i = n - 1; i >= 0; --i) commands.push(['noteOff', i, 60 + i, 21000 + 128 * (n - 1 - i)])
    scenarios.push({ rack: patched, held: keys.slice(0, n), commands })
  }
  return scenarios
}

// The reference never edits its graph. Compare against the original command
// sequence at the acknowledged frames, without calling the new staging API.
function verify(module, { rack, held, commands }, { receipts, packets, swap }) {
  const actions = [{ type: 'edit', rack, revision: 1, frame: 0 }]
  assert.equal(receipts.length, held.length + commands.length)
  for (const [i, [type, ...args]] of [...held, ...commands].entries()) {
    assert.equal(receipts[i].generation, 1)
    actions.push({ type, args, frame: receipts[i].frame - args.at(-1) })
  }
  const targets = receipts.slice(held.length).map(r => r.frame)
  const first = Math.min(...targets), off = Math.max(...targets)
  assert.ok(swap < first)
  // Require uninterrupted coverage from before the first event until after
  // the final ASR tail. Credit gaps during the long held interval are fine.
  const span = packets.filter(p => p.frame + p.raw.length > first - 128 && p.frame <= off + 5000)
  assert.ok(span[0].frame <= first - 128 && span.at(-1).frame + span.at(-1).raw.length > off + 5000)
  for (let i = 1; i < span.length; ++i) assert.equal(span[i].frame, span[i - 1].frame + span[i - 1].raw.length)
  const at = frame => {
    const p = span.find(p => p.frame <= frame && frame < p.frame + p.raw.length)
    return p.raw[frame - p.frame]
  }
  assert.ok(Array.from({ length: 256 }, (_, i) => at(off + i)).some(v => Math.abs(v) > 0.01))
  assert.ok(Math.abs(at(off + 4802)) > 0)
  for (let i = 4803; i <= 5000; ++i) assert.ok(at(off + i) === 0)
  return compareWindows(module, 48000, actions, packets)
}

export function testPressure(module, processor) {
  let pairs = 0
  for (const scenario of cases(true)) {
    const { rack, held, commands } = scenario
    const p = processor(module, 48000)
    const packets = [], receipts = []
    let id = 0
    const send = data => p.port.onmessage({ data })
    function render(frames) {
      assert.ok(p.process([], [[new Float32Array(frames)]]))
      for (const message of p.messages.splice(0)) {
        if (message.type === 'scope') {
          packets.push(message)
          send({ type: 'credit' })
        } else assert.equal(message.type, 'applied')
      }
    }
    function submit([type, ...args]) {
      const [owner, note, velocity] = args
      const fields = type === 'schedule' ? { type: 'control', node: 4, slot: 2, value: args[2] }
        : type === 'cc1' ? { type, value: args[0] } : { type, owner, note, velocity }
      send({ ...fields, id: ++id, generation: 1, offset: args.at(-1) })
      const ack = p.messages.pop()
      assert.equal(ack.code, 0)
      assert.equal(ack.frame, p.frame + args.at(-1))
      receipts.push(ack)
    }
    send({ type: 'edit', generation: 1, plan: compileRack(rack, 1) })
    render(128)
    held.forEach(submit)
    render(2000)
    commands.forEach(submit)
    render(257)
    const swap = p.frame
    const next = structuredClone(rack)
    next.sound.modules.reverse()
    send({ type: 'edit', generation: 2, plan: compileRack(next, 2) })
    render(128)
    assert.equal(p.generation, 2)
    send({ type: 'cc1', id: ++id, value: 1, generation: 2, offset: 0 })
    assert.equal(p.messages.pop().code, 2)
    while (p.frame < receipts.at(-1).frame + 8000) render(1000)
    pairs += verify(module, scenario, { receipts, packets, swap })
    send({ type: 'close' })
  }
  console.log('PASS offline 48 kHz reorder at every occupancy 128..144, exact raw/monitor pairs', pairs)
}

export async function testBrowserPressure(page, module) {
  let pairs = 0
  for (const scenario of cases()) {
    await page.evaluate(async rack => {
      const { mountRack } = await import('/web/rack.mjs')
      window.audio = mountRack(rack, { notes: true, sampleRate: 48000 })
      window.scopes = []
      audio.onScope(({ raw, samples, frame, peak }) => {
        // Keep just the first packet and the last half-second for transfer.
        scopes.push({ frame, peak, raw: [...raw], samples: [...samples] })
        if (scopes.length > 13) scopes.splice(1, 1)
      })
    }, scenario.rack)
    await page.click('button')
    await page.waitForFunction(() => audio.state.phase === 'running')
    const data = await page.evaluate(async ({ held, commands }) => {
      if (audio.state.sampleRate !== 48000) throw new Error('Unexpected context rate')
      const send = ([type, ...args]) => audio[type](...args)
      const receipts = await Promise.all(held.map(send))
      async function until(frame) {
        const deadline = performance.now() + 15000
        while (!scopes.length || scopes.at(-1).frame < frame) {
          if (performance.now() > deadline) throw new Error('Missing scope at ' + frame)
          await new Promise(resolve => setTimeout(resolve, 10))
        }
      }
      await until(receipts.at(-1).frame + 2048)
      receipts.push(...await Promise.all(commands.map(send)))
      const next = structuredClone(audio.state.active)
      next.sound.modules.reverse()
      // Force a real engine refusal with all 16 reserved entries in use.
      // Subsequent playback must still match the uninterrupted reference.
      if (commands.length === 144) {
        const before = audio.state
        const post = MessagePort.prototype.postMessage
        MessagePort.prototype.postMessage = function (data, ...args) {
          if (data?.type === 'edit') data.plan[12] = 255
          return post.call(this, data, ...args)
        }
        try {
          const refusal = await audio.commit(next).then(() => null, e => e.message)
          if (refusal !== 'Graph refused (1)' || audio.state.active !== before.active ||
              audio.state.undo !== before.undo || audio.state.generation !== 1)
            throw new Error('Non-atomic graph refusal')
        } finally {
          MessagePort.prototype.postMessage = post
        }
      }
      await audio.commit(next)
      const { appliedFrame: swap, generation } = audio.state
      if (generation !== (commands.length === 144 ? 3 : 2)) throw new Error('Missing swap')
      const error = await audio.cc1(0).then(() => null, e => e.message)
      if (error !== 'cc1 refused (2)') throw new Error('Lost queue pressure')
      await until(receipts.at(-1).frame + 6000)
      audio.dispose()
      return { receipts, packets: scopes, swap }
    }, scenario)
    pairs += verify(module, scenario, data)
  }
  console.log('PASS Chromium 48 kHz reorder at 128/129/129/144 events, exact raw/monitor pairs', pairs)
}
