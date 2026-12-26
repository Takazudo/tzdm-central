import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { voiceLesson } from '../contracts/voice-lesson.mjs'
import { registry } from '../contracts/registry-v2.mjs'

const cwd = fileURLToPath(new URL('.', import.meta.url))
const scratch = mkdtempSync(join(tmpdir(), 'tzdm-voice-'))
const zig = process.env.ZIG || 'zig'
const blocks = [1, 16, 64, 128, 192, 257, 512, 2048, 4099]
const columns = 8

function build() {
  const run = (exe, ...args) => execFileSync(exe, args, { cwd, stdio: 'inherit' })
  run(zig, 'test', 'laws.zig')
  const flags = ['-O2', '-std=c++17', '-ffp-contract=off', '-Wall', '-Wextra', '-Werror']
  const obj = join(scratch, 'trace.o')
  const native = join(scratch, 'native')
  const wasm = join(scratch, 'trace.wasm')
  run(zig, 'build-obj', 'trace.zig', '-O', 'ReleaseFast', '-fPIC', '-femit-bin=' + obj)
  run(process.env.CXX || 'c++', ...flags, 'trace.cpp', obj, '-o', native)
  const target = ['-target', 'wasm32-freestanding']
  run(zig, 'build-obj', 'trace.zig', '-O', 'ReleaseFast', ...target, '-femit-bin=' + obj)
  run(zig, 'c++', ...target, ...flags, '-nostdlib', '-ffreestanding', '-Wl,--no-entry',
    '-Wl,--export=trace', '-Wl,--export-memory', 'trace.cpp', obj, '-o', wasm)
  const module = new WebAssembly.Module(readFileSync(wasm))
  assert.deepEqual(WebAssembly.Module.imports(module), [])
  return { native, api: new WebAssembly.Instance(module).exports }
}

function checkContract() {
  const { modules, cables, monitor } = voiceLesson.patch.sound
  assert.deepEqual(modules.map(m => registry.find(e => e.variant.model === m.model &&
    e.model.revision === m.revision && e.model.dspRevision === m.dspRevision).code), [4, 5, 6, 3, 7, 8])
  assert.deepEqual(modules.map(m => m.params), [
    { hz: 220 }, { rise: 0.04, fall: 0.1 }, {}, { fold: 0.45, depth: 0.38, bias: 0, level: 0.68 },
    { freq: 0.35, res: 0.3, depth: 0.3 }, { level1: 0, depth: 0.625, master: 1 },
  ])
  assert.deepEqual(cables.map(c => c.from + ' ' + c.to), [
    '@test.pitch source.pitch', '@test.gate motion.sig', 'motion.env split.a-in',
    'split.a-out-1 filter.freq-cv', 'split.a-out-2 mix.cv1', 'source.tri tone.in',
    'tone.out filter.in', 'filter.lp mix.in1',
  ])
  assert.equal(monitor, 'mix.out')
}

