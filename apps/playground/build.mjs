import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { descriptorFor, migrateStudy } from '@tzdm/contracts/rack-v2'
import { compileRack } from '@tzdm/engine/compile-v2'
import { buildAudio } from '@tzdm/web-audio/build'

const digest = bytes => createHash('sha256').update(bytes).digest('hex')
const panels = new Map()
const lessons = [lesson, voiceLesson].map(({ title, patch }, index) => {
  const rack = index === 0 ? migrateStudy(patch) : patch
  assert.equal(compileRack(rack, 1).byteLength, 3088)
  const faces = rack.sound.modules.map(({ model, revision }) => descriptorFor(model, revision).variant)
  for (const { id, panel } of faces) {
    assert.match(id, /^tzdm-[a-z0-9-]+-3u$/)
    assert.equal(panel.asset, '/panels/' + id + '.svg')
    panels.set('playground' + panel.asset, panel.sha256)
  }
  const hp = faces.reduce((sum, face) => sum + face.hp, 0)
  assert.match(title, /^[a-zA-Z ,]+$/)
  return `<li>${title} · ${hp} HP · ${rack.sound.cables.length} cables</li>`
})

// A static build receipt until W owns the interactive shell. No automatic asset loads.
const html = `<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="data:,">
<title>tzdm Playground · Private build</title>
<main>
<h1>tzdm Playground</h1>
<p>Private build check. Audio and editing are unavailable here.</p>
<ol>${lessons.join('\n')}</ol>
</main>
</html>
`
const engine = 'playground-audio/engine.wasm'
const worklet = 'playground-audio/worklet.js'
const entry = 'playground/index.html'
const allowed = [entry, engine, worklet, ...panels.keys()].sort()

function inspect(dir) {
  const files = []
  function visit(name) {
    const path = join(dir, name)
    const stat = lstatSync(path)
    if (stat.isDirectory()) {
      assert(!name || allowed.some(file => file.startsWith(name + '/')), name)
      for (const child of readdirSync(path)) visit(name ? name + '/' + child : child)
    } else {
      assert(stat.isFile() && allowed.includes(name), 'Unexpected output: ' + name)
      files.push(name)
    }
  }
  visit('')
  assert.deepEqual(files.sort(), allowed)
}

export function inventory(dir) {
  inspect(dir)
  const hashes = {}
  for (const name of allowed) {
    const bytes = readFileSync(join(dir, name))
    hashes[name] = digest(bytes)
    if (name === engine) assert(WebAssembly.validate(bytes))
    if (name === worklet) assert.deepEqual(bytes, readFileSync(new URL(import.meta.resolve('@tzdm/web-audio/worklet'))))
    if (name === entry) assert.equal(bytes.toString(), html)
    if (panels.has(name)) assert.equal(hashes[name], panels.get(name))
  }
  return hashes
}

export function build(dir) {
  assert(process.env.ZIG, 'Set ZIG to the verified Zig 0.14.1 executable for both lessons')
  const existing = lstatSync(dir, { throwIfNoEntry: false })
  if (existing) inspect(dir)
  const stage = mkdtempSync(dir + '-')
  try {
    emit(stage)
    const hashes = inventory(stage)
    if (existing) rmSync(dir, { recursive: true })
    renameSync(stage, dir)
    return hashes
  } finally {
    rmSync(stage, { recursive: true, force: true })
  }
}

function emit(dir) {
  mkdirSync(join(dir, 'playground/panels'), { recursive: true })
  for (const [name, hash] of panels) {
    const source = new URL('../../doc/public/' + name.slice('playground/'.length), import.meta.url)
    assert(lstatSync(source).isFile())
    const bytes = readFileSync(source)
    assert.equal(digest(bytes), hash, name)
    writeFileSync(join(dir, name), bytes)
  }
  buildAudio(join(dir, 'playground-audio'))
  writeFileSync(join(dir, entry), html)
}

if (import.meta.main) console.log(build('dist'))
