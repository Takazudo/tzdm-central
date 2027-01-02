import assert from 'node:assert/strict'
import test from 'node:test'
import { lstatSync, mkdtempSync, mkdirSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { pathToFileURL } from 'node:url'
import { discoverCatalog, latestBinding, models } from '@tzdm/contracts/catalog'
import { negotiateCapabilities, routingFor, validateCatalog } from '@tzdm/contracts/authoring'
import { registry } from '@tzdm/contracts/registry-v3'
import { descriptor, openPatch, exportOriginal } from '@tzdm/contracts/rack-v3'
import { variants } from '@tzdm/contracts/variants'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { manifest } from '../../panels/manifest.mjs'
import notes from './fixtures/modules/note/example.json' with { type: 'json' }

const fixtures = new URL('fixtures/modules/', import.meta.url)
const root = new URL('../../../', import.meta.url)
const index = manifest({ variants, registry, descriptor })

test('every physical face joins by ID, independent of drawing order or historical tuple order', () => {
  const drawings = JSON.parse(readFileSync(new URL('doc/src/components/panels.json', root)))
  assert.deepEqual(discoverCatalog(undefined, drawings.reverse()), models)
  assert.throws(() => discoverCatalog(undefined, drawings.slice(1)), /drawing/)
  assert.throws(() => discoverCatalog(undefined, [...drawings, drawings[0]]), /Duplicate/)
  const seen = new Set()
  for (const model of Object.values(models)) {
    for (const path of [...model.examples, ...model.tests]) {
      const file = new URL(path, root)
      assert(file.href.startsWith(root.href) && lstatSync(file).isFile(), path)
    }
    for (const panel of model.panels) {
      const face = index.faces[panel.id]
      const tuple = latestBinding(model, panel)
      if (!face) {
        assert.equal(tuple, undefined)
        continue
      }
      seen.add(panel.id)
      assert.deepEqual([panel.hp, panel.u, panel.layout.w, panel.layout.h], [face.hp, face.units, face.w, face.h])
      const bindings = Object.values(face.capabilities).filter(c => c.targets.playground)
      if (!bindings.length) {
        assert.equal(tuple, undefined)
        continue
      }
      const latest = bindings.sort((a, b) => b.tuple.revision - a.tuple.revision)[0]
      assert.equal(tuple.code, latest.code)
      for (const [ref, part] of Object.entries(latest.parts)) if (part.enabled) {
        assert((part.spec.direction ? panel.ports : panel.controls).includes(ref), panel.id + '/' + ref)
        assert(!panel.disabled?.includes(ref))
      }
    }
  }
  assert.deepEqual(seen, new Set(Object.keys(index.faces)))
})

test('OSC uses the latest approved receiver for authors, both lessons keep exact original bytes', () => {
  const osc = models.OSC
  const face = osc.panels.find(p => p.id === 'tzdm-osc-3u')
  assert.equal(latestBinding(osc, face).variant.panel.bindings.pitch.ref, 'J1')
  assert.equal(latestBinding(osc, face).variant.panel.bindings.fm.ref, 'J2')
  assert.equal(latestBinding(osc, osc.panels.find(p => p.family === 'Studio')), undefined)
  for (const { patch } of [lesson, voiceLesson]) {
    const text = JSON.stringify(patch, null, 2)
    const original = openPatch(text)
    assert.equal(exportOriginal(original), text)
    assert(original.rack.sound.modules.find(m => m.model === osc.id).revision < latestBinding(osc, face).model.revision)
  }
})

test('B-MULT single-bank diagram and ports do not expose the 3U normal or enable layout jacks', () => {
  const m = models['B-MULT']
  const one = m.panels.find(p => p.u === 1)
  const three = m.panels.find(p => p.id === 'tzdm-b-mult-3u')
  assert.equal(latestBinding(m, one), undefined)
  assert.equal(latestBinding(m, three).model.ports['b-in'].normalFrom, 'a-in')
  assert.deepEqual(one.ports, ['J1', 'J2', 'J3', 'J4'])
  assert.deepEqual(routingFor(m, one).nodes.filter(n => n.role === 'process').map(n => n.id), ['bank0'])
  assert.deepEqual(routingFor(m, three).conditional, [['J1', 'bank1']])
})

test('discover a new Note without registration edits, instances own width and plain text', () => {
  const { NOTE } = discoverCatalog(fixtures)
  validateCatalog({ ...models, NOTE })
  assert.deepEqual(negotiateCapabilities(NOTE, ['layout']).unsupported, ['note', 'resize'])
  assert(Object.isFrozen(NOTE.panels[0]))
  for (const instance of notes) {
    const panel = NOTE.panels.find(p => p.id === instance.panel)
    assert(panel.minHp <= instance.hp && instance.hp <= panel.maxHp)
    assert(!Object.hasOwn(panel, 'text'))
    assert.equal(latestBinding(NOTE, panel), undefined)
    assert.deepEqual(routingFor(NOTE, panel), { nodes: [], edges: [] })
    assert.deepEqual(panel.ports, [])
  }
  assert.notEqual(notes[0].id, notes[1].id)
  assert.deepEqual(NOTE.panels.map(p => p.u), [3, 1])
  assert.deepEqual(NOTE.panels.map(p => [p.minHp, p.maxHp]), [[6, 96], [6, 96]])
})

test('reject duplicate JSON keys, broken ownership, unregistered sound and linked entries', t => {
  const dir = mkdtempSync(join(tmpdir(), 'module-discovery-'))
  t.after(() => rmSync(dir, { recursive: true }))
  const discover = () => discoverCatalog(pathToFileURL(dir + '/'))
  const source = new URL('note/module.json', fixtures)
  const text = readFileSync(source, 'utf8')
  mkdirSync(join(dir, 'note'))
  const path = join(dir, 'note/module.json')
  writeFileSync(path, text.replace('{', '{"code":"BAD",'))
  assert.throws(discover, { code: 'MEMBER' })
  const entry = JSON.parse(text)
  entry.model.id = 'other'
  writeFileSync(path, JSON.stringify(entry))
  assert.throws(discover, /stable ID/)
  entry.model.id = 'note'
  entry.model.implementation = { kind: 'registry', entry: '@tzdm/contracts/registry-v3' }
  writeFileSync(path, JSON.stringify(entry))
  assert.throws(discover, /registry binding/)
  rmSync(path)
  symlinkSync(source, path)
  assert.throws(discover, /regular/)
})