function measure(data, rate, fall) {
  const on = rate * 0.12 + 1
  const off = rate / 4 + 1
  let peak = 0, tailLP = 0, tailTri = 0, foldPeak = 0
  let phase = 0
  const pitches = [-1, 0, 1, 7 / 12, 12, -12]
  for (let i = 0, n = 0; i < data.length; i += columns, n++) {
    const [tri, env, copy, tone, lp, raw, monitor, probe] = data.subarray(i, i + columns)
    assert(Math.abs(probe - 5 * (1 - 4 * Math.abs(phase - 0.5))) < 1e-8)
    phase += Math.min(220 * 2 ** pitches[Math.floor(n / 127) % pitches.length], 0.45 * rate) / rate
    if (phase >= 1) phase -= 1
    const expected = 8 * Math.max(0, Math.min(1, (n - on) / (rate * 0.04), 1 - (n - off) / (rate * fall)))
    assert(Math.abs(env - expected) < 1e-8)
    assert(copy === (n ? data[i - columns + 1] : 0))
    assert(Math.abs(raw - (n ? data[i - columns + 4] * data[i - columns + 2] / 8 : 0)) < 1e-10)
    assert(monitor === Math.max(-0.25, Math.min(0.25, raw * 0.04)))
    if (n >= off + rate * fall + 2) assert(raw === 0)
    if (n >= rate * 0.2 && n < rate * 0.245) {
      assert(raw === data[i - columns + 4])
      peak = Math.max(peak, Math.abs(raw))
      foldPeak = Math.max(foldPeak, Math.abs(tone))
    }
    if (n < rate * 0.117 || n >= rate * 0.37) {
      assert(Math.abs(raw) <= 0.001 && Math.abs(monitor) <= 0.00004)
      if (n >= rate * 0.37) {
        tailLP = Math.max(tailLP, Math.abs(lp))
        tailTri = Math.max(tailTri, Math.abs(tri))
      }
    }
  }
  assert(peak >= 0.05 && tailLP > 0.01 && tailTri > 4)
  // Match the 220 Hz cycle windows and midpoint selection in signals/patches.py.
  const before = [], top = [], after = []
  for (let cycle = 0; cycle < 66; cycle++) {
    const middle = 0.1 + (cycle + 0.5) / 220
    const begin = Math.ceil(rate * (22 + cycle) / 220)
    const end = Math.ceil(rate * (23 + cycle) / 220)
    function amplitude(column) {
      let min = Infinity, max = -Infinity
      for (let n = begin; n < end; n++) {
        const v = data[n * columns + column]
        min = Math.min(min, v)
        max = Math.max(max, v)
      }
      return (max - min) / 2
    }
    if (middle < 0.117) before.push([amplitude(4), amplitude(5)])
    if (middle > 0.2 && middle < 0.245) top.push(amplitude(4))
    if (middle > 0.37) after.push(amplitude(5))
  }
  const mean = xs => xs.reduce((a, b) => a + b, 0) / xs.length
  const rest = mean(before.map(x => x[0]))
  assert(rest > 0.001)
  const opening = mean(top) / rest
  const floors = [Math.max(...before.map(x => x[1])), Math.max(...after)]
  assert(floors.every(v => v <= 0.001))
  console.log({ rate, fall, peak, foldPeak, tailLP, opening, floors })
}

function compare({ native, api }) {
  let error = 0, frames = 0
  for (const rate of [24000, 36000, 44100, 48000, 96000, 8000, 384000]) {
    for (const fall of [0.1, 0.08]) {
      const count = rate * 0.4
      const size = count * columns * 8
      const bytes = execFileSync(native, [String(rate), String(fall)], { maxBuffer: size * blocks.length })
      assert.equal(bytes.length, size * blocks.length)
      const ref = new Float64Array(bytes.buffer, bytes.byteOffset, count * columns)
      measure(ref, rate, fall)
      for (const [index, block] of [...blocks, 0].entries()) {
        if (block) assert(bytes.subarray(0, size).equals(bytes.subarray(index * size, (index + 1) * size)))
        let iteration = 0
        for (let start = 0; start < count;) {
          const n = Math.min(block || blocks[iteration++ % blocks.length], count - start)
          if (!block) api.trace(rate, 0, 0, fall)
          const ptr = api.trace(rate, start, n, fall)
          assert(ptr)
          const actual = new Float64Array(api.memory.buffer, ptr, n * columns)
          for (let i = 0; i < actual.length; i++) {
            const delta = Math.abs(actual[i] - ref[start * columns + i])
            if (!(delta <= 1e-8 && Math.abs(actual[i]) <= 12)) assert.fail([rate, fall, start, i, delta].join(' '))
            error = Math.max(error, delta)
          }
          start += n
          frames += n
        }
      }
    }
  }
  console.log('PASS native/Wasm voice', frames, 'frames, max difference', error, 'V')
}

try {
  checkContract()
  compare(build())
} finally {
  rmSync(scratch, { recursive: true, force: true })
}
