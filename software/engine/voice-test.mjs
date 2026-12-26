import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createInstance, testVoltages } from '../contracts/rack-v2.mjs'
import { migrateStudy } from '../contracts/patch.mjs'
import { lesson as study } from '../contracts/lesson.mjs'
import { voiceLesson } from '../contracts/voice-lesson.mjs'
import { build } from './build.mjs'
import { testPhysical } from './physical-test.mjs'
import { testTopology } from './topology-test.mjs'
import { compileRack } from './compile-v2.mjs'

const lesson = voiceLesson.patch
const varying = [1, 16, 64, 128, 192, 257, 512, 2048, 4099]
const voice = ['source.tri', 'motion.env', 'split.a-out-2', 'tone.out', 'filter.lp', 'mix.out']
const probes = ['source.tri', 'motion.env', 'keys.a-out-1', 'keys.b-out-3', 'cv.a-out-3', 'cv.b-out-3']
const mult = id => createInstance(id, 'tzdm-b-mult', 1)
const boundary = {
  ...lesson, sound: {
    modules: [...lesson.sound.modules.slice(0, 2), mult('keys'), mult('cv')],
    cables: [...lesson.sound.cables.slice(0, 2),
      { from: '@test.pitch', to: 'keys.a-in' }, { from: '@test.gate', to: 'keys.b-in' },
      { from: '@test.velocity', to: 'cv.a-in' }, { from: '@test.cc1', to: 'cv.b-in' }],
    monitor: null,
  },
}

function nativeTrace(temp) {
  const cwd = fileURLToPath(new URL('.', import.meta.url))
  const object = join(temp, 'engine.o'), direct = join(temp, 'direct.o'), trace = join(temp, 'voice')
  build('native', object, ['-c'])
  execFileSync(process.env.ZIG, ['build-obj', '../dsp/trace.zig', '-O', 'ReleaseFast', '-fPIC',
    '-femit-bin=' + direct], { cwd, stdio: 'inherit' })
  execFileSync(process.env.CXX || 'c++', ['-std=c++17', '-O2', '-ffp-contract=off', '-Wall', '-Wextra',
    '-Werror', 'voice-traces.cpp', object, direct, '-o', trace], { cwd, stdio: 'inherit' })
  return trace
}

function load(api, e, image, reset = false) {
  const ptr = api.tzdm_plan_buffer(e)
  assert.equal(image.byteLength, 3088)
  new Uint8Array(api.memory.buffer, ptr, image.byteLength).set(image)
  return reset ? api.tzdm_stage_reset(e, ptr) : api.tzdm_stage(e, ptr)
}

function schedule(api, e, rate, events) {
  const on = (at, owner, note, v) => assert.equal(api.tzdm_note_on(e, 1, at, owner, note, v), 0)
  const off = (at, owner, note) => assert.equal(api.tzdm_note_off(e, 1, at, owner, note), 0)
  if (!events) {
    on(rate * 120 / 1000, 0, 60, 100)
    off(rate / 4, 0, 60)
    return
  }
  on(4097, 1, 72, 1)
  off(2048, 0, 60)
  on(2047, 1, 72, 0)
  on(128, 1, 72, 127)
  on(127, 0, 60, 96)
  off(1, 0, 48)
  on(0, 0, 48, 64)
  for (const [at, value] of [[128, 127], [128, 42], [4097, 0]])
    assert.equal(api.tzdm_cc1(e, 1, at, value), 0)
}

// Independent timeline. The adapters arrive one frame after the event and
// the oscillator and ASR emit their pre-update values.
function checkBoundary(taps, rate) {
  let phase = 0, env = 0
  for (let i = 0; i < 4099; ++i) {
    const n = i - 1
    const note = n < 0 ? 60 : n < 127 ? 48 : n < 128 ? 60 : n < 2047 ? 72 : n < 4097 ? 60 : 72
    const velocity = n === 0 ? 64 : n === 127 || n === 2047 ? 96
      : n >= 128 && n < 2047 ? 127 : n >= 4097 ? 1 : 0
    const gate = velocity !== 0
    const expected = testVoltages(note, gate, velocity, n >= 128 && n < 4097 ? 42 : 0)
    for (const [j, v] of Object.values(expected).entries()) assert.equal(taps[j + 2][i], v)
    assert(Math.abs(taps[0][i] - 5 * (1 - 4 * Math.abs(phase - 0.5))) < 1e-8)
    assert(Math.abs(taps[1][i] - env) < 1e-8)
    phase = (phase + 220 * 2 ** ((note - 60) / 12) / rate) % 1
    env = Math.max(0, Math.min(8, env + (gate ? 8 / (0.04 * rate) : -8 / (0.1 * rate))))
  }
}

