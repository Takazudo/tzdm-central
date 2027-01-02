import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { buildSync } from 'esbuild'
import { models } from '@tzdm/contracts/catalog'
import { manifest } from '@tzdm/panels/manifest'
import { variants } from '@tzdm/contracts/variants'
import { registry } from '@tzdm/contracts/registry-v3'
import { descriptor } from '@tzdm/contracts/rack-v3'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { descriptorFor, migrateStudy } from '@tzdm/contracts/rack-v2'
import { compileRack } from '@tzdm/engine/compile-v2'
import { buildAudio } from '@tzdm/web-audio/build'

const digest = bytes => createHash('sha256').update(bytes).digest('hex')
const panels = new Map()
for (const [index, { patch }] of [lesson, voiceLesson].entries()) {
  const rack = index === 0 ? migrateStudy(patch) : patch
  assert.equal(compileRack(rack, 1).byteLength, 3088)
  const faces = rack.sound.modules.map(({ model, revision }) => descriptorFor(model, revision).variant)
  for (const { id, panel } of faces) {
    assert.match(id, /^tzdm-[a-z0-9-]+-3u$/)
    assert.equal(panel.asset, '/panels/' + id + '.svg')
    panels.set('playground' + panel.asset, panel.sha256)
  }
}

const checked = manifest({ variants, registry, descriptor })
const faces = Object.fromEntries(Object.entries(checked.faces).filter(([, face]) =>
  panels.get('playground' + face.asset.path) === face.asset.sha256))
assert.equal(Object.keys(faces).length, panels.size)

// Resolve only the app and the browser-safe subset of the private packages.
// The compiler and its checked data inputs stay on the build machine.
const root = fileURLToPath(new URL('.', import.meta.url))
const catalog = Object.fromEntries(Object.entries(models).map(([code, model]) => {
  // Never serialize authoring paths, example fixtures, tests or implementation metadata.
  const { id, name, description, panels, markdown, spec, capabilities, baseProperties, extensions, routing, ports } = model
  return [code, { id, name, description, panels, markdown, spec, capabilities, baseProperties, extensions, routing, ports }]
}))
const bundle = buildSync({
  alias: { '@tzdm/contracts/catalog': './src/browser-models.mjs' },
  absWorkingDir: root, entryPoints: ['src/shell.mjs'], format: 'esm', platform: 'browser',
  bundle: true, write: false, metafile: true, minify: true, target: 'es2022',
  define: { PANEL_INDEX: JSON.stringify({ version: checked.version, faces, models: catalog }) },
})
export const inputs = bundle.metafile.inputs
for (const name of Object.keys(inputs)) {
  if (name === '<define:PANEL_INDEX>') continue
  assert.match(name, /^(?:src|\.\.\/\.\.\/software\/(?:contracts(?:\/v3)?|editor|web|engine))\/[a-z0-9-]+\.mjs$/)
}
assert.equal(bundle.outputFiles.length, 1)
const assets = new Map([
  ['playground/index.html', readFileSync(join(root, 'src/index.html'))],
  ['playground/style.css', readFileSync(join(root, 'src/style.css'))],
  ['playground/app.js', Buffer.from(bundle.outputFiles[0].contents)],
])
const engine = 'playground-audio/engine.wasm'
const worklet = 'playground-audio/worklet.js'
const wide = 'playground-audio/wide.wasm'
const allowed = [...assets.keys(), engine, worklet, wide, ...panels.keys()].sort()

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
    if (name === engine || name === wide) assert(WebAssembly.validate(bytes))
    if (name === worklet) assert.deepEqual(bytes, readFileSync(new URL(import.meta.resolve('@tzdm/web-audio/worklet'))))
    if (assets.has(name)) assert(bytes.equals(assets.get(name)), name)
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
    emitStatic(stage)
    buildAudio(join(stage, 'playground-audio'))
    const hashes = inventory(stage)
    if (existing) rmSync(dir, { recursive: true })
    renameSync(stage, dir)
    return hashes
  } finally {
    rmSync(stage, { recursive: true, force: true })
  }
}

export function emitStatic(dir) {
  mkdirSync(join(dir, 'playground/panels'), { recursive: true })
  for (const [name, hash] of panels) {
    const source = new URL('../../doc/public/' + name.slice('playground/'.length), import.meta.url)
    assert(lstatSync(source).isFile())
    const bytes = readFileSync(source)
    assert.equal(digest(bytes), hash, name)
    writeFileSync(join(dir, name), bytes)
  }
  for (const [name, bytes] of assets) writeFileSync(join(dir, name), bytes)
}

if (import.meta.main) console.log(build('dist'))
