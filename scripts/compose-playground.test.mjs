import assert from 'node:assert/strict'
import { test } from 'node:test'
import { cpSync, lstatSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { emitStatic, inventory } from '../apps/playground/build.mjs'
import { compose, checkComposed } from './compose-playground.mjs'

// Exercise file boundaries without recompiling either engine. Only these
// disposable unit fixtures use empty Wasm modules. CI scans the real files.
function fixture(t) {
  const root = mkdtempSync(join(tmpdir(), 'tzdm-compose-'))
  t.after(() => rmSync(root, { recursive: true }))
  const app = join(root, 'app'), docs = join(root, 'docs')
  emitStatic(app)
  mkdirSync(join(app, 'playground-audio'))
  for (const name of ['engine', 'wide'])
    writeFileSync(join(app, 'playground-audio', name + '.wasm'), Buffer.from('0061736d01000000', 'hex'))
  cpSync('software/web/worklet.mjs', join(app, 'playground-audio/worklet.js'))
  mkdirSync(docs)
  writeFileSync(join(docs, 'index.html'), 'Existing docs')
  cpSync(join(app, 'playground-audio'), join(docs, 'playground-audio'), { recursive: true })
  return { app, docs }
}

test('nine verified additions, identical audio retained in place, no overwrite', t => {
  const { app, docs } = fixture(t)
  const audio = ['worklet.js', 'engine.wasm', 'wide.wasm'].map(name => join(docs, 'playground-audio', name))
  const ids = () => audio.map(name => lstatSync(name).ino)
  const before = ids()
  const expected = inventory(app)
  assert.deepEqual(compose(app, docs), expected)
  assert.deepEqual(ids(), before)
  assert.deepEqual(checkComposed(app, docs), expected)
  assert.equal(readFileSync(join(docs, 'index.html'), 'utf8'), 'Existing docs')
  assert.throws(() => compose(app, docs), /Conflicting/)
  writeFileSync(join(docs, 'playground/stale.js'), '')
  assert.throws(() => checkComposed(app, docs))
})

for (const [reason, path, change] of [
  ['unknown file', 'app/playground/debug.map', 'extra'],
  ['stale directory', 'app/playground/previous', 'directory'],
  ['stale bundle', 'app/playground/app.js', 'different'],
  ['panel digest', 'app/playground/panels/tzdm-fold-3u.svg', 'different'],
  ['missing panel', 'app/playground/panels/tzdm-osc-3u.svg', 'missing'],
  ['linked file', 'app/playground/index.html', 'link'],
  ['linked panel directory', 'app/playground/panels', 'link'],
  ['linked audio directory', 'docs/playground-audio', 'link'],
  ['linked engine', 'docs/playground-audio/engine.wasm', 'link'],
  ['stale audio', 'docs/playground-audio/extra.js', 'extra'],
  ['missing audio', 'docs/playground-audio/worklet.js', 'missing'],
  ['different worklet', 'docs/playground-audio/worklet.js', 'different'],
  ['different engine', 'docs/playground-audio/engine.wasm', 'different'],
  ['missing rack engine', 'docs/playground-audio/wide.wasm', 'missing'],
  ['different rack engine', 'docs/playground-audio/wide.wasm', 'different'],
  ['HTML collision', 'docs/playground.html', 'extra'],
  ['directory collision', 'docs/playground', 'directory'],
  ['dangling collision', 'docs/playground', 'dangling'],
]) test('reject ' + reason + ' before exposing any file', t => {
  const { app, docs } = fixture(t)
  const name = join(docs, '..', path)
  const original = join(dirname(docs), 'original')
  if (change === 'link') cpSync(name, original, { recursive: true })
  if (change === 'link' || change === 'missing') rmSync(name, { recursive: true })
  if (change === 'link' || change === 'dangling') symlinkSync(original, name)
  else if (change === 'directory') mkdirSync(name)
  else if (change !== 'missing') writeFileSync(name, change)
  const before = readdirSync(docs, { recursive: true }).sort()
  assert.throws(() => compose(app, docs))
  assert.deepEqual(readdirSync(docs, { recursive: true }).sort(), before)
})
