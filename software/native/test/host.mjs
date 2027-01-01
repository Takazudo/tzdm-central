import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { lesson } from '../../contracts/lesson.mjs'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { migrateStudy } from '../../contracts/rack-v2.mjs'
import { connect, descriptor, duplicateInstance, openPatch, removeInstance, saveRack, unplug } from '../../contracts/rack-v3.mjs'
import { compileRack } from '../../engine/compile-v2.mjs'
import { compilePhysicalRack } from '../../engine/compile-v3.mjs'
import { build } from '../../engine/build.mjs'

const targets = ['source.hz', 'tone.fold', 'tone.depth', 'tone.bias', 'tone.level', 'filter.freq', 'filter.res', 'mix.master']
const physical = patch => structuredClone(openPatch(JSON.stringify(patch)).rack)
const voice = physical(voiceLesson.patch)
voice.bindings.macros = targets.map((target, i) => ({ slot: i + 1, target })).reverse()
voice.bindings.legacy = [{ id: 'dial', kind: 'device', target: 'motion.rise' }]
voice.layout.cameras.diagram = { panX: 18.5, panY: -41, zoom: 0.5 }
voice.layout.rack.placements[0].locked = true
voice.layout.diagram.positions[1].x = 1536

function fixtures(dir) {
  const file = (name, data) => writeFileSync(join(dir, name), data)
  const reverse = structuredClone(voice)
  reverse.sound.modules.reverse()
  const copy = duplicateInstance(voice, 'tone', { row: 'row-1', left: 40, x: 0, y: 100 })
  const removed = removeInstance(copy, 'tone')
  const rebound = structuredClone(removed)
  rebound.bindings.macros = rebound.bindings.macros.map(b => b.slot === 2 ? { slot: 2, target: 'module-1.fold' } : b)
  const invalid = structuredClone(voice)
  invalid.sound.cables[1].from = '@test.pitch'
  const stale = structuredClone(removed)
  stale.bindings.macros = voice.bindings.macros
  file('voice', saveRack(voice))
  file('reverse', saveRack(reverse))
  reverse.sound.modules.find(m => m.id === 'source').params.hz = 440
  file('reverse-captured', saveRack(reverse))
  file('removed', saveRack(removed))
  file('rebound', saveRack(rebound))
  file('invalid', JSON.stringify(invalid))
  file('stale', JSON.stringify(stale))
  file('loop', saveRack(physical(lesson.patch)))
  file('study', JSON.stringify(lesson.patch))
  file('lesson', JSON.stringify(voiceLesson.patch))
  const branch = structuredClone(voiceLesson.patch)
  branch.sound.cables.push({ from: 'motion.env', to: 'tone.fold-cv' }, { from: '@test.gate', to: 'tone.bias-cv' })
  file('branch', JSON.stringify(branch, null, 2) + '\r\n')
  const old = migrateStudy(lesson.patch)
  old.sound.cables.push({ from: 'source.tri', to: 'tone.bias-cv' })
  file('old', JSON.stringify(old))
  file('filter', saveRack({ ...voice, sound: { ...voice.sound, monitor: 'filter.lp' } }))
  const normal = { ...voice, sound: { ...voice.sound, monitor: 'split.b-out-1' } }
  file('normal', saveRack(normal))
  file('zero', saveRack(connect(normal, 'split.b-in', '@test.cc1')))
  function route(name, edge, from, to, monitor) {
    const next = connect(unplug(voice, 'cable-' + edge, to), from, to)
    file(name, saveRack({ ...next, sound: { ...next.sound, monitor } }))
  }
  route('audio-gate', 2, 'source.pul', 'motion.sig', 'motion.env')
  route('cv-pitch', 1, 'split.b-out-1', 'source.pitch', 'source.tri')
  route('feedback', 1, 'source.sin', 'source.pitch', 'source.tri')
  const cut = unplug(unplug(voice, 'cable-2', 'motion.sig'), 'cable-6', 'tone.in')
  const gate = connect(cut, '@test.gate', 'tone.in')
  file('gate-audio', saveRack({ ...gate, sound: { ...gate.sound, monitor: 'tone.out' } }))
}

// Independent reference. Expand the host's normalized automation analytically
// and feed each sample to the unmodified Wasm C boundary in actual units.
function automation(api, engine, rack, events) {
  const lanes = targets.map((target, i) => {
    const [id, key] = target.split('.')
    const node = rack.sound.modules.findIndex(m => m.id === id)
    const m = rack.sound.modules[node]
    const t = descriptor.registry.find(t => t.variant.model === m.model && t.model.revision === m.revision)
    const { min, max } = t.model.params[key]
    const goal = min + ((i + 1) / 10) * (max - min)
    const base = m.params[key]
    return frame => {
      const elapsed = frame - (i + 1) * 31 + 1, duration = 2300 + (i + 1) * 23
      let value
      if (elapsed > 0 && elapsed <= duration)
        value = elapsed === duration ? goal : base + (goal - base) * (elapsed / duration)
      if (i === 7 && frame >= 3000 && frame < 8000) value = 0.5 * ((frame - 2999) / 5000)
      if (value === undefined) return
      const param = t.slots.params.indexOf(key)
      events?.push([frame, node, param, value])
      assert.equal(api.tzdm_set(engine, 1, 0, node, param, value), 0)
      m.params[key] = value
    }
  })
  return frame => lanes.forEach(apply => apply(frame))
}

