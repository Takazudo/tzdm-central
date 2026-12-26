import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { createInstance } from '../contracts/rack-v2.mjs'
import { voiceLesson } from '../contracts/voice-lesson.mjs'
import { compileRack } from './compile-v2.mjs'

// Every scenario uses the production exports and the native engine object.
// Compare status codes, raw doubles and monitor floats before checking the law.
function run(api, trace, scenario) {
  const e = api.tzdm_create(48000)
  assert(e)
  const ptr = api.tzdm_plan_buffer(e)
  const image = new Uint8Array(api.memory.buffer, ptr, api.tzdm_plan_bytes())
  const requests = [], buffers = []
  function command(op, expected, ...args) {
    const cmd = new Float64Array(7)
    cmd.set([op.charCodeAt(0), expected, ...args])
    requests.push(Buffer.from(cmd.buffer))
  }
  function plan(op, bytes, expected) {
    command(op, expected)
    requests.push(Buffer.from(bytes))
    image.set(bytes)
    const status = op === 'S' ? api.tzdm_stage(e, ptr) : api.tzdm_validate(ptr)
    assert.equal(status, expected)
  }
  const result = scenario({
    stage(rack, gen, expected = 0) { plan('S', compileRack(rack, gen), expected) },
    validate(bytes, expected) { plan('V', bytes, expected) },
    on(gen, offset, owner = 0, note = 60, velocity = 127, expected = 0) {
      command('N', expected, gen, offset, owner, note, velocity)
      assert.equal(api.tzdm_note_on(e, gen, offset, owner, note, velocity), expected)
    },
    off(gen, offset, expected = 0) {
      command('F', expected, gen, offset, 0, 60)
      assert.equal(api.tzdm_note_off(e, gen, offset, 0, 60), expected)
    },
    panic() {
      command('P', 0)
      api.tzdm_panic(e)
    },
    resume(gen, expected = 0) {
      command('U', expected, gen)
      assert.equal(api.tzdm_resume(e, gen), expected)
    },
    render(frames) {
      const volts = new Float64Array(frames), monitor = new Float32Array(frames)
      for (let i = 0; i < frames; i += 2048) {
        const n = Math.min(2048, frames - i)
        command('R', 0, n)
        assert.equal(api.tzdm_render(e, n), 0)
        volts.set(new Float64Array(api.memory.buffer, api.tzdm_volts(e), n), i)
        monitor.set(new Float32Array(api.memory.buffer, api.tzdm_monitor(e), n), i)
        buffers.push(Buffer.from(volts.buffer, i * 8, n * 8), Buffer.from(monitor.buffer, i * 4, n * 4))
      }
      return { volts, monitor }
    },
  })
  api.tzdm_destroy(e)
  const wasm = Buffer.concat(buffers)
  const native = execFileSync(trace, [], { input: Buffer.concat(requests), maxBuffer: wasm.length + 1024 })
  assert(native.equals(wasm), 'native and Wasm topology traces differ')
  return result
}

function rack(modules, pairs, monitor) {
  const cables = pairs.map(([from, to]) => ({ from, to }))
  return { format: 'tzdm.rack', version: 2, sound: { modules, cables, monitor } }
}

const env = createInstance('env', 'tzdm-ar', 2)
env.params = { rise: 0.04, fall: 0.1 }
const mix = createInstance('mix', 'tzdm-mix4', 1)
mix.params = { level1: 1, depth: 0, master: 1 }
const split = createInstance('split', 'tzdm-b-mult', 1)
const silent = block => block.volts.every(v => v === 0) && block.monitor.every(v => v === 0)

function feedback(api, trace, multiple, monitor) {
  const before = multiple
    ? rack([split, env], [['@test.gate', 'split.a-in'], ['split.b-out-1', 'env.sig']], monitor)
    : rack([mix, env], [['@test.gate', 'mix.in1'], ['mix.out', 'env.sig']], monitor)
  const after = structuredClone(before)
  if (multiple) after.sound.cables.push({ from: 'split.b-out-2', to: 'split.b-in' })
  else after.sound.cables[0].from = 'mix.out'
  return run(api, trace, ({ stage, on, off, render, panic, resume }) => {
    stage(before, 1)
    on(1, 0)
    const held = render(2048)
    assert.equal(held.volts.at(-1), monitor === 'env.env' ? 8 : 5)
    stage(after, 2)
    off(2, 0)
    const tail = render(98304)
    panic()
    const muted = render(128)
    resume(2)
    const resumed = render(2048)
    return { tail, muted, resumed }
  })
}

