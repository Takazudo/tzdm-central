import assert from 'node:assert/strict'
import { execFileSync, spawnSync } from 'node:child_process'
import { lstatSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'
import * as api from '@tzdm/contracts/rack-v4'

test('strict external NodeNext consumer resolves the public rack-v4 API', t => {
  // Use the workspace compiler but resolve only the installed public subpath.
  const docs = createRequire(new URL('../../../doc/package.json', import.meta.url))
  const ts = docs.resolve('typescript/package.json')
  const compiler = join(dirname(ts), docs(ts).bin.tsc)
  const cwd = mkdtempSync(join(tmpdir(), 'tzdm-v4-types-'))
  t.after(() => rmSync(cwd, { recursive: true, force: true }))
  const source = fileURLToPath(new URL('../', import.meta.url))
  writeFileSync(join(cwd, 'package.json'), '{"private":true}')
  execFileSync('npm', ['install', '--offline', '--install-links', '--ignore-scripts',
    '--no-package-lock', '--no-fund', '--no-audit', '--no-update-notifier', '--cache', join(cwd, 'cache'),
    source], { cwd, stdio: 'pipe' })
  const installed = join(cwd, 'node_modules', '@tzdm', 'contracts')
  assert(lstatSync(installed).isDirectory())
  for (const file of ['rack-v4.mjs', 'rack-v4.d.mts', 'v4/types.d.mts']) {
    assert.deepEqual(readFileSync(join(installed, file)), readFileSync(join(source, file)))
  }
  const runtime = execFileSync(process.execPath, ['--input-type=module', '--eval', `
    import * as api from '@tzdm/contracts/rack-v4'
    import { openPatch } from '@tzdm/contracts/rack-v3'
    if (api.openPatch !== openPatch) throw new Error('Legacy reader changed')
    api.createCodec(api.descriptors)
    console.log(JSON.stringify(Object.keys(api)))
  `], { cwd, encoding: 'utf8' })
  assert.deepEqual(JSON.parse(runtime), Object.keys(api))
  writeFileSync(join(cwd, 'import.mts'), `
    import * as api from '@tzdm/contracts/rack-v4'
    import { createCodec, type Codec, type Document, type Diagnostic, type Rack, type RackV3 }
      from '@tzdm/contracts/rack-v4'

    // Require parity in both directions with the actual JS exports.
    const keys: Record<keyof typeof api, true> = ${JSON.stringify(Object.fromEntries(Object.keys(api).map(k => [k, true])))}
    type Concrete<T> = 0 extends (1 & T) ? never : T
    const checked: { [K in keyof typeof api]: Concrete<typeof api[K]> } = api
    const codec: Codec = createCodec(checked.descriptors)
    const issue: Diagnostic = new api.PatchError('TUPLE', '/sound/modules/0')
    const message: string = api.diagnostics[issue.code]
    const max: 262144 = api.limits.bytes
    const first: 'tzdm.playground.v4' = api.guestKeys[0]
    const doc: Document = codec.decode('{}')
    const saved: Uint8Array = codec.encode(doc)
    const opened = api.openPatch(saved)
    if (opened.mode === 'physical') {
      const old: RackV3 = opened.rack
      // @ts-expect-error openPatch returns a frozen v3 projection, never v4.
      codec.encode(old)
    }
    const migrated = createCodec().dryRun(saved)
    if (migrated.mode === 'physical') {
      const current: Rack = migrated.rack
      const preset = codec.extract(current, 'pair')
      // @ts-expect-error a preset cannot replace a rack.
      codec.moveGroup(preset, 'pair', { rows: 0, hp: 0, x: 0, y: 0 })
    }
    // @ts-expect-error reject an implicitly any factory.
    createCodec('invalid')
  `)
  const result = spawnSync(process.execPath, [compiler, '--strict', '--module', 'nodenext', '--noEmit', 'import.mts'],
    { cwd, encoding: 'utf8' })
  if (result.error) throw result.error
  assert.equal(result.status, 0, result.stdout + result.stderr)
})
