import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdirSync, mkdtempSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'
import * as api from '@tzdm/contracts/rack-v4'

test('strict external NodeNext consumer resolves the public rack-v4 API', t => {
  // Use the compiler already pinned in the docs workspace. The consumer has
  // only the package link, no path mappings, JS inference or ambient declarations.
  const docs = createRequire(new URL('../../../doc/package.json', import.meta.url))
  const ts = docs.resolve('typescript/package.json')
  const compiler = join(dirname(ts), docs(ts).bin.tsc)
  const cwd = mkdtempSync(join(tmpdir(), 'tzdm-v4-types-'))
  t.after(() => rmSync(cwd, { recursive: true, force: true }))
  const scope = join(cwd, 'node_modules', '@tzdm')
  mkdirSync(scope, { recursive: true })
  symlinkSync(fileURLToPath(new URL('../', import.meta.url)), join(scope, 'contracts'), 'junction')
  writeFileSync(join(cwd, 'import.mts'), `
    import * as api from '@tzdm/contracts/rack-v4'
    import { createCodec, type Codec, type Document, type Diagnostic, type Rack, type RackV3 }
      from '@tzdm/contracts/rack-v4'

    // Require parity in both directions with the actual JS exports.
    const keys: Record<keyof typeof api, true> = ${JSON.stringify(Object.fromEntries(Object.keys(api).map(k => [k, true])))}
    const codec: Codec = createCodec(api.descriptors)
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