function measure([tri, env, copy, , lp, raw], rate) {
  const on = rate * 120 / 1000 + 1, off = rate / 4 + 1
  const zero = off + rate / 10 + 2
  assert.equal(env.findIndex(v => v > 0), on + 1)
  assert.equal(env.indexOf(8), on + rate / 25)
  assert.equal(env.findIndex((v, i) => i >= off && v < 8), off + 1)
  assert.equal(env.indexOf(0, off), zero - 2)
  assert.equal(raw.findIndex(v => v !== 0), on + 3)
  assert.equal(raw.findLastIndex(v => v !== 0), zero - 1)
  let held = 0, tailLP = 0, tailTri = 0
  for (let n = 0; n < raw.length; ++n) {
    assert.equal(copy[n], n ? env[n - 1] : 0)
    if (n >= rate * 0.2 && n < rate * 0.245) {
      held = Math.max(held, Math.abs(raw[n]))
      assert.equal(raw[n], lp[n - 1]) // aligned gain exactly one
    }
    if (n >= rate * 0.37) {
      tailLP = Math.max(tailLP, Math.abs(lp[n]))
      tailTri = Math.max(tailTri, Math.abs(tri[n]))
    }
  }
  assert(held >= 0.05 && tailLP > 0.01 && tailTri > 4)
  const floors = [raw.subarray(0, Math.ceil(rate * 0.117)), raw.subarray(Math.ceil(rate * 0.37))]
    .map(data => {
      const min = Math.min(...data), max = Math.max(...data)
      const peak = Math.max(Math.abs(min), Math.abs(max))
      const half = (max - min) / 2
      assert(peak <= 0.001 && half <= 0.001)
      return [peak, half]
    })
  return { rate, first: on + 3, zero, held, tailLP, floors }
}

function matrix(api, temp, rates) {
  const trace = nativeTrace(temp)
  testTopology(api, trace)
  testPhysical(api, trace)
  let frames = 0, probesChecked = 0, maxVolts = 0, maxMonitor = 0, monitorFloor = 0
  for (const rate of [...rates, 8000, 384000]) {
    for (const events of [false, true]) {
      const rack = events ? boundary : lesson
      const length = events ? 4099 : rate * 2 / 5
      for (const block of [...varying, 0]) {
        const bytes = execFileSync(trace, [rate, block, Number(events)].map(String),
          { maxBuffer: length * 12 * 8 })
        assert.equal(bytes.length, length * 12 * 8)
        const ref = new Float64Array(bytes.buffer, bytes.byteOffset, length * 12)
        const taps = []
        for (const [c, monitor] of (events ? probes : voice).entries()) {
          const e = api.tzdm_create(rate)
          assert(e)
          assert.equal(load(api, e, compileRack({ ...rack, sound: { ...rack.sound, monitor } }, 1)), 0)
          schedule(api, e, rate, events)
          assert.equal(api.tzdm_render(e, 0), 0)
          assert.equal(api.tzdm_render(e, 4099), 2)
          assert.equal(api.tzdm_generation(e), 0)
          const raw = new Float64Array(api.memory.buffer, api.tzdm_volts(e), 2048)
          const audio = new Float32Array(api.memory.buffer, api.tzdm_monitor(e), 2048)
          const result = new Float64Array(length)
          for (let start = 0, turn = 0; start < length;) {
            let request = block || varying[turn++ % varying.length]
            while (request > 0 && start < length) {
              const count = Math.min(2048, request, length - start)
              assert.equal(api.tzdm_render(e, count), 0)
              for (let i = 0; i < count; ++i) {
                const n = start + i, pos = 12 * n + 2 * c
                const v = Math.abs(raw[i] - ref[pos]), m = Math.abs(audio[i] - ref[pos + 1])
                if (!(v <= 1e-8 && m <= 1e-8 && Math.abs(raw[i]) <= 12 && Math.abs(audio[i]) <= 0.25))
                  assert.fail([monitor, rate, block, n, v, m].join('/'))
                result[n] = raw[i]
                maxVolts = Math.max(maxVolts, v)
                maxMonitor = Math.max(maxMonitor, m)
                if (!events && c === 5 && (n < rate * 0.117 || n >= rate * 0.37))
                  monitorFloor = Math.max(monitorFloor, Math.abs(audio[i]))
              }
              start += count
              request -= count
            }
          }
          assert.equal(api.tzdm_generation(e), 1)
          taps.push(result)
          api.tzdm_destroy(e)
        }
        if (events) {
          checkBoundary(taps, rate)
          probesChecked += length
        } else {
          const stats = measure(taps, rate)
          if (!block) console.log('R02 lesson', JSON.stringify(stats))
          frames += length
        }
      }
    }
  }
  assert(monitorFloor <= 0.00004)
  console.log('PASS R02 direct/native/production Wasm', frames, 'lesson frames × 6 taps,',
    probesChecked, 'event frames × 6 taps, max errors', maxVolts, maxMonitor, 'monitor floor', monitorFloor)
}

