// The reference for the pending inputs must equal the shipped kernels while the
// new jacks are empty, and the receiver kernels with every jack in use. Needs Zig 0.14.1. Run through pnpm test:dsp.
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { receivers } from '../contracts/receivers.mjs'
import { registry } from '../contracts/registry-v2.mjs'
import { Ar3, Mix42, Osc3, Vcf2 } from './receivers.mjs'
import { code, units } from './receiver-units.mjs'

const cwd = fileURLToPath(new URL('.', import.meta.url))
const scratch = mkdtempSync(join(tmpdir(), 'tzdm-receivers-'))
const names = ['SIN', 'TRI', 'SAW', 'PUL', 'ENV', 'LP', 'MIX4']
// Rate, TUNE and CV. The second row exposed the drift of an exact power.
const cases = [[48000, 220, 0], [48000, 440, 5.5], [48000, 440, -5.5], [44100, 110, 7 / 12],
  [96000, 440, 5.5], [48000, 55, 12], [8000, 440, 1.3], [384000, 440, 5.5]]


// Every input moves at its own rate and is unplugged for part of the run, every
// control jumps, and a few frames carry values outside the jack range.
const wave = (i, k, rate) => 7 * Math.sin(2 * Math.PI * (13 + 29 * k) * i / rate + k) + 1.5
function jackAt(i, k, rate) {
  if ((Math.floor(8 * i / rate) + k) % 5 === 0) return null
  if ((i + 97 * k) % 4801 === 0) return [NaN, Infinity, -Infinity, 1e300][k % 4]
  return wave(i, k, rate)
}
function knobAt(i, key, spec, k, rate) {
  const turn = Math.floor(6 * i / rate)
  if (spec.type === 'choice') return turn % 2
  const u = [spec.default, spec.min, spec.max][(turn + k) % 3]
  return (turn + k) % 4 === 3 ? spec.min + (spec.max - spec.min) * 0.37 : u
}

function modulated(api) {
  const size = 2048, width = 33, worst = {}
  for (const { model, slots, params, from } of receivers) {
    const old = registry.find(r => r.variant.model === model && r.model.revision === from).model.params
    const specs = Object.fromEntries(slots.params.filter(Boolean).map(id => [id, params[id]?.spec ?? old[id]]))
    worst[model] = 0
    for (const rate of [8000, 44100, 48000, 96000, 384000]) {
      const step = units[model](rate), total = Math.min(rate, 96000)
      for (let start = 0; start < total; start += size) {
        const count = Math.min(size, total - start), expected = []
        const rows = new Float64Array(api.memory.buffer, api.receiver_rows(), size * width)
        for (let i = 0; i < count; ++i) {
          const row = rows.subarray(i * width, (i + 1) * width), p = {}, v = {}
          row.fill(0)
          slots.params.forEach((id, k) => { if (id) row[k] = p[id] = knobAt(start + i, id, specs[id], k, total) })
          slots.inputs.forEach((id, k) => {
            if (!id) return
            v[id] = jackAt(start + i, k, total)
            // An unplugged jack must ignore a stale voltage.
            row[12 + k] = v[id] ?? 9
            if (v[id] !== null) row[24] += 2 ** k
          })
          expected.push(step(p, v))
        }
        assert.equal(api.receiver_trace(code[model], rate, Number(!start), count), 0)
        for (const [i, out] of expected.entries()) for (const [k, want] of out.entries()) {
          const got = rows[i * width + 25 + k], delta = Math.abs(got - want)
          if (!(delta <= 1e-8)) assert.fail([model, rate, 'frame', start + i, 'output', k, got, want].join(' '))
          worst[model] = Math.max(worst[model], delta)
        }
      }
    }
  }
  console.log('PASS receiver kernels against the reference, all inputs and controls moving, max difference in V', worst)
}

