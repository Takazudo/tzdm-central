import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { copyFileSync, mkdirSync, readFileSync, realpathSync, writeFileSync } from 'node:fs'
import { basename, dirname, isAbsolute, join, resolve, sep } from 'node:path'
import { artwork, sha } from './art.mjs'

const [, , archive, out] = process.argv
assert(archive && out && isAbsolute(archive) && isAbsolute(out),
  'Pass the absolute SDK zip path and a new absolute output directory outside the checkout')
assert.equal(process.platform + '-' + process.arch, 'linux-x64')
const root = resolve(import.meta.dirname, '../../..')
const target = join(realpathSync(dirname(out)), basename(out))
assert(target !== root && !target.startsWith(root + sep), 'Keep SDK and binaries outside this checkout')
const sdkZip = readFileSync(archive)
assert.equal(sdkZip.length, 9325383)
assert.equal(sha(sdkZip), '420da2452def7b195f98e3a0650c35f1e0f058a98a71840b4347d3d203618532')
const files = artwork()
mkdirSync(target, { mode: 0o700 })
const sdk = join(target, 'Rack-SDK')
const plugin = join(target, 'tzdm')
mkdirSync(join(plugin, 'res'), { recursive: true })
for (const [name, data] of Object.entries(files)) writeFileSync(join(plugin, 'res', name), data)
copyFileSync(join(import.meta.dirname, 'plugin.json'), join(plugin, 'plugin.json'))

// Extract only the verified bytes. No SDK download, packaging or installation.
execFileSync('python3', ['-c',
  'import sys, io, zipfile; zipfile.ZipFile(io.BytesIO(sys.stdin.buffer.read())).extractall()'],
  { cwd: target, input: sdkZip })
const cxx = process.env.CXX || 'g++'
const flags = ['-std=c++17', '-O2', '-march=nehalem', '-fno-fast-math', '-ffp-contract=off',
  '-ffile-prefix-map=' + sdk + '=Rack-SDK', '-Wall', '-Wextra',
  '-isystem', join(sdk, 'include'), '-isystem', join(sdk, 'dep/include')]
const link = ['-L' + sdk, '-lRack']
const run = (exe, args) => execFileSync(exe, args, { cwd: import.meta.dirname, stdio: 'inherit' })
run(cxx, ['--version'])
const so = join(plugin, 'plugin.so')
run(cxx, [...flags, '-fPIC', '-fno-gnu-unique', '-shared', 'plugin.cpp', ...link,
  '-static-libstdc++', '-static-libgcc', '-Wl,-z,defs,-rpath=/tmp/Rack2', '-o', so])
for (const file of [so, join(plugin, 'plugin.json'), join(plugin, 'res/fold.svg')]) {
  const data = readFileSync(file)
  console.log(file, data.length, sha(data))
}
run('file', [so])
run('readelf', ['-d', so])
const harness = join(target, 'probe')
run(cxx, [...flags, 'probe.cpp', ...link, '-ldl', '-Wl,-rpath,$ORIGIN/Rack-SDK', '-o', harness])
run(harness, [plugin, join(target, 'widgets.tsv')])
