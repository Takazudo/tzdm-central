// Drive the editor's production audio port with deterministic delivery, then
// check the same command path through Chromium's actual MessagePort.
import assert from 'node:assert/strict'
import { setImmediate } from 'node:timers/promises'
import { createSession } from '../../editor/session.mjs'
import { checkHistoryIds } from '../../editor/test/identity.mjs'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { createAudioPort } from '../session.mjs'
import { processor } from './processor.mjs'
import { compareWindows } from './voice.mjs'

export async function testEditorHost(nextConnection) {
  await checkHistoryIds(initial => createSession({ initial, audio: createAudioPort() }))
  console.log('PASS Web port legacy identity reservations in undo and redo from both views')
  const writes = []
  const storage = { getItem: () => writes.at(-1) ?? null, setItem: (_, text) => writes.push(text) }
  const initial = JSON.stringify(voiceLesson.patch)
  let time = 0
  const s = createSession({ audio: createAudioPort({ sampleRate: 48000 }), storage, initial, now: () => time })
  let node, p
  function flush() {
    for (const data of node.sent.splice(0)) p.port.onmessage({ data: structuredClone(data) })
  }
  function reply(skip) {
    for (const data of p.messages.splice(0)) if (data.type !== skip) node.reply(data)
  }
  function render(length = 128, skip) {
    flush()
    const out = new Float32Array(length)
    assert(p.process([], [[out]]))
    reply(skip)
    return out
  }
  async function start() {
    const connection = nextConnection()
    const boot = s.start()
    node = await Promise.race([connection, boot])
    p = processor(node.options.module, node.context.sampleRate, node.options)
    render()
    await boot
  }
  async function receive(result) {
    flush()
    reply()
    return result
  }
  const tune = value => ({ type: 'set', id: 'source', key: 'hz', value })
  const begin = () => s.begin({ kind: 'parameter', id: 'source', key: 'hz' }, 4)
  await start()
  const before = s.state.active
  await receive(s.noteOn(1, 60))
  const ids = ['source.tri', 'motion.sig']
  await receive(s.observe(ids))
  const n = Math.ceil(node.context.sampleRate / 24)
  render(n)
  assert.equal(s.voltage(ids[1]).high, true)
  render(n, 'probes')
  time += 300
  render(n * 4)
  assert.deepEqual(s.voltage(ids[1]), { status: 'unavailable' })
  assert.equal(p.probeCredit, false)
  assert(p.dropped >= 4)

  // A pending, unrendered image may be cancelled. Panic always has priority.
  const rejected = assert.rejects(s.dispatch(tune(330)), { name: 'AbortError' })
  await receive(s.panic())
  await rejected
  assert.equal(s.state.active, before)
  assert.equal(s.state.held.length + writes.length + s.state.undoDepth, 0)
  assert(render().every(v => !v))
  await receive(s.resume())
  assert(render().every(v => !v))

  // Refusal after an audible preview restores the value before the editor
  // becomes idle. Corrupt only this test's staged copy on the mock port.
  const g = begin()
  const preview = s.preview(g, 4, 220)
  const queued = s.preview(g, 4, 230)
  for (let i = 0; i < 2000; i++) assert.equal(s.preview(g, 4, 330), queued)
  assert.equal(node.sent.length, 1)
  render()
  await preview
  await setImmediate()
  assert.equal(node.sent.length, 1)
  render()
  assert.equal((await queued).value, 330)
  const refused = assert.rejects(s.drop(g, 4, 350), /Graph refused/)
  await setImmediate()
  node.sent.find(m => m.type === 'edit').plan[0] = 0
  flush()
  reply()
  await setImmediate()
  assert(s.state.pending)
  assert.equal(node.sent.at(-1).type, 'cancelPreview')
  render()
  await refused
  assert.equal(s.state.active, before)
  assert.equal(writes.length + s.state.undoDepth, 0)

  // No graph command while moving the actual held voice. A reserved release
  // still gets through when a later sound edit has been posted.
  await receive(s.noteOn(0, 60))
  await s.dispatch({ type: 'move', id: 'tone', row: 'row-1', left: 0 })
  await s.dispatch({ type: 'undo' })
  assert.equal(node.sent.length, 0)
  assert.equal(s.state.held.length, 1)
  const edit = s.dispatch(tune(330))
  const up = s.noteOff(0)
  assert.deepEqual(node.sent.map(m => m.type), ['edit', 'noteOff'])
  render()
  await Promise.all([edit, up])
  assert.equal(s.state.audio.generation, 4)
  assert.equal(s.state.held.length, 0)
  await receive(s.noteOn(0, 60))
  assert(render(3900).some(v => v))
  const opened = s.dispatch({ type: 'open', input: initial })
  assert(node.sent.find(m => m.type === 'edit').reset)
  assert(render(4096).every(v => !v))
  await opened
  assert.equal(s.state.held.length, 0)
  assert.equal(writes.length, 3)

  // Lose a real, successfully rendered acknowledgement. No later command
  // can make the editor count it, even after restarting from the old rack.
  const acknowledged = s.state
  const timedOut = assert.rejects(s.dispatch(tune(440)), /timed out/)
  render(128, 'applied')
  assert(s.state.pending)
  await timedOut
  assert.equal(s.state.audio.phase, 'error')
  assert.equal(s.state.active, acknowledged.active)
  assert.equal(s.state.undoDepth, acknowledged.undoDepth)
  assert.equal(writes.length, 3)
  await start()
  assert(s.state.audio.muted)
  assert(render().every(v => !v))
  await receive(s.resume())
  assert.equal(s.state.active.sound.modules[0].params.hz, 220)
  const legacy = structuredClone(voiceLesson.patch)
  legacy.sound.cables.push({ from: '@test.gate', to: 'split.b-in' })
  const input = JSON.stringify(legacy)
  await s.dispatch({ type: 'open', input })
  assert.equal(s.state.audio.phase, 'stopped')
  assert.equal(s.state.mode, 'legacy')
  await start()
  assert.equal(p.physical, false)
  await receive(s.noteOn(1, 60))
  assert(render(4800).some(v => v))
  assert.throws(() => s.conversion({ split: ['@test.gate'], remove: [], hp: 40 }), { code: 'CAPACITY' })
  assert.equal(s.state.held.length, 1)
  assert.equal(s.exportText(), input)
  await s.conversion({ split: ['@test.gate'], remove: [], hp: 42 }).confirm()
  assert.equal(s.state.held.length, 0)
  assert.equal(s.state.audio.phase, 'stopped')
  assert.equal(s.state.mode, 'physical')
  assert.equal(writes.length, 4)
  s.dispose()
  console.log('PASS editor panic, refusal/restore, lost probe credit, lost graph ACK, muted restart and explicit legacy conversion')
}

