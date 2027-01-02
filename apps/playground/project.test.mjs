import test from 'node:test'
import assert from 'node:assert/strict'
import { createSession } from '@tzdm/editor/session'
import { lessons } from './src/lessons.mjs'
import { encodeProject, decodeProject, presentation, projectKey } from './src/project.mjs'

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