export function testHost(dir, client) {
  fixtures(dir)
  execFileSync(client, [], { cwd: dir, stdio: 'inherit' })
  const wasm = join(dir, 'engine.wasm')
  build('wasm', wasm)
  const module = new WebAssembly.Module(readFileSync(wasm))
  assert.deepEqual(WebAssembly.Module.imports(module), [])
  const api = new WebAssembly.Instance(module).exports
  const memory = api.memory.buffer
  assert.equal(memory.byteLength, 1048576)
  assert.throws(() => api.memory.grow(1), RangeError)
  const replays = process.argv.includes('--wasmtime') ? [] : null
  let compared = 0, maxRaw = 0, maxMonitor = 0
  function compare(name, rate, frames, scenario = 1) {
    const output = execFileSync(client, [name, rate, frames, scenario].map(String), { cwd: dir, maxBuffer: 4 * 2 ** 20 })
    const bytes = readFileSync(join(dir, name))
    const { mode, rack } = openPatch(bytes)
    const state = structuredClone(rack)
    const legacy = mode === 'legacy'
    const e = api.tzdm_create(rate)
    assert(e)
    const ptr = api.tzdm_plan_buffer(e)
    const image = (legacy ? compileRack : compilePhysicalRack)(rack, 1)
    new Uint8Array(memory, ptr, image.length).set(image)
    assert.equal(legacy ? api.tzdm_stage_reset(e, ptr) : api.tzdm_stage_physical_reset(e, ptr, 3088), 0)
    if (scenario) {
      assert.equal(api.tzdm_note_on(e, 1, scenario === 1 ? rate * 0.12 : 0, 0, 60, 100), 0)
      assert.equal(api.tzdm_note_off(e, 1, scenario === 1 ? rate / 4 : 6901, 0, 60), 0)
    }
    const events = replays ? [] : null
    const automate = scenario === 2 && automation(api, e, state, events)
    const volts = new Float64Array(memory, api.tzdm_volts(e), 2048)
    const monitor = new Float32Array(memory, api.tzdm_monitor(e), 2048)
    const raw = new Float64Array(frames), limited = new Float32Array(frames)
    for (let at = 0; at < frames;) {
      const n = Math.min(automate ? 1 : 2048, frames - at)
      if (automate) automate(at)
      assert.equal(api.tzdm_render(e, n), 0)
      raw.set(volts.subarray(0, n), at)
      limited.set(monitor.subarray(0, n), at)
      at += n
    }
    api.tzdm_destroy(e)
    const blocks = [0, 1, 16, 64, 128, 192, 257, 512, 2048, 4099]
    let offset = 0, at = 0, block = 0
    while (at < frames) {
      const n = Math.min(blocks[block++ % blocks.length], frames - at)
      for (let i = 0; i < n; i++) {
        const deltaV = Math.abs(raw[at + i] - output.readDoubleLE(offset + 8 * i))
        const deltaM = Math.abs(limited[at + i] - output.readFloatLE(offset + 8 * n + 4 * i))
        assert(deltaV <= 1e-8 && deltaM <= 1e-8, name + ' frame ' + (at + i))
        maxRaw = Math.max(maxRaw, deltaV)
        maxMonitor = Math.max(maxMonitor, deltaM)
      }
      at += n
      offset += n * 12
    }
    assert.equal(output.subarray(offset).toString(), legacy ? bytes.toString() : saveRack(state))
    if (replays) {
      const file = 'trace-' + replays.length
      writeFileSync(join(dir, file), output.subarray(0, offset))
      replays.push({ file, rate, frames, scenario, legacy, image: Buffer.from(image).toString('hex'), events, blocks })
    }
    compared += frames
    if (name === 'zero') assert(raw.every(x => !x))
    else assert(raw.some(x => x !== 0), name)
    if (name === 'lesson' && rate === 48000) {
      assert.equal(raw.findIndex(x => x !== 0), 5764)
      assert.equal(raw.findLastIndex(x => x !== 0) + 1, 16803)
    }
    if (name === 'filter') assert(raw.subarray(17760).some(v => Math.abs(v) > 0.01))
  }
  for (const rate of [8000, 24000, 36000, 44100, 48000, 96000, 384000]) {
    compare('lesson', rate, rate * 0.4)
    compare('voice', rate, 8195, 2)
  }
  for (const name of ['branch', 'filter', 'normal', 'zero', 'audio-gate', 'gate-audio', 'cv-pitch', 'feedback'])
    compare(name, 48000, 19200)
  for (const name of ['study', 'old']) compare(name, 48000, 19200, 0)
  if (replays) {
    const script = fileURLToPath(new URL('replay.py', import.meta.url))
    execFileSync('python3', [script], { cwd: dir, input: JSON.stringify(replays), stdio: ['pipe', 'inherit', 'inherit'] })
  }
  console.log('PASS G8 native stereo vs Wasm, 7 rates, 8 ramps, split blocks', { compared, maxRaw, maxMonitor })
}
