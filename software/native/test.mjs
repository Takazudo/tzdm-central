import { execFileSync } from 'node:child_process'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { isAbsolute, join } from 'node:path'
import { build } from '../engine/build.mjs'
import { generate } from './generate.mjs'
import { testHost } from './test/host.mjs'
import { testCodec } from './test/codec.mjs'

if (!isAbsolute(process.env.ZIG ?? '')) throw new Error('Set ZIG to the verified 0.14.1 executable')
const dir = mkdtempSync(join(tmpdir(), 'tzdm-native-'))
const cwd = new URL('.', import.meta.url)
const engine = join(dir, 'engine.o')
const sanitize = process.argv.includes('--sanitize')
const instrumentation = sanitize
  ? ['-fsanitize=address,undefined', '-fno-omit-frame-pointer', '-fno-sanitize-recover=all']
  : []
const flags = ['-std=c++17', '-O2', '-Wall', '-Wextra', '-Werror', '-pedantic',
  '-ffp-contract=off', '-I', dir, ...instrumentation]
function compile(args) {
  execFileSync(process.env.CXX || 'c++', [...flags, ...args], { cwd, stdio: 'inherit' })
}
function client(name, sources) {
  const bin = join(dir, name)
  compile([...sources, engine, '-o', bin])
  return bin
}
try {
  generate(dir)
  if (sanitize) console.log('ASan + UBSan with the system allocator')
  build('native', engine, ['-c', ...instrumentation])
  const shared = ['json', 'codec'].map(name => {
    const obj = join(dir, name + '.o')
    compile(['-c', name + '.cpp', '-o', obj])
    return obj
  })
  const boundary = join(dir, 'boundary.o')
  execFileSync(process.env.CC || 'cc', ['-std=c11', '-Wall', '-Wextra', '-Werror', '-pedantic',
    ...instrumentation, '-c', 'test/boundary.c', '-o', boundary], { cwd, stdio: 'inherit' })
  const guard = sanitize ? [] : ['-DTZDM_GUARD_ALLOCATIONS']
  testHost(dir, client('host', [...guard, ...shared, boundary, 'host.cpp', 'test/host.cpp']))
  testCodec(client('codec', [...shared, 'test/codec.cpp']))
} finally {
  rmSync(dir, { recursive: true, force: true })
}
