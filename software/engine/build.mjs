import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const cwd = fileURLToPath(new URL('.', import.meta.url))
const flags = ['-std=c++17', '-O2', '-ffp-contract=off', '-fno-exceptions', '-fno-rtti',
  '-Wall', '-Wextra', '-Werror', '-pedantic', 'engine.cpp']
const api = ['create', 'destroy', 'plan_bytes', 'plan_buffer', 'connect', 'validate', 'stage', 'generation',
  'set', 'release', 'panic', 'resume', 'render', 'volts', 'monitor'].map(name => 'tzdm_' + name)

export function build(target, output, extra = [], exports = api) {
  const args = [...flags, ...extra, '-o', resolve(output)]
  const zig = process.env.ZIG
  let compiler = process.env.CXX || 'c++'
  if (target === 'wasm') {
    compiler = zig || process.env.WASM_CXX || 'clang++'
    args.unshift(...(zig ? ['c++', '-target', 'wasm32-freestanding'] : ['--target=wasm32']))
    args.push('-ffreestanding', '-nostdlib', '-mbulk-memory', '-Wl,-z,stack-size=131072', '-Wl,--no-entry', '-Wl,--strip-all',
      '-Wl,--initial-memory=1048576', '-Wl,--max-memory=1048576', '-Wl,--export-memory',
      ...exports.map(name => '-Wl,--export=' + name))
  } else if (target !== 'native') throw new Error('Expected native or wasm')
  const version = target === 'wasm' && zig ? ['c++', '--version'] : ['--version']
  console.log(execFileSync(compiler, version, { encoding: 'utf8' }).split('\n')[0])
  execFileSync(compiler, args, { cwd, stdio: 'inherit' })
  const bytes = readFileSync(output)
  console.log(target, bytes.length, 'bytes, SHA-256', createHash('sha256').update(bytes).digest('hex'))
}

if (import.meta.main) {
  const [, , target, path] = process.argv
  if (!path) throw new Error('Usage: node software/engine/build.mjs native|wasm OUTPUT')
  build(target, path, target === 'native' ? ['-c'] : [])
}
