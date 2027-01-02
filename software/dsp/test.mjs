import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { models } from '../contracts/models.mjs'

const cwd = fileURLToPath(new URL('.', import.meta.url))
const scratch = mkdtempSync(join(tmpdir(), 'tzdm-dsp-'))

// Compile the public model limits and defaults into assertions on both targets.
function contractChecks() {
  const checks = ['#include "processors.hpp"', 'using namespace tzdm::dsp;']
  for (const [model, type] of Object.entries({ 'tzdm-osc': 'Osc', 'tzdm-ar': 'Ar', 'tzdm-fold': 'Fold' })) {
    const { revision, dspRevision, params } = models[model]
    assert.deepEqual([revision, dspRevision], [1, 1])
    for (const [name, param] of Object.entries(params)) {
      const member = type + '::' + name
      checks.push('static_assert(' + member + '.min == ' + param.min + ' && ' +
        member + '.max == ' + param.max + ' && ' +
        type + '::Controls{}.' + name + ' == ' + param.default + ');')
    }
  }
  assert.deepEqual(models['tzdm-osc'].fixed, { pulseDuty: 0.5 })
  assert.deepEqual(models['tzdm-ar'].fixed, { mode: 'loop', shape: 'linear' })
  for (const id of ['fold-cv', 'bias-cv'])
    assert.equal(models['tzdm-fold'].ports[id].response.voltsPerUnit, 5)
  const path = join(scratch, 'contract.hpp')
  writeFileSync(path, checks.join('\n') + '\n')
  return path
}

function build() {
  const native = join(scratch, 'native')
  const wasm = join(scratch, 'checks.wasm')
  const flags = ['-std=c++17', '-O2', '-ffp-contract=off', '-fno-rtti', '-fno-exceptions',
    '-Wall', '-Wextra', '-Werror', '-pedantic', '-I.', '-include', contractChecks(), 'test.cpp']
  function compile(command, args, version = ['--version']) {
    console.log(execFileSync(command, version, { encoding: 'utf8' }).split('\n')[0])
    execFileSync(command, args, { cwd, stdio: 'inherit' })
  }
  compile(process.env.CXX || 'c++', [...flags, '-o', native])
  const zig = process.env.ZIG
  const target = zig ? ['c++', '-target', 'wasm32-freestanding'] : ['--target=wasm32']
  compile(zig || process.env.WASM_CXX || 'clang++', [
    ...target, ...flags, '-ffreestanding', '-nostdlib', '-Wl,--no-entry', '-Wl,--strip-all',
    '-Wl,--export-memory', '-Wl,--export=checks', '-Wl,--export=isolation',
    '-Wl,--export=samples', '-Wl,--export=sampleCount', '-o', wasm,
  ], zig ? ['c++', '--version'] : undefined)
  return { native, wasm }
}

function compare({ native, wasm }) {
  const bytes = execFileSync(native, [], { maxBuffer: 4 * 1024 * 1024 })
  const reference = new Float64Array(bytes.buffer, bytes.byteOffset, bytes.length / 8)
  const module = new WebAssembly.Module(readFileSync(wasm))
  assert.deepEqual(WebAssembly.Module.imports(module), [])
  const api = new WebAssembly.Instance(module).exports
  const line = api.checks()
  assert.equal(line, 0, 'Wasm check failed at test.cpp:' + line)
  const rates = [24000, 36000, 44100, 48000, 96000]
  const count = api.sampleCount()
  assert.equal(count, 2 * 4096 * 6)
  assert.equal(reference.length, rates.length * count)
  let maxError = 0
  for (const [index, rate] of rates.entries()) {
    assert.equal(api.isolation(rate), 0, 'Wasm isolation at ' + rate + ' Hz')
    const values = new Float64Array(api.memory.buffer, api.samples(), count)
    for (let i = 0; i < count; ++i) {
      const error = Math.abs(reference[index * count + i] - values[i])
      if (!(error <= 1e-8)) assert.fail(rate + ' Hz, value ' + i + ', error ' + error + ' V')
      maxError = Math.max(maxError, error)
    }
    for (let n = 0; n < 600; ++n) {
      const expected = -5 * Math.cos(2 * Math.PI * n * 220 / rate)
      assert(Math.abs(values[6 * n] - expected) <= 1e-8, '220 Hz SIN at sample ' + n)
    }
  }
  console.log('PASS native and fresh Wasm, no imports, ' + reference.length +
    ' voltage samples across ' + rates.join('/') + ' Hz, maximum difference ' + maxError + ' V')
}

try {
  compare(build())
} finally {
  rmSync(scratch, { recursive: true, force: true })
}

// Keep the existing Clang-only R01 gate usable on runners without Zig.
if (process.env.ZIG) {
  await import('./voice-test.mjs')
  await import('./receiver-test.mjs')
} else console.log('SKIP R02 Zig kernels: set ZIG to Zig 0.14.1 or run node software/dsp/voice-test.mjs')