// At a step of 3.5e-8 cycles the PUL edge magnifies the last bit of the phase.
// Another order of operations than the reference was 3.2e-8 V off at frame 49.
function slowEdge(api) {
  const { slots, params, from } = receivers.find(r => r.model === 'tzdm-osc')
  const old = registry.find(r => r.variant.model === 'tzdm-osc' && r.model.revision === from).model.params
  const count = 49, width = 33, step = units['tzdm-osc'](48000), expected = []
  const rows = new Float64Array(api.memory.buffer, api.receiver_rows(), count * width)
  rows.fill(0)
  for (let i = 0; i < count; ++i) {
    const row = rows.subarray(i * width, (i + 1) * width), p = {}, v = {}
    slots.params.forEach((id, k) => {
      if (id) row[k] = p[id] = { hz: 55, pw: 0.055, 'fm-depth': 1 }[id] ?? (params[id]?.spec ?? old[id]).default
    })
    slots.inputs.forEach((id, k) => {
      if (!id) return
      v[id] = id === 'pitch' || id === 'fm' ? (i < 48 ? 0 : -10) : null
      if (v[id] !== null) { row[12 + k] = v[id]; row[24] += 2 ** k }
    })
    assert.equal(p['pwm-depth'] + p['sync-mode'], 0)
    expected.push(step(p, v))
  }
  assert.equal(api.receiver_trace(13, 48000, 1, count), 0)
  for (const [i, out] of expected.entries()) for (const [k, want] of out.entries()) {
    const delta = Math.abs(rows[i * width + 25 + k] - want)
    assert(delta <= 1e-8, ['slow PUL edge, frame', i + 1, 'output', k, delta].join(' '))
  }
  console.log('PASS OSC 3 slow PUL edge at 5.4e-5 Hz')
}

try {
  const wasm = join(scratch, 'trace.wasm')
  execFileSync(process.env.ZIG || 'zig', ['build-exe', '-target', 'wasm32-freestanding', '-O', 'ReleaseFast',
    '-fno-entry', '--export=trace', '--export=receiver_rows', '--export=receiver_trace', '--dep', 'voice', '--dep', 'engine',
    '-Mroot=receiver-trace.zig', '--dep', 'voice', '-Mengine=../engine/receivers.zig', '-Mvoice=voice.zig', '-femit-bin=' + wasm], { cwd, stdio: 'inherit' })
  const module = new WebAssembly.Module(readFileSync(wasm))
  assert.deepEqual(WebAssembly.Module.imports(module), [])
  const api = new WebAssembly.Instance(module).exports
  const worst = names.map(() => 0)
  for (const [rate, hz, cv] of cases) {
    const osc = new Osc3(rate), ar = new Ar3(rate), filter = new Vcf2(rate), mix = new Mix42(rate)
    for (let start = 0; start < rate; start += 4096) {
      const count = Math.min(4096, rate - start)
      const ptr = api.trace(rate, start, count, hz, cv)
      assert(ptr)
      const old = new Float64Array(api.memory.buffer, ptr, count * 7)
      for (let i = 0; i < count; ++i) {
        const w = osc.process({ hz }, { pitch: cv })
        const now = [w.sin, w.tri, w.saw, w.pul,
          ar.process({ rise: 0.04, fall: 0.1 }, { sig: start + i < Math.floor(rate / 4) ? 5 : 0 }),
          filter.process({}, { in: w.tri, freqCv: cv }).lp,
          mix.process({ levels: [0.5, 0, 0, 0], depths: [0.1, 0, 0, 0] }, { ins: [w.tri, null, null, null], cvs: [cv, null, null, null] })]
        now.forEach((v, k) => {
          const delta = Math.abs(v - old[i * 7 + k])
          if (!(delta <= 1e-8)) assert.fail([names[k], rate, hz, cv, start + i, delta].join(' '))
          worst[k] = Math.max(worst[k], delta)
        })
      }
    }
  }
  console.log('PASS reference and shipped kernels, one second in', cases.length, 'cases, max difference in V',
    Object.fromEntries(names.map((id, k) => [id, worst[k]])))
  slowEdge(api)
  modulated(api)
} finally {
  rmSync(scratch, { recursive: true, force: true })
}