function removeSource(api, trace, restore, pitch, remove = true) {
  const voice = structuredClone(voiceLesson.patch)
  if (!pitch) voice.sound.cables.shift()
  if (!restore) voice.sound.monitor = 'motion.env'
  const removed = structuredClone(voice)
  removed.sound.modules.shift()
  removed.sound.cables = removed.sound.cables.filter(c =>
    !c.from.startsWith('source.') && !c.to.startsWith('source.'))
  return run(api, trace, ({ stage, on, render }) => {
    stage(voice, 1)
    on(1, 8193)
    render(2048)
    if (remove) stage(removed, 2)
    render(2048)
    if (remove && restore) stage(voice, 3)
    return render(16384)
  })
}

// A change on the independently patched B bank must not disturb A. Also
// preserve the held key through reorder when ASR uses the implicit normal.
function compatibleEdits(api, trace) {
  for (const normal of [false, true]) {
    const osc = createInstance('osc', 'tzdm-osc', 2)
    const route = normal ? 'split.b-out-3' : 'split.a-out-1'
    const before = rack([split, env, osc], [['@test.gate', 'split.a-in'], [route, 'env.sig']], 'env.env')
    if (!normal) before.sound.cables.push({ from: 'osc.tri', to: 'split.b-in' })
    const edited = structuredClone(before)
    edited.sound.modules.reverse()
    edited.sound.modules[1].params.rise = 0.25
    if (!normal) edited.sound.cables[2].from = 'osc.sin'
    const play = edit => run(api, trace, ({ stage, on, off, render }) => {
      stage(before, 1)
      on(1, 0)
      off(1, 4097)
      assert.equal(render(2048).volts.at(-1), 8)
      if (edit) {
        stage(edited, 2)
        off(1, 0, 3) // stale
        stage(before, 3, 4) // busy
      }
      return render(8192)
    })
    const expected = play(false)
    assert.equal(expected.volts.findIndex(v => v < 8), 4100 - 2048)
    assert.equal(expected.volts.indexOf(0), 8899 - 2048)
    assert.deepEqual(play(true), expected)
  }
}

// B is in a live oscillator-driven VCF feedback path. An incompatible edit on A
// and panic while A is held must each preserve every raw sample on B.
function independentFeedback(api, trace) {
  const osc = createInstance('osc', 'tzdm-osc', 2)
  const filter = createInstance('filter', 'tzdm-vcf', 1)
  const before = rack([split, env, filter, osc], [
    ['@test.gate', 'split.a-in'], ['split.a-out-1', 'env.sig'], ['osc.tri', 'filter.in'],
    ['filter.lp', 'split.b-in'], ['split.b-out-3', 'filter.freq-cv'],
  ], 'filter.lp')
  const after = structuredClone(before)
  after.sound.cables.shift()
  after.sound.modules.reverse()
  const play = mode => run(api, trace, ({ stage, on, render, panic, resume }) => {
    stage(before, 1)
    on(1, 0)
    render(2048)
    if (mode === 'edit') stage(after, 2)
    if (mode === 'panic') {
      panic()
      resume(1)
    }
    return render(2048)
  })
  const expected = play('none')
  assert(expected.volts.some(v => Math.abs(v) > 0.1))
  assert.deepEqual(play('edit'), expected)
  assert.deepEqual(play('panic'), expected)
}

// Neither member of the new loop was driven by a note. Retaining even one
// member's previous output would circulate the last LOOP envelope forever.
function newCycle(api, trace) {
  const loop = createInstance('loop', 'tzdm-ar', 1)
  const before = rack([loop, mix, split, env], [
    ['loop.env', 'mix.in1'], ['mix.out', 'split.a-in'], ['@test.gate', 'env.sig'],
  ], 'mix.out')
  const after = structuredClone(before)
  after.sound.cables[0].from = 'split.a-out-2'
  run(api, trace, ({ stage, on, render }) => {
    stage(before, 1)
    on(1, 0)
    assert(render(2048).volts.at(-1) > 0)
    stage(after, 2)
    assert(silent(render(2048)))
    after.sound.monitor = 'env.env'
    stage(after, 3)
    assert(render(128).volts.every(v => v === 8))
  })
}