// Exercise the actual production exports independently of the C++ test build.
function badPlans(api, enabled) {
  const image = compileRack(lesson, 1)
  const view = new DataView(image.buffer)
  const node = i => 16 + 96 * i
  const field = offset => view.getUint32(offset, true)
  assert.deepEqual([0, 4, 8, 12].map(field), [2, 1, 6, 41])
  assert.deepEqual(lesson.sound.modules.map((_, i) =>
    [48, 52, 56, 60].map(offset => field(node(i) + offset))), [
    [4, 0, 257, 0], [5, 0, 258, 0], [6, 9, 0, 0],
    [3, 2, 0, 0], [7, 25, 17, 0], [8, 33, 18, 0],
  ])
  for (const mutate of [
    r => { r.version = 1 }, r => { r.sound.modules[0].dspRevision = 1 },
    r => { r.sound.modules[2].variantRevision = 1 }, r => { r.sound.monitor = '@test.pitch' },
    r => { r.sound.cables[0].from = '@test.cc2' }, r => { r.sound.modules[1].fixed.mode = 'loop' },
    r => { r.sound.modules[4].params.res = NaN },
    r => { r.sound.cables.push({ from: 'split.b-out-1', to: 'motion.sig' }) },
  ]) {
    const invalid = structuredClone(lesson)
    mutate(invalid)
    assert.throws(() => compileRack(invalid, 1))
  }
  const e = api.tzdm_create(48000)
  if (!enabled) {
    assert.equal(load(api, e, image), 1)
    api.tzdm_destroy(e)
    return
  }
  for (const [offset, value, double] of [
    [0, 0], [0, 1], [0, 3], [4, 0], [12, 5], [12, 23], [12, 49], [12, 256], [12, 257], [12, 260],
    [node(0) + 52, 257], [node(1) + 52, 258], [node(2) + 60, 258], [node(0) + 56, 261],
    [node(1) + 56, 0xffffffff], [node(1) + 56, 23], [node(2) + 52, 256], [node(6), 1],
    [node(0) + 72, 1, true], [node(1) + 80, 1, true], [node(2) + 64, 1, true],
    [node(4) + 64, Infinity, true], [node(4) + 72, NaN, true], [node(4) + 80, -1.01, true],
    [node(5) + 80, 1.1, true], [node(5) + 88, -Infinity, true],
    ...[0, 9, 10, 11, 12, 0xffffffff].map(code => [node(2) + 48, code]),
  ]) {
    const bad = image.slice(), bytes = new DataView(bad.buffer)
    if (double) bytes.setFloat64(offset, value, true)
    else bytes.setUint32(offset, value, true)
    assert.equal(load(api, e, bad), 1)
    assert.equal(api.tzdm_validate(api.tzdm_plan_buffer(e)), 1)
  }
  assert.equal(load(api, e, image), 0)
  for (const x of [-1, 0.25, NaN, Infinity, -Infinity, 2 ** 32]) {
    for (let i = 0; i < 5; ++i) {
      const args = [1, 0, 0, 60, 64]
      args[i] = x
      assert.equal(api.tzdm_note_on(e, ...args), 1)
    }
    assert.equal(api.tzdm_cc1(e, 1, 0, x), 1)
    assert.equal(api.tzdm_set(e, 1, 0, 4, 0, x === 0.25 ? 1.1 : x), 1)
  }
  assert.equal(api.tzdm_note_on(e, 1, 0, 16, 60, 64), 1)
  assert.equal(api.tzdm_note_on(e, 1, 0, 0, 128, 64), 1)
  assert.equal(api.tzdm_note_on(e, 1, 0, 0, 60, 128), 1)
  assert.equal(api.tzdm_cc1(e, 1, 0, 128), 1)
  assert.equal(api.tzdm_note_off(e, 0, 0, 0, 60), 1)
  assert.equal(api.tzdm_note_on(e, 2, 0, 0, 60, 127), 3)
  assert.equal(api.tzdm_cc1(e, 2, 0, 127), 3)
  assert.equal(api.tzdm_note_on(e, 1, 0xffffffff, 0, 60, 127), 0)
  assert.equal(api.tzdm_render(e, 2048), 0)
  assert(new Float64Array(api.memory.buffer, api.tzdm_volts(e), 2048).every(v => v === 0))
  api.tzdm_destroy(e)
}

