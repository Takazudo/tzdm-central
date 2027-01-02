import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { compileRack as combined } from './compile-v2.mjs'
import { testWide } from './wide-test.mjs'
import { testVoice } from './voice-test.mjs'
import { build } from './build.mjs'
import { compileRack, slots } from './compile.mjs'
import { createInstance, limits, migrateStudy } from '../contracts/patch.mjs'
import { studies } from '../contracts/test/fixtures.mjs'
import host from '../contracts/host-map.json' with { type: 'json' }
import signals from '../../signals/results.json' with { type: 'json' }

const temp = mkdtempSync(join(tmpdir(), 'tzdm-engine-'))
const native = join(temp, 'trace')
const blocks = [1, 16, 64, 128, 192, 257, 512, 2048]
const rates = [24000, 36000, 44100, 48000, 96000]

function wasm(path) {
  const compiled = new WebAssembly.Module(readFileSync(path))
  assert.deepEqual(WebAssembly.Module.imports(compiled), [])
  const api = new WebAssembly.Instance(compiled).exports
  assert.equal(api.memory.buffer.byteLength, 1048576)
  assert.throws(() => api.memory.grow(1), RangeError)
  return api
}

async function packageBoundary() {
  for (const entry of ['compile', 'compile-v2', 'compile-v3', 'compile-receivers', 'build']) {
    assert.equal(await import('@tzdm/engine/' + entry), await import('./' + entry + '.mjs'))
  }
  const api = await import('@tzdm/engine/compile-v3')
  assert.deepEqual(Object.keys(api), ['compilePhysicalRack', 'physicalRuntime'])
  const { compilePhysicalRack, physicalRuntime } = api
  assert.equal(physicalRuntime.compile, compilePhysicalRack)
  const { voiceLesson } = await import('@tzdm/contracts/voice-lesson')
  const { rack } = physicalRuntime.openPatch(JSON.stringify(voiceLesson.patch))
  assert.deepEqual(compilePhysicalRack(rack, 37), combined(voiceLesson.patch, 37))
  assert.equal(physicalRuntime.probeAddress(rack.sound.modules, 'motion.sig'), 265)
  for (const path of ['compile-v3.mjs', 'physical-test', 'physical-test.mjs', 'voice-test.mjs',
    'wide-build', 'compile-wide', 'wide.h', 'wide-test.mjs', 'measure.mjs', 'engine.cpp', 'engine.h', 'probes.hpp', 'package.json']) {
    await assert.rejects(import('@tzdm/engine/' + path), { code: 'ERR_PACKAGE_PATH_NOT_EXPORTED' })
  }
  console.log('PASS engine package exports, physical compiler and runtime, private paths blocked')
}

function contracts() {
  assert.deepEqual([limits.modules, limits.cables, limits.idLength], [32, 64, 48])
  for (const [name, model] of Object.entries(host.models)) {
    for (const group of ['params', 'inputs', 'outputs']) {
      assert.deepEqual(model[group].slice(0, -1), slots[name][group])
      assert.equal(model[group].at(-1), null)
    }
  }
  const doc = readFileSync(new URL('README.md', import.meta.url), 'utf8')
  const mapped = Array.from(doc.matchAll(/^\| `([a-z-]+)` \|/gm), match => match[1])
  assert.deepEqual(mapped.sort(), Object.keys(signals.patches).sort())
  // All twelve original ABI 1 images in fixture order, generation 1.
  const digest = createHash('sha256')
  for (const { patch } of studies()) {
    const old = migrateStudy(patch)
    const image = compileRack(old, 1)
    assert.deepEqual(combined(old, 1), image)
    digest.update(image)
  }
  assert.equal(digest.digest('hex'), 'bb405a225f0f2c1aacc7979418e03a1706d877215c67f43bc6f967e891d45b71')
  const rack = migrateStudy(studies().next().value.patch)
  for (const generation of [0, -1, 1.2, NaN, 2 ** 32]) assert.throws(() => compileRack(rack, generation))
  rack.sound.cables.push({ from: 'motion.env', to: 'tone.in' })
  assert.throws(() => compileRack(rack, 1), /Multiple writers/)
  rack.sound.cables.pop()
  rack.sound.modules[0].dspRevision++
  assert.throws(() => compileRack(rack, 1), /Unsupported revision/)
}

function instrumented() {
  const checks = join(temp, 'checks')
  const testWasm = join(temp, 'checks.wasm')
  const args = ['-DTZDM_TEST', 'checks.cpp']
  build('native', checks, args)
  execFileSync(checks, { stdio: 'inherit' })
  build('wasm', testWasm, args, ['checks'])
  const line = wasm(testWasm).checks()
  assert.equal(line, 0, 'Wasm assertion at checks.cpp:' + line)
  console.log('PASS delays, fan-out, feedback, gate edges, independent handles, live edits, limits, rollback and priority')
}

function stage(api, e, image) {
  assert.equal(image.length, api.tzdm_plan_bytes())
  const address = api.tzdm_plan_buffer(e)
  const scratch = new Uint8Array(api.memory.buffer, address, image.length)
  scratch.set(image)
  const valid = api.tzdm_validate(address)
  const status = api.tzdm_stage(e, address)
  assert.equal(valid, status)
  scratch.fill(0) // a successful stage took a copy
  return status
}

