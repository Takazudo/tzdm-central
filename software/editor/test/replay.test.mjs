import assert from 'node:assert/strict'
import test from 'node:test'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { createSession } from '@tzdm/editor/session'

const cases = JSON.parse(readFileSync(new URL('../../contracts/test/vectors-v3/cases.json', import.meta.url)))
const vectors = JSON.parse(readFileSync(new URL('replay.json', import.meta.url)))
assert.equal(vectors.version, 1)

for (const trace of vectors.traces) {
  for (const projection of ['rack', 'diagram']) {
    test('replay ' + trace.source + ' starting in ' + projection, async () => {
      let saved = null, writes = 0, plans = 0
      const audio = {
        state: { phase: 'stopped', generation: 0 },
        open() {}, subscribe() {}, onScope() {}, onProbes() {},
        apply() { plans++ },
      }
      const storage = {
        getItem() { return saved },
        setItem(key, text) { saved = text; writes++ },
      }
      const initial = cases.find(item => item.id === trace.source).text
      const s = createSession({ initial, audio, storage })
      await s.switchView(projection)
      for (const { command, expected } of trace.steps) {
        let error = null
        try {
          if (command.type === 'switch') await s.switchView(s.state.view === 'rack' ? 'diagram' : 'rack')
          else if (command.type === 'select') s.select(command.id)
          else if (command.type === 'convert') await s.conversion(command.choices).confirm()
          else await s.dispatch(command)
        } catch (failure) {
          if (!failure.code) throw failure
          error = failure.code
        }
        const { mode, selection, revision, undoDepth, redoDepth } = s.state
        const sha256 = createHash('sha256').update(s.exportText()).digest('hex')
        const actual = { mode, selection, revision, undoDepth, redoDepth, plans, writes, error, sha256 }
        assert.deepEqual(actual, expected, JSON.stringify(command))
      }
    })
  }
}
