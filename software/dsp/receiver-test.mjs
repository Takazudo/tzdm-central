// The reference for the pending inputs must equal the shipped kernels while the
// new jacks are empty. Needs Zig 0.14.1. Run through pnpm test:dsp.
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { Ar3, Mix42, Osc3, Vcf2 } from './receivers.mjs'

const cwd = fileURLToPath(new URL('.', import.meta.url))
const scratch = mkdtempSync(join(tmpdir(), 'tzdm-receivers-'))
const names = ['SIN', 'TRI', 'SAW', 'PUL', 'ENV', 'LP', 'MIX4']
// Rate, TUNE and CV. The second row exposed the drift of an exact power.
const cases = [[48000, 220, 0], [48000, 440, 5.5], [48000, 440, -5.5], [44100, 110, 7 / 12],
  [96000, 440, 5.5], [48000, 55, 12], [8000, 440, 1.3], [384000, 440, 5.5]]

try {
  const wasm = join(scratch, 'trace.wasm')
  execFileSync(process.env.ZIG || 'zig', ['build-exe', 'receiver-trace.zig', '-target', 'wasm32-freestanding',
    '-O', 'ReleaseFast', '-fno-entry', '--export=trace', '-femit-bin=' + wasm], { cwd, stdio: 'inherit' })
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
} finally {
  rmSync(scratch, { recursive: true, force: true })
}