function render(api, e, count) {
  assert.equal(api.tzdm_render(e, count), 0)
  return new Float64Array(api.memory.buffer, api.tzdm_volts(e), count).slice()
}

function upgrade(api) {
  const old = migrateStudy(study.patch)
  const e = api.tzdm_create(44100), ref = api.tzdm_create(44100)
  for (const h of [e, ref]) {
    assert.equal(load(api, h, compileRack(old, 1)), 0)
    assert.equal(api.tzdm_note_on(h, 1, 0, 0, 60, 100), 1)
    render(api, h, 257)
  }
  const mixed = structuredClone(old)
  mixed.version = 2
  mixed.sound.modules.reverse()
  mixed.sound.modules.push(createInstance('osc2', 'tzdm-osc', 2), createInstance('asr', 'tzdm-ar', 2))
  mixed.sound.cables.push({ from: '@test.pitch', to: 'osc2.pitch' }, { from: '@test.gate', to: 'asr.sig' })
  assert.equal(load(api, e, compileRack(mixed, 2)), 0)
  assert.equal(api.tzdm_note_on(e, 2, 0, 0, 72, 127), 0)
  assert.deepEqual(render(api, e, 2048), render(api, ref, 2048))
  for (const h of [e, ref]) api.tzdm_destroy(h)
}

function edits(api) {
  const e = api.tzdm_create(48000), ref = api.tzdm_create(48000)
  const same = count => assert.deepEqual(render(api, e, count), render(api, ref, count))
  for (const handle of [e, ref]) {
    assert.equal(load(api, handle, compileRack(lesson, 1)), 0)
    assert.equal(api.tzdm_note_on(handle, 1, 0, 0, 48, 64), 0)
    assert.equal(api.tzdm_note_on(handle, 1, 12, 1, 72, 127), 0)
    assert.equal(api.tzdm_note_off(handle, 1, 4097, 0, 48), 0)
  }
  same(150)
  assert.equal(api.tzdm_set(e, 1, 12, 0, 0, 440), 0) // superseded automation
  const reordered = structuredClone(lesson)
  reordered.sound.modules.reverse()
  reordered.sound.modules.push(createInstance('other', 'tzdm-osc', 2))
  reordered.sound.modules[0].params.master = 0.8
  assert.equal(api.tzdm_set(ref, 1, 0, 5, 2, 0.8), 0)
  assert.equal(load(api, e, compileRack(reordered, 2)), 0)
  assert.equal(api.tzdm_note_off(e, 1, 0, 1, 72), 3)
  assert.equal(api.tzdm_note_off(e, 2, 257, 1, 72), 0)
  assert.equal(api.tzdm_note_off(ref, 1, 257, 1, 72), 0)
  assert.equal(load(api, e, compileRack(lesson, 3)), 4)
  same(512)
  reordered.sound.modules.pop()
  assert.equal(load(api, e, compileRack(reordered, 3)), 0)
  same(512)
  const rejected = compileRack(lesson, 4)
  rejected[0] = 0
  assert.equal(load(api, e, rejected, true), 1)
  for (let i = 0; i < 5; ++i) same(2048) // includes both releases and tail
  assert(render(api, e, 257).every(v => v === 0))
  api.tzdm_destroy(ref)

  let generation = 3
  const stage = (rack, reset = false) => assert.equal(load(api, e, compileRack(rack, ++generation), reset), 0)
  for (const id of [...lesson.sound.modules.map(m => m.id), 'gate', 'feedback', 'replace', 'reset']) {
    stage(lesson, true)
    assert.equal(api.tzdm_note_on(e, generation, 0, 0, 60, 100), 0)
    assert.equal(api.tzdm_note_on(e, generation, 2049, 1, 72, 100), 0)
    assert(render(api, e, 2048).some(v => Math.abs(v) > 0.05))
    const candidate = structuredClone(lesson)
    const s = candidate.sound
    if (id === 'gate') s.cables = s.cables.filter(c => c.from !== '@test.gate')
    else if (id === 'feedback') {
      s.cables[1].from = 'motion.env'
      s.monitor = 'motion.env'
    } else if (id === 'replace') {
      s.modules[1].id = 'other'
      s.cables[1].to = 'other.sig'
      s.cables[2].from = 'other.env'
    } else if (id !== 'reset') {
      s.modules = s.modules.filter(m => m.id !== id)
      s.cables = s.cables.filter(c => ![c.from, c.to].some(key => key.startsWith(id + '.')))
      if (id === 'mix') s.monitor = null
    }
    stage(candidate, id === 'reset')
    const samples = render(api, e, 257)
    if (id === 'feedback') assert(samples.every(v => v === 0))
    stage(lesson) // undo, never replay keys
    for (let i = 0; i < 3; ++i) render(api, e, 2048)
    assert(render(api, e, 257).every(v => v === 0), id)
  }
  stage(lesson)
  assert.equal(api.tzdm_note_on(e, generation, 0, 1, 72, 127), 0)
  assert(render(api, e, 2048).some(v => Math.abs(v) > 0.05))
  stage(reordered)
  assert.equal(api.tzdm_set(e, generation, 1, 0, 0, 1), 0)
  assert.equal(api.tzdm_note_on(e, generation, 1, 0, 60, 127), 0)
  api.tzdm_panic(e)
  assert.equal(api.tzdm_resume(e, generation), 3)
  assert.equal(api.tzdm_generation(e), generation - 1)
  assert.equal(api.tzdm_resume(e, generation - 1), 0)
  assert(render(api, e, 2048).every(v => v === 0))
  assert.equal(load(api, e, compileRack(lesson, generation)), 3)
  stage(lesson)
  assert(render(api, e, 2048).every(v => v === 0))
  api.tzdm_destroy(e)
}

