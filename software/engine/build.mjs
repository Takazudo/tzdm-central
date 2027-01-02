import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { tmpdir } from 'node:os'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const cwd = fileURLToPath(new URL('.', import.meta.url))
const flags = ['-std=c++17', '-O2', '-ffp-contract=off', '-fno-exceptions', '-fno-rtti',
  '-Wall', '-Wextra', '-Werror', '-pedantic', 'engine.cpp']
const api = ['create', 'destroy', 'plan_bytes', 'plan_buffer', 'connect', 'validate', 'stage', 'generation',
  'preview', 'cancel_preview', 'select_probes', 'probe_buffer', 'probe_results',
  'validate_physical', 'connect_physical', 'stage_physical_remap', 'stage_physical_reset',
  'stage_reset', 'stage_remap', 'note_on', 'note_off', 'cc1', 'set', 'release', 'panic', 'resume', 'render', 'volts', 'monitor'].map(name => 'tzdm_' + name)

// Adds the receiver revisions to a wide build. Never part of the default engine.
export const receivers = '-DTZDM_WIDE_RECEIVERS'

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
  if (zig) {
    const version = execFileSync(zig, ['version'], { encoding: 'utf8' }).trim()
    if (version !== '0.14.1') throw new Error('Expected Zig 0.14.1, got ' + version)
    const temp = mkdtempSync(resolve(tmpdir(), 'tzdm-bridge-'))
    try {
      const obj = resolve(temp, 'bridge.o')
      const platform = target === 'wasm' ? ['-target', 'wasm32-freestanding'] : ['-fPIC']
      execFileSync(zig, ['build-obj', '-O', 'ReleaseFast', ...platform, '--dep', 'voice',
        '-Mroot=' + (extra.includes(receivers) ? 'receivers.zig' : 'bridge.zig'), '-Mvoice=../dsp/voice.zig', '-femit-bin=' + obj], { cwd, stdio: 'inherit' })
      // A native object must include the kernels, even without a final executable.
      if (target === 'native' && args.includes('-c')) args.splice(args.indexOf('-c'), 1, '-r', '-nostdlib')
      execFileSync(compiler, [...args, '-DTZDM_VOICE', obj], { cwd, stdio: 'inherit' })
    } finally {
      rmSync(temp, { recursive: true, force: true })
    }
  } else {
    console.log('R01 only. Set ZIG to Zig 0.14.1 for ABI 2 and the R02 kernels.')
    execFileSync(compiler, args, { cwd, stdio: 'inherit' })
  }
  const bytes = readFileSync(output)
  console.log(target, bytes.length, 'bytes, SHA-256', createHash('sha256').update(bytes).digest('hex'))
}

// ABI 3. The public site and the default engine never use it.
const wide = ['create', 'destroy', 'generation', 'wide_bytes', 'wide_buffer', 'validate_wide',
  'stage_wide_reset', 'stage_wide_remap', 'preview', 'cancel_preview', 'select_probes',
  'probe_buffer', 'probe_results', 'note_on', 'note_off', 'cc1', 'set', 'release', 'panic',
  'resume', 'render', 'volts', 'monitor'].map(name => 'tzdm_' + name)

export function buildWide(target, output, fixtures = false, extra = []) {
  if (!process.env.ZIG) throw new Error('Wide plans require Zig 0.14.1')
  build(target, output, ['-DTZDM_WIDE', ...(fixtures ? ['-DTZDM_WIDE_FIXTURES'] : []), ...extra], wide)
}

if (import.meta.main) {
  const [, , target, path] = process.argv
  if (!path) throw new Error('Usage: node software/engine/build.mjs native|wasm OUTPUT')
  build(target, path, target === 'native' ? ['-c'] : [])
}