export async function testEditorBrowser(page, module, requests) {
  const assets = () => requests.filter(path => path.startsWith('/playground-audio/')).length
  const before = assets()
  await page.evaluate(async initial => {
    const { createAudioPort } = await import('/web/session.mjs')
    const { createSession } = await import('/editor/session.mjs')
    window.writes = []
    const storage = { getItem: () => writes.at(-1) ?? null, setItem: (_, text) => writes.push(text) }
    window.editor = createSession({ audio: createAudioPort({ sampleRate: 48000 }), storage, initial })
    window.scopes = []
    editor.onScope(({ frame, raw, samples, peak }) => scopes.push({ frame, peak, raw: [...raw], samples: [...samples] }))
    document.querySelector('button').onclick = () => editor.start()
  }, JSON.stringify(voiceLesson.patch))
  assert.equal(assets(), before)
  await page.click('button')
  await page.waitForFunction(() => scopes.length >= 2)
  const { actions, packets, rate, frames, history, reading } = await page.evaluate(async () => {
    const s = editor
    const rate = s.state.audio.sampleRate
    async function until(frame) {
      const end = performance.now() + 5000
      while (scopes.at(-1).frame < frame) {
        if (performance.now() > end) throw new Error('Lost scope')
        await new Promise(resolve => setTimeout(resolve, 10))
      }
    }
    const actions = []
    const note = async (type, owner, key) => {
      const args = type === 'noteOn' ? [owner, key, 127, 0] : [owner, key, 0]
      const { frame } = await s[type](owner, key)
      actions.push({ type, args, frame })
      return frame
    }
    await s.observe(['motion.sig', 'source.tri'])
    const on = await note('noteOn', 0, 60)
    await until(on + 6000)
    s.select('cable-3')
    for (let i = 0; i < 100; ++i) {
      await s.switchView(i % 2 ? 'rack' : 'diagram')
      if (i === 20) await note('noteOn', 1, 72)
      if (i === 60) await note('noteOff', 1, 72)
      if (i % 10 === 0) await until(scopes.at(-1).frame + 1)
    }
    const reading = s.voltage('motion.sig')
    if (s.state.selection !== 'cable-3' || s.state.audio.generation !== 1 || s.state.held.length !== 1)
      throw new Error('View changed transport or selection')
    const off = await note('noteOff', 0, 60)
    await until(off + 8000)
    const packets = scopes.slice()
    const frames = []
    for (const [id, key, values] of [['source', 'hz', [110, 330]], ['tone', 'fold', [0.1, 0.8]]]) {
      const g = s.begin({ kind: 'parameter', id, key }, 5)
      for (const value of values) {
        const receipt = await s.preview(g, 5, value)
        if (receipt.value !== value || writes.length) throw new Error('Bad audition')
        frames.push(receipt.frame)
        await until(receipt.frame + rate / 2)
      }
      if (id === 'source') await s.switchView('diagram')
      else await s.drop(g, 5, 0.7)
    }
    if (writes.length !== 1 || s.state.undoDepth !== 1 || s.state.active.sound.modules[3].params.fold !== 0.7)
      throw new Error('Missing committed value')
    frames.push(s.state.audio.appliedFrame)
    const pending = s.drop(s.begin({ kind: 'plug', address: 'source.tri' }, 7), 7, 'source.saw')
    if (!s.state.pending || s.state.active.sound.cables[5].from !== 'source.tri') throw new Error('Early adoption')
    await s.switchView('rack')
    await pending
    if (s.state.active.sound.cables[5].from !== 'source.saw') throw new Error('Reroute lost')
    await s.dispatch({ type: 'undo' })
    const history = [s.state.undoDepth, s.state.redoDepth, writes.length, s.state.audio.generation]
    s.dispose()
    return { actions, packets, rate, frames, history, reading }
  })
  assert.equal(assets(), before + 2)
  assert.deepEqual(history, [1, 1, 3, 4])
  assert.equal(reading.status, 'live')
  assert(reading.high)
  assert.equal(rate, 48000)
  assert(frames.every((f, i) => f > (frames[i - 1] ?? 0)))
  // The unchanged v2 lesson is an independent no-switch control.
  actions.unshift({ type: 'edit', rack: voiceLesson.patch, frame: 0, revision: 1 })
  const pairs = compareWindows(module, rate, actions, packets)
  assert(packets.some(packet => packet.peak > 0))
  console.log('PASS Chromium editor', rate, 'Hz, 100 switches, exact raw/monitor pairs', pairs,
    'note frames', actions.slice(1).map(a => a.frame), 'preview and commit frames', frames)
}
