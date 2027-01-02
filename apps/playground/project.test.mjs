import test from 'node:test'
import assert from 'node:assert/strict'
import { createSession } from '@tzdm/editor/session'
import { lessons } from './src/lessons.mjs'
import { guestProject, encodeProject, decodeProject, presentation, projectKey } from './src/project.mjs'

function launch(map = new Map()) {
  const storage = { getItem: k => map.get(k) ?? null, setItem: (k, v) => map.set(k, v) }
  const audio = { state: { phase: 'stopped' }, open() {}, subscribe() {}, onScope() {}, onProbes() {},
    count: 0, apply() { this.count++ } }
  const warnings = []
  const s = createSession({ audio, storage, fallback: lessons[0].input,
    presentation: presentation(storage, message => warnings.push(message)) })
  return { s, audio, warnings }
}
test('companion undo, redo, deletion and reload use the same session without changing original bytes', async () => {
  const map = new Map()
  const { s, audio } = launch(map)
  const original = s.exportText()
  const id = s.state.active.sound.cables[0].id
  const ui = structuredClone(s.state.ui)
  ui.cables[id] = '#0000ff'
  ui.notes.source = { en: '<img onerror=alert(1)>', ja: '' }
  await s.dispatch({ type: 'presentation', ui })
  assert.equal(s.state.undoDepth, 1)
  assert.deepEqual(launch(map).s.state.ui, ui)
  await s.dispatch({ type: 'undo' })
  assert.deepEqual(s.state.ui.cables, {})
  await s.dispatch({ type: 'redo' })
  assert.deepEqual(s.state.ui, ui)
  assert.equal(audio.count, 0)
  assert.equal(s.exportText(), original)
  const file = encodeProject(s.state.active, ui)
  assert.deepEqual(decodeProject(file), { input: original, ui })
  await s.dispatch({ type: 'remove', id: 'source' })
  assert.equal(s.state.ui.notes.source, undefined)
  await s.dispatch({ type: 'undo' })
  assert.deepEqual(s.state.ui, ui)
  assert.equal(map.has('tzdm.playground.v1'), false)
})
test('invalid companion cannot replace project or consume an undo step', async () => {
  const map = new Map([[projectKey, 'broken']])
  const { s, warnings } = launch(map)
  assert.equal(warnings.length, 1)
  for (const change of [{ cables: { missing: '#ff00ff' } }, { defaults: { color: null, opacity: 9, sag: 50 } },
    { pattern: [2] }, { notes: { unknown: { en: '', ja: '' } } }]) {
    await assert.rejects(s.dispatch({ type: 'presentation', ui: { ...s.state.ui, ...change } }))
  }
  assert.equal(s.state.undoDepth, 0)
  s.save()
  assert.equal(s.state.storageError, 'WRITE')
  assert.equal(map.get(projectKey), 'broken')
})

import { models } from './src/models.mjs'
import { panels, grid, snap, units } from './src/virtual.mjs'

import original from './test/original-refs.json' with { type: 'json' }
import { layoutExample } from './examples/layout.mjs'

test('the reference inventory retains the original panel and point identities', () => {
  const seen = new Set()
  let count = 0
  for (const [model, faces] of Object.entries(original)) for (const [id, refs] of Object.entries(faces)) {
    const panel = panels.get(id)
    assert.equal(panel.model.id, model)
    assert.equal(models[panel.code], panel.model)
    count++
    for (const ref of refs) {
      const key = id + '/' + ref
      assert(panel.points.some(point => point.id === key && point.ref === ref), key)
      seen.add(key)
    }
  }
  assert.equal(Object.keys(original).length, 17)
  assert.equal(count, 28)
  assert.equal(seen.size, 108)
  assert.equal(panels.size, Object.values(models).flatMap(m => m.panels).length)
})

test('layout examples open as real projects, without borrowing any live jacks', () => {
  for (const [code, m] of Object.entries(models)) {
    const { input, ui } = decodeProject(layoutExample(code))
    assert.deepEqual(ui.panels.map(p => p.panel), m.panels.map(p => p.id))
    assert.deepEqual(ui.pattern, m.panels.map(p => p.u))
    assert.deepEqual(JSON.parse(input).sound, { cables: [], modules: [], monitor: null })
  }
  assert.throws(() => layoutExample('missing'), /Unknown/)
})