function pendingPanic(api, trace) {
  const gain = structuredClone(mix)
  gain.params = { level1: 0.25, depth: 1, master: 1 }
  const active = rack([gain, env], [
    ['@test.gate', 'mix.in1'], ['mix.out', 'mix.cv1'], ['mix.out', 'env.sig'],
  ], 'env.env')
  const candidate = structuredClone(active)
  candidate.sound.modules.reverse()
  run(api, trace, ({ stage, on, render, panic, resume }) => {
    stage(active, 1)
    on(1, 0)
    assert.equal(render(2048).volts.at(-1), 8)
    stage(candidate, 2)
    on(2, 8193)
    panic()
    resume(2, 3)
    stage(candidate, 2, 3)
    assert(silent(render(128)))
    resume(1)
    assert(silent(render(16384)))
    stage(candidate, 3)
    on(3, 0)
    assert.equal(render(2048).volts.at(-1), 8)
  })
}

function bounds(api, trace) {
  const modules = Array.from({ length: 32 }, (_, i) => createInstance('m' + i, 'tzdm-b-mult', 1))
  modules[0] = createInstance('osc', 'tzdm-osc', 2)
  modules[1] = env
  const plan = compileRack(rack(modules, [], null), 1)
  const view = new DataView(plan.buffer)
  run(api, trace, ({ validate, stage, on, render }) => {
    // Test every module address, including the final bank at 252..254,
    // all adapter addresses and the two boundaries beyond them.
    for (const address of [...Array.from({ length: 262 }, (_, i) => i), 0xffffffff]) {
      const slot = (address - 1) % 8
      const width = address <= 8 ? 4 : address <= 16 ? 1 : 6
      const valid = address === 0 || (address <= 256 && slot < width)
      for (const field of [12, 16 + 52, 16 + 56, 16 + 96 + 52, 16 + 96 + 56]) {
        view.setUint32(field, address, true)
        const input = valid || (address >= 257 && address <= 260)
        const allowed = field === 12 ? valid : (field - 16) % 96 === 52 ? address === 0 : input
        validate(plan, allowed ? 0 : 1)
        view.setUint32(field, 0, true)
      }
    }
    stage(rack([split], [['@test.gate', 'split.a-in']], 'split.a-out-1'), 1)
    for (const [i, max] of [0xffffffff, 0xffffffff, 15, 127, 127].entries()) {
      for (const bad of [-1, 0.25, max + 1, NaN, -Infinity, Infinity]) {
        const args = [1, 0, 0, 60, 127]
        args[i] = bad
        on(...args, 1)
      }
    }
    on(0, 0, 0, 60, 127, 1)
    on(2, 0, 0, 60, 127, 3)
    assert(silent(render(257)))
  })
}

export function testTopology(api, trace) {
  const loops = ['mix.out', 'env.env', 'split.b-out-1', 'env.env'].map((monitor, i) =>
    feedback(api, trace, i >= 2, monitor))
  const deleted = [false, true].flatMap(pitch => [false, true].map(restore =>
    removeSource(api, trace, restore, pitch)))
  for (const loop of loops) assert(silent(loop.tail) && silent(loop.muted) && silent(loop.resumed))
  for (const block of deleted) assert(silent(block))
  // A queued note does sound with pitch unplugged if the chain stays intact.
  const control = removeSource(api, trace, true, false, false)
  assert.equal(control.volts.findIndex(v => v !== 0), 8193 + 4 - 4096)
  assert(control.volts.some(v => Math.abs(v) > 1))
  compatibleEdits(api, trace)
  independentFeedback(api, trace)
  newCycle(api, trace)
  pendingPanic(api, trace)
  bounds(api, trace)
  console.log('PASS native/production Wasm topology edits, cold feedback, upstream removal, panic, bounds')
}
