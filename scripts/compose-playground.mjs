import assert from 'node:assert/strict'
import { hash } from 'node:crypto'
import { lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { inventory } from '../apps/playground/build.mjs'

const sound = ['engine.wasm', 'wide.wasm', 'worklet.js']
const audio = sound.map(name => 'playground-audio/' + name)
const panels = ['ar', 'b-mult', 'fold', 'mix4', 'osc', 'vcf']
const files = ['playground/index.html', 'playground/app.js', 'playground/style.css',
  ...panels.map(id => 'playground/panels/tzdm-' + id + '-3u.svg')].sort()

function directory(path) {
  assert(lstatSync(path).isDirectory(), path)
}

function read(path) {
  assert(lstatSync(path).isFile(), path)
  return readFileSync(path)
}

function checkedInputs(app, docs) {
  // inventory also checks the current bundle, panel pins and worklet source.
  const hashes = inventory(app)
  assert.deepEqual(Object.keys(hashes).sort(), [...audio, ...files].sort())
  directory(docs)
  read(join(docs, 'index.html'))
  const shared = join(docs, 'playground-audio')
  directory(shared)
  assert.deepEqual(readdirSync(shared).sort(), sound)
  for (const name of audio) {
    const bytes = read(join(docs, name))
    assert.equal(hash('sha256', bytes), hashes[name], name)
    assert(bytes.equals(read(join(app, name))), name)
  }
  assert(!lstatSync(join(docs, 'playground.html'), { throwIfNoEntry: false }), 'Conflicting playground.html')
  return hashes
}

function checkFiles(root, hashes) {
  const dir = join(root, 'playground')
  directory(dir)
  directory(join(dir, 'panels'))
  const entries = [
    ...readdirSync(dir).map(path => 'playground/' + path),
    ...readdirSync(join(dir, 'panels')).map(path => 'playground/panels/' + path),
  ]
  assert.deepEqual(entries.sort(), [...files, 'playground/panels'].sort())
  for (const name of files) assert.equal(hash('sha256', read(join(root, name))), hashes[name], name)
}

export function checkComposed(app, docs) {
  const hashes = checkedInputs(app, docs)
  checkFiles(docs, hashes)
  return hashes
}

export function compose(app, docs) {
  const hashes = checkedInputs(app, docs)
  const target = join(docs, 'playground')
  assert(!lstatSync(target, { throwIfNoEntry: false }), 'Conflicting playground path')
  // Keep staging outside the served root. A failed copy never exposes a partial rack.
  const stage = mkdtempSync(join(dirname(docs), '.playground-'))
  try {
    mkdirSync(join(stage, 'playground/panels'), { recursive: true })
    for (const name of files) writeFileSync(join(stage, name), read(join(app, name)), { flag: 'wx' })
    checkFiles(stage, hashes)
    renameSync(join(stage, 'playground'), target)
    return hashes
  } finally {
    rmSync(stage, { recursive: true, force: true })
  }
}

if (import.meta.main) console.log(compose('apps/playground/dist', 'doc/dist'))
