import { testEditorHost } from './session.mjs'
import { testPhysicalHost } from './physical.mjs'
import { testTransactions } from './transactions.mjs'
import assert from 'node:assert/strict'
import { getEventListeners } from 'node:events'
import { setImmediate } from 'node:timers/promises'
import { lesson } from '../../contracts/lesson.mjs'
import { migrateStudy } from '../../contracts/patch.mjs'
import { mountRack } from '../rack.mjs'

// No Web Audio here. Hold module loading and individual responses so the
// cancellation, rejected transaction and stale-session paths are deterministic.
export async function testHost(wasm) {
  const contexts = [], nodes = [], requests = []
  const initial = migrateStudy(lesson.patch)
  const slow = Promise.withResolvers()
  let loading = slow.promise
  let denied = false
  const saved = globalThis.fetch
  globalThis.location = new URL('https://fixture.test/docs/playground/')
  globalThis.window = new EventTarget()
  globalThis.document = new EventTarget()
  navigator.userActivation = { isActive: false }
  globalThis.fetch = async (url, options) => {
    assert.equal(url.href, 'https://fixture.test/playground-audio/engine.wasm')
    assert.equal(options.mode, 'same-origin')
    requests.push(options.signal)
    return new Response(wasm, { headers: { 'Content-Type': 'application/wasm' } })
  }
  globalThis.AudioContext = class {
    state = 'suspended'
    sampleRate = 44100
    audioWorklet = { addModule(url) {
      assert.equal(url.href, 'https://fixture.test/playground-audio/worklet.js')
      return loading
    } }
    constructor(options) {
      assert.equal(options.sampleRate, 48000)
      contexts.push(this)
    }
    async resume() {
      if (denied) throw new Error('Permission denied')
      this.state = 'running'
    }
    async close() { this.state = 'closed' }
  }
  let connected
  globalThis.AudioWorkletNode = class {
    sent = []
    port = {
      postMessage: data => this.sent.push(data),
      close: () => { this.closed = true },
    }
    constructor(context, name, options) {
      assert.equal(name, 'tzdm-rack')
      assert.deepEqual(options.outputChannelCount, [1])
      assert.ok(options.processorOptions.module instanceof WebAssembly.Module)
      this.options = options.processorOptions
      this.context = context
      nodes.push(this)
    }
    connect() {
      this.connected = true
      connected?.(this)
      connected = null
    }
    disconnect() { this.connected = false }
    reply(data) { this.port.onmessage({ data }) }
  }
  const mount = () => mountRack(initial, { sampleRate: 48000 })
  async function play(rack) {
    const n = nodes.length
    const started = rack.start()
    assert.equal(rack.state.phase, 'starting')
    const again = rack.start()
    const end = Date.now() + 2000
    while (nodes.length === n && Date.now() < end) await setImmediate()
    assert.equal(nodes.length, n + 1)
    const node = nodes.at(-1)
    assert.equal(node.sent.length, 1)
    assert.equal(node.sent[0].generation, 1)
    node.reply({ type: 'applied', abi: 1, generation: 1, frame: 0 })
    await Promise.all([started, again])
    assert.equal(rack.state.phase, 'running')
    assert.equal(rack.state.requestedRate, 48000)
    assert.equal(rack.state.sampleRate, 44100)
    return node
  }

  assert.throws(() => mountRack(initial, { base: '//outside.test/' }), /same-origin/)
  const a = mount(), b = mount()
  const phases = []
  const unsubscribe = a.subscribe(state => phases.push(state.phase))
  await assert.rejects(a.start(), /gesture/)
  assert.equal(contexts.length, 0)
  navigator.userActivation.isActive = true
  const first = a.start()
  assert.equal(contexts[0].state, 'running') // resume during activation, before loading
  a.stop()
  loading = Promise.resolve()
  const launched = play(a)
  await assert.rejects(first, { name: 'AbortError' })
  const original = await launched
  slow.resolve()
  await setImmediate()
  assert.ok(requests[0].aborted)
  assert.equal(nodes.length, 1)
  assert.equal(contexts[0].state, 'closed')
  assert.deepEqual(phases, ['starting', 'stopped', 'starting', 'running'])
  unsubscribe()

  const stale = original.port.onmessage
  const crash = original.onprocessorerror
  const node = await play(b)
  assert.equal(a.state.phase, 'stopped')
  assert.ok(original.closed && !original.connected)
  assert.ok(node.connected)
  const { active, undo } = b.state
  const candidate = structuredClone(active)
  const env = candidate.sound.cables[1]
  // Preview and cancel use a local draft. No move sends data to the processor.
  for (let i = 0; i < 300; i++) env.to = i % 2 ? 'tone.bias-cv' : 'tone.fold-cv'
  assert.equal(node.sent.length, 1)
  assert.ok(Object.isFrozen(active.sound.cables[1]))
  const invalid = structuredClone(candidate)
  invalid.sound.cables.push({ from: 'source.saw', to: 'tone.in' })
  await assert.rejects(b.commit(invalid), /Multiple writers/)
  await assert.rejects(b.commit('{"format":3,"format":4}'), /Duplicate/)
  await b.commit(active)
  assert.equal(node.sent.length, 1)
  const rejected = b.commit(candidate, active)
  assert.equal(b.state.pending, true)
  await assert.rejects(b.commit(initial), /busy/)
  node.reply({ type: 'applied', abi: 1, generation: 1, frame: 0 })
  assert.equal(b.state.active, active)
  assert.equal(b.state.undo, undo)
  node.reply({ type: 'rejected', generation: 2, code: 1 })
  await assert.rejects(rejected, /Graph refused/)
  assert.equal(b.state.active, active)
  assert.equal(b.state.undo, undo)
  assert.equal(b.state.phase, 'running')

  const transaction = b.commit(candidate, active)
  env.to = 'tone.in'
  node.reply({ type: 'applied', abi: 1, generation: 2, frame: 128 }) // rejected generation replay
  assert.equal(b.state.active, active)
  node.reply({ type: 'applied', abi: 1, generation: 3, frame: 256 })
  const applied = await transaction
  assert.equal(applied.sound.cables[1].to, 'tone.bias-cv')
  assert.equal(b.state.undo[0], active)
  await assert.rejects(b.commit(initial, active), /changed/)
  const rollback = b.undo()
  assert.equal(b.state.active, applied)
  node.reply({ type: 'applied', abi: 1, generation: 4, frame: 512 })
  await rollback
  assert.equal(b.state.active, active)
  assert.equal(b.state.undo.length, 0)
  for (const n of [-1, 0.5, 2 ** 32, NaN]) await assert.rejects(b.schedule('source', 'hz', 220, n))
  await assert.rejects(b.schedule('source', 'hz', 441))
  const full = Array.from({ length: 128 }, () => b.schedule('source', 'hz', 220, 4098))
  await assert.rejects(b.schedule('source', 'hz', 220), /queue/)
  assert.equal(node.sent.filter(m => m.type === 'control').length, 128)
  const flushed = Promise.allSettled(full)
  const interrupted = b.commit({ ...initial, sound: { ...initial.sound, monitor: null } })
  node.onprocessorerror()
  await assert.rejects(interrupted, /processor/)
  assert.ok((await flushed).every(r => r.status === 'rejected'))
  assert.equal(b.state.active, active)
  assert.equal(b.state.undo.length, 0)
  assert.equal(b.state.phase, 'error')
  assert.ok(node.closed && !node.connected)

  denied = true
  await assert.rejects(a.start(), /denied/)
  assert.equal(a.state.phase, 'error')
  denied = false
  for (const state of ['suspended', 'interrupted', 'closed']) {
    const current = await play(a)
    stale({ data: { type: 'fatal', reason: 'old processor' } })
    crash()
    assert.equal(a.state.phase, 'running')
    const change = current.context.onstatechange
    current.context.state = state
    change()
    assert.equal(a.state.phase, 'error')
    change()
    assert.equal(current.context.state, 'closed')
  }
  for (const type of ['visibilitychange', 'pagehide', 'freeze', 'popstate', 'keydown']) {
    await play(a)
    const target = ['visibilitychange', 'freeze'].includes(type) ? document : window
    document.hidden = type === 'visibilitychange'
    target.dispatchEvent(Object.assign(new Event(type), { key: 'Escape', persisted: true }))
    document.hidden = false
    document.dispatchEvent(new Event('visibilitychange'))
    window.dispatchEvent(Object.assign(new Event('pageshow'), { persisted: true }))
    assert.equal(a.state.phase, 'stopped')
  }
  assert.equal(phases.length, 4)
  const off = structuredClone(initial)
  off.sound.cables.pop()
  const count = contexts.length
  await a.commit(off)
  assert.deepEqual(a.state.active, off)
  await a.undo()
  assert.equal(contexts.length, count)
  const final = await play(a)
  const cancelled = a.commit(off)
  const late = final.port.onmessage
  a.dispose()
  late({ data: { type: 'applied', abi: 1, generation: 2 } })
  await assert.rejects(cancelled, { name: 'AbortError' })
  assert.deepEqual(a.state.active, initial)
  await assert.rejects(a.start())
  b.dispose()
  await testTransactions(wasm, nodes, initial)
  if (process.env.ZIG) {
    const nextConnection = () => new Promise(resolve => { connected = resolve })
    await testPhysicalHost(nextConnection)
    await testEditorHost(nextConnection)
  }
  for (let i = 0; i < 30; ++i) mount().dispose()
  for (const type of ['keydown', 'pagehide', 'popstate', 'blur']) assert.equal(getEventListeners(window, type).length, 0)
  for (const type of ['freeze', 'visibilitychange']) assert.equal(getEventListeners(document, type).length, 0)
  assert.ok(contexts.every(c => c.state === 'closed' && !c.onstatechange))
  assert.ok(nodes.every(n => n.closed && !n.connected && !n.onprocessorerror && !n.port.onmessage))
  assert.ok(requests.every(signal => signal.aborted))
  console.log('Mock lifecycle: requested 48000, actual 44100 Hz,', contexts.length,
    'contexts and', nodes.length, 'nodes released')
  globalThis.fetch = saved
}