function production(api) {
  const all = Array.from({ length: 4 }, () => api.tzdm_create(48000))
  assert.equal(new Set(all).size, 4)
  assert(!all.includes(0))
  assert.equal(api.tzdm_create(48000), 0)
  const [one, two] = all
  const id = 'a'.repeat(48)
  const source = createInstance(id, 'tzdm-osc')
  const sound = { modules: [source], cables: [], monitor: id + '.tri' }
  const rack = { format: 'tzdm.rack', version: 1, sound }
  const image = compileRack(rack, 1)
  assert.equal(stage(api, one, image), 0)
  source.params.hz = 220
  assert.equal(stage(api, two, compileRack(rack, 1)), 0)
  const volts = e => new Float64Array(api.memory.buffer, api.tzdm_volts(e), 2048)
  for (const e of all) assert.equal(api.tzdm_render(e, 128), 0)
  assert.notEqual(volts(one)[127], volts(two)[127])
  assert.equal(volts(all[2])[127], 0)
  api.tzdm_destroy(two)
  const bad = compileRack(rack, 2)
  bad[16 + 48] = 10 // test-only stimulus
  assert.equal(stage(api, one, bad), 1)
  assert.equal(api.tzdm_render(one, 1), 0)
  assert(Math.abs(volts(one)[0] - (-5 + 20 * 128 * 110 / 48000)) < 1e-10)
  assert.equal(api.tzdm_generation(one), 1)
  api.tzdm_destroy(one)
  all.slice(2).forEach(e => api.tzdm_destroy(e))
}

let compared = 0, maxVolts = 0, maxMonitor = 0
function compare(api, rack, rate, block, wave, route) {
  const events = route === 3
  const frames = events ? 4099 : rate
  const label = [rate, block, wave, route].join('/')
  const bytes = execFileSync(native, [rate, block, wave, route].map(String), { maxBuffer: 2 ** 21 })
  assert.equal(bytes.length, 16 * frames)
  const reference = new Float64Array(bytes.buffer, bytes.byteOffset, 2 * frames)
  const e = api.tzdm_create(rate)
  assert(e)
  assert.equal(stage(api, e, compileRack(rack, 1)), 0)
  if (events) {
    for (const [offset, node, param, value] of [
      [0, 0, 0, 220], [127, 1, 0, 0.01], [128, 0, 0, 200], [257, 2, 2, 0.5], [2048, 2, 1, -0.5],
    ]) assert.equal(api.tzdm_set(e, 1, offset, node, param, value), 0)
    assert.equal(api.tzdm_release(e, 1, 4097), 0)
  }
  const raw = new Float64Array(api.memory.buffer, api.tzdm_volts(e), 2048)
  const monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(e), 2048)
  let peak = 0
  for (let offset = 0; offset < frames; offset += block) {
    const count = Math.min(frames - offset, block)
    assert.equal(api.tzdm_render(e, count), 0)
    for (let i = 0; i < count; ++i) {
      const n = offset + i
      const volts = Math.abs(raw[i] - reference[2 * n])
      const audio = Math.abs(monitor[i] - reference[2 * n + 1])
      if (!(volts <= 1e-8 && audio <= 1e-8)) assert.fail(label + ' frame ' + n + ' error ' + [volts, audio])
      if (events && n >= 4096) assert.equal(monitor[i] === 0, n >= 4097)
      maxVolts = Math.max(volts, maxVolts)
      maxMonitor = Math.max(audio, maxMonitor)
      peak = Math.max(peak, Math.abs(raw[i]))
    }
  }
  assert(peak > 0.1 && peak <= 10, label)
  assert.equal(api.tzdm_generation(e), 1)
  compared += frames
  api.tzdm_destroy(e)
}

try {
  await packageBoundary()
  contracts()
  instrumented()
  const engine = join(temp, 'engine.wasm')
  build('native', native, ['traces.cpp'])
  build('wasm', engine)
  const api = wasm(engine)
  production(api)
  const cases = Array.from(studies())
  assert.equal(cases.length, 12)
  for (const { patch, expected } of cases) {
    const rack = migrateStudy(patch)
    const wave = ['sin', 'tri', 'saw', 'pul'].indexOf(expected.wave)
    for (const rate of [44100, 48000, 96000])
      for (const block of blocks) compare(api, rack, rate, block, wave, expected.route)
  }
  const both = migrateStudy(cases[0].patch)
  both.sound.cables = [
    { from: 'source.tri', to: 'tone.in' }, { from: 'motion.env', to: 'tone.fold-cv' },
    { from: 'motion.env', to: 'tone.bias-cv' },
  ]
  for (const rate of rates)
    for (const block of blocks) compare(api, both, rate, block, 1, 3)
  console.log('PASS 12 studies × 3 rates × 8 blocks and events × 5 rates × 8 blocks with tails')
  console.log('PASS native vs production Wasm, no imports, fixed memory,', compared,
    'frames, maximum difference', maxVolts, 'V and', maxMonitor, 'monitor units')
  testVoice(api, temp, rates)
  testWide(api, temp)
} finally {
  rmSync(temp, { recursive: true, force: true })
}