function safety(api) {
  const handles = [8000, 44100, 96000, 384000].map(rate => api.tzdm_create(rate))
  assert.equal(new Set(handles).size, 4)
  assert(!handles.includes(0))
  assert.equal(api.tzdm_create(48000), 0)
  const [full, quiet, running, loop] = handles
  const modules = Array.from({ length: 32 }, (_, i) => mult('m' + i))
  const cables = modules.flatMap(({ id }) => [
    { from: '@test.gate', to: id + '.a-in' }, { from: '@test.velocity', to: id + '.b-in' },
  ])
  const max = { ...lesson, sound: { modules, cables, monitor: 'm31.b-out-3' } }
  assert.equal(load(api, full, compileRack(max, 1)), 0)
  const dry = structuredClone(lesson)
  dry.sound.cables = dry.sound.cables.filter(c => c.to !== 'mix.cv1')
  assert.equal(load(api, quiet, compileRack(dry, 1)), 0)
  assert.equal(load(api, running, compileRack(lesson, 1)), 0)
  const feedback = structuredClone(lesson)
  feedback.sound.monitor = 'filter.lp'
  feedback.sound.modules[0].params.hz = 440
  feedback.sound.modules[4].params = { freq: 1, res: 1, depth: -1 }
  feedback.sound.cables.find(c => c.to === 'filter.freq-cv').from = 'filter.lp'
  assert.equal(load(api, loop, compileRack(feedback, 1)), 0)
  for (const e of handles) assert.equal(api.tzdm_note_on(e, 1, 0, 15, e === loop ? 127 : 60, 127), 0)
  let peak = 0
  for (let block = 0; block < 384; ++block) {
    if (block === 8) {
      feedback.sound.cables.find(c => c.to === 'filter.in').from = 'filter.lp'
      assert.equal(load(api, loop, compileRack(feedback, 2)), 0)
    }
    if (block === 20) api.tzdm_panic(full)
    assert(render(api, full, 2048).every((v, i) => v === (block >= 20 || (!block && !i) ? 0 : 5)))
    assert(render(api, quiet, 2048).every(v => v === 0))
    const held = render(api, running, 2048)
    assert(held.every(v => Math.abs(v) <= 12))
    if (block > 2) assert(held.some(v => Math.abs(v) > 0.05))
    for (const v of render(api, loop, 2048)) peak = Math.max(peak, Math.abs(v))
    assert(new Float32Array(api.memory.buffer, api.tzdm_monitor(loop), 2048).every(v => Math.abs(v) <= 0.25))
  }
  assert(peak > 0.01 && peak <= 12)
  for (const e of handles) api.tzdm_destroy(e)
}

export function testVoice(api, temp, rates) {
  badPlans(api, !!process.env.ZIG)
  if (!process.env.ZIG) {
    console.log('SKIP R02 engine. Set ZIG to Zig 0.14.1 to run the ABI 2 matrix.')
    return
  }
  upgrade(api)
  edits(api)
  safety(api)
  console.log('PASS R02 plan faults, ownership, saturation, remap, held deletion, reset and panic')
  matrix(api, temp, rates)
}