test('repeating 7U rows are reversible across the origin', () => {
  const ui = { origin: -3, pattern: [3, 3, 1], guides: [{ hp: 60, repeat: true, snap: true }] }
  const { rowAt, top } = grid(ui, 129)
  for (let i = -200; i <= 200; i++) {
    assert.equal(rowAt(top(i) + 1), i)
    assert.equal(units(ui, i), units(ui, i + 3))
  }
  assert.equal(snap(ui, -61, 6), -60)
  assert.equal(snap(ui, 113, 6), 114)
})
test('layout-only panels cannot overlap a playing instance, enter a wrong row or post audio', async () => {
  const { s, audio } = launch()
  const original = s.exportText()
  const ui = structuredClone(s.state.ui)
  ui.pattern = [3, 3, 1]
  ui.panels.push({ id: 'layout-only', panel: 'tzdm-b-mult-1u', row: -1, left: 640 })
  ui.positions.source = { row: -3, left: -50 }
  await s.dispatch({ type: 'presentation', ui })
  assert.equal(s.exportText(), original)
  assert.equal(audio.count, 0)
  ui.panels[0].row = 0
  await assert.rejects(s.dispatch({ type: 'presentation', ui }), /needs a 1U/)
  ui.panels[0] = { id: 'test', panel: 'tzdm-osc-3u', row: -3, left: -49 }
  await assert.rejects(s.dispatch({ type: 'presentation', ui }), /overlaps/)
  assert.equal(s.state.undoDepth, 1)
})
test('mute projects only outgoing audio and is reversible', async () => {
  const { s, audio } = launch()
  const plans = []
  audio.apply = rack => plans.push(rack)
  const original = s.exportText()
  await s.dispatch({ type: 'presentation', ui: { ...s.state.ui, muted: ['source'] } })
  assert.equal(s.exportText(), original)
  assert(!plans[0].sound.cables.some(c => c.from.startsWith('source.')))
  await s.dispatch({ type: 'undo' })
  assert.deepEqual(plans[1], s.state.active)
})

test('quota on either key preserves the old pair, and a later save succeeds', async () => {
  for (const denied of ['tzdm.playground.v3', projectKey]) {
    const map = new Map()
    const { s } = launch(map)
    const ui = structuredClone(s.state.ui)
    ui.notes.source = { en: 'Original', ja: '元' }
    await s.dispatch({ type: 'presentation', ui })
    const before = [...map.entries()]
    const write = map.set.bind(map)
    map.set = (key, value) => {
      if (key === denied) throw Error('Quota')
      return write(key, value)
    }
    await s.dispatch({ type: 'set', id: 'tone', key: 'fold', value: 0.4 })
    assert.equal(s.state.storageError, 'WRITE')
    assert.deepEqual([...map.entries()], before)
    assert.deepEqual(launch(map).s.state.ui, ui)
    map.set = write
    s.save()
    assert.equal(s.state.dirty, false)
    assert.deepEqual(launch(map).s.state.active, s.state.active)
  }
})

test('a distant placement keeps its explicit v3 slot and rejects null coordinates', async () => {
  const { s } = launch()
  const row = s.state.active.layout.rack.rows[0].id
  const virtual = { row: 500, left: -1000 }
  await s.dispatch({ type: 'add', code: 1, row, left: 60, x: 600, y: 10, virtual })
  const id = Object.keys(s.state.ui.positions)[0]
  const file = JSON.parse(encodeProject(s.state.active, s.state.ui))
  assert.deepEqual(file.ui.positions[id], virtual)
  assert.equal(file.rack.layout.rack.placements.find(p => p.id === id).left, 60)
  file.ui.positions[id].row = null
  assert.throws(() => decodeProject(JSON.stringify(file)), /Invalid project/)
  await s.dispatch({ type: 'undo' })
  assert.deepEqual(s.state.ui.positions, {})
})

test('a separate document with identical rack bytes requires explicit replacement, Back carries its UI', async () => {
  const map = new Map()
  const { s } = launch(map)
  const ui = structuredClone(s.state.ui)
  ui.notes.source = { en: 'Rack · Cable · Notes', ja: '' }
  await s.dispatch({ type: 'presentation', ui })
  const input = new TextEncoder().encode(map.get('tzdm.playground.v3'))
  const stored = map.get(projectKey)
  const back = guestProject({ getItem: k => map.get(k) }, input)
  assert.equal(back.input, input)
  assert.deepEqual(back.ui, ui)
  await s.dispatch({ type: 'open', input })
  const replacement = structuredClone(s.state.ui)
  replacement.defaults.color = '#123456'
  await s.dispatch({ type: 'presentation', ui: replacement })
  assert.equal(s.state.storageError, 'REPLACE')
  await s.dispatch({ type: 'undo' })
  await s.dispatch({ type: 'redo' })
  assert.equal(map.get(projectKey), stored)
  s.save()
  assert.deepEqual(launch(map).s.state.ui, replacement)
})

test('only a stock companion may yield to an externally replaced rack on reload', async () => {
  for (const custom of [true, false]) {
    const map = new Map()
    const { s } = launch(map)
    if (custom) await s.dispatch({ type: 'presentation', ui: { ...s.state.ui, origin: 1 } })
    s.save()
    const old = map.get(projectKey)
    map.set('tzdm.playground.v3', JSON.stringify(lessons[1].rack))
    const other = launch(map).s
    other.save()
    assert.equal(other.state.dirty, custom)
    assert.equal(map.get(projectKey) === old, custom)
  }
})

test('removing only the v3 key preserves the isolated project until recovery', async () => {
  const map = new Map()
  const { s } = launch(map)
  s.save()
  const saved = map.get(projectKey)
  map.delete('tzdm.playground.v3')
  const other = launch(map)
  assert.equal(other.warnings.length, 1)
  other.s.save()
  assert.equal(other.s.state.storageError, 'WRITE')
  assert.equal(map.get(projectKey), saved)
  assert.equal(map.has('tzdm.playground.v3'), false)
})
