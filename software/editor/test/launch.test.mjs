import assert from 'node:assert/strict'
import test from 'node:test'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { openPatch, saveRack } from '@tzdm/contracts/rack-v3'
import { createSession, storageKey } from '@tzdm/editor/session'

const one = JSON.stringify(lesson.patch), two = JSON.stringify(voiceLesson.patch)
const saved = saveRack(openPatch(two).rack)
const legacy = 'tzdm.playground.v1'
const camera = { panX: 0, panY: 0, zoom: 1 }
const fallback = saveRack({ version: 3, format: 'tzdm.rack', bindings: { legacy: [], macros: [] },
  layout: { cameras: { rack: camera, diagram: camera }, diagram: { positions: [] },
    rack: { rows: [{ id: 'row-1', hp: 84, u: 3 }], placements: [] } },
  sound: { modules: [], cables: [], monitor: null } })
const edit = { type: 'set', id: 'source', key: 'hz', value: 220 }
function setup(entries, initial) {
  const writes = []
  const audio = { state: { phase: 'stopped', generation: 0 },
    open() {}, onScope() {}, onProbes() {}, subscribe() {}, apply() {} }
  const storage = {
    getItem(key) { if (!entries) throw Error('denied'); return entries[key] ?? null },
    setItem(key, value) { writes.push(key); entries[key] = value },
  }
  const session = createSession({ audio, storage, initial, fallback })
  assert.deepEqual(writes, [])
  return { session, writes }
}
test('fallback follows guest v3 then legacy and keeps unreadable data protected', () => {
  assert.equal(setup({}).session.exportText(), fallback)
  assert.equal(setup({ [storageKey]: saved, [legacy]: one }).session.exportText(), saved)
  assert.equal(setup({ [legacy]: one }).session.state.source.version, 1)
  for (const bytes of ['{', '{"format":"tzdm.rack","version":4}']) {
    const entries = { [storageKey]: bytes, [legacy]: one }
    const { session, writes } = setup(entries)
    assert.equal(session.state.source.version, 1)
    session.save()
    assert.equal(session.state.storageError, 'PROTECTED')
    assert.deepEqual(entries, { [storageKey]: bytes, [legacy]: one })
    assert.deepEqual(writes, [])
  }
  const denied = setup(null).session
  assert.equal(denied.exportText(), fallback)
  denied.save()
  assert.equal(denied.state.storageError, 'PROTECTED')
})
test('a fixture cannot replace a different saved rack implicitly or over another tab', async () => {
  const entries = { [storageKey]: saved, [legacy]: two }
  const { session, writes } = setup(entries, one)
  const ticket = session.capture()
  await session.dispatch(edit)
  assert.equal(session.state.storageError, 'REPLACE')
  assert.equal(entries[storageKey], saved)
  await assert.rejects(session.dispatch({ type: 'open', input: two }, ticket), { code: 'STALE' })
  await session.lockCables(true)
  await assert.rejects(session.dispatch({ type: 'open', input: fallback }), { code: 'LOCKED' })
  await session.lockCables(false)
  session.save()
  assert.equal(entries[storageKey], session.exportText())
  await session.dispatch({ type: 'open', input: fallback })
  await session.dispatch({ type: 'undo' })
  assert.equal(session.state.replaceOnSave, false)
  await session.dispatch({ type: 'redo' })
  assert.equal(session.state.storageError, 'REPLACE')
  assert.deepEqual(writes, [storageKey, storageKey])
  entries[storageKey] = saved
  session.save()
  assert.equal(session.state.storageError, 'CHANGED')
  assert.deepEqual(entries, { [storageKey]: saved, [legacy]: two })
})
