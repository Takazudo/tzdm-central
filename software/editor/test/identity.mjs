import assert from 'node:assert/strict'
import vectors from '../../contracts/test/vectors-v3/cases.json' with { type: 'json' }

const text = id => vectors.find(v => v.id === id).text
const study = text('study')
const placement = { row: 'row-1', left: 20, x: 30, y: 80 }

// Run the same file-boundary edits against the editor stub and the Web port.
export async function checkHistoryIds(create) {
  for (const view of ['rack', 'diagram']) {
    for (const side of ['undo', 'redo']) {
      for (const type of ['duplicate', 'add', 'connect']) {
        const reserved = type === 'connect' ? 'cable-3' : 'module-1'
        const old = JSON.parse(text('legacy-playback').replaceAll('tone', reserved))
        old.bindings = [{ kind: 'macro', id: 'a', target: reserved + '.fold' }]
        const original = ' ' + JSON.stringify(old) + '\n'
        const s = create(side === 'undo' ? original : study)
        try {
          await s.switchView(view)
          const stale = s.capture()
          if (side === 'redo') await s.dispatch({ type: 'open', input: original })
          assert.equal(s.state.mode, 'legacy')
          assert.equal(s.exportOriginal(), original)
          assert.deepEqual(s.state.active.bindings, old.bindings)
          await s.dispatch(side === 'undo' ? { type: 'open', input: study } : { type: 'undo' })
          await assert.rejects(s.dispatch({ type: 'remove', id: 'tone' }, stale), { code: 'STALE' })
          assert.equal(s.state[side + 'Depth'], 1)
          const before = s.exportText()
          if (type === 'connect') {
            const g = s.begin({ kind: 'plug', address: 'source.saw' }, 7)
            const preview = await s.preview(g, 7, 'tone.bias-cv')
            assert.equal(preview.sound.cables.at(-1).id, 'cable-4')
            assert.equal(s.exportText(), before)
            assert.equal(s.state[side + 'Depth'], 1)
            await s.drop(g, 7, 'tone.bias-cv')
            assert.deepEqual(s.state.active, preview)
          } else {
            const source = type === 'duplicate' ? { id: 'tone' } : { code: 3 }
            await s.dispatch({ type, ...source, ...placement })
            assert.equal(s.state.active.sound.modules.at(-1).id, 'module-2')
          }
          assert.deepEqual(s.state.active.bindings, { macros: [], legacy: [] })
          assert.equal(s.state.redoDepth, 0)
          await s.dispatch({ type: 'undo' })
          assert.equal(s.exportText(), before)
          if (side === 'undo') {
            await s.dispatch({ type: 'undo' })
            assert.equal(s.exportText(), original)
            assert.equal(s.exportOriginal(), original)
            assert.deepEqual(s.state.active.bindings, old.bindings)
          }
        } finally { s.dispose() }
      }
    }
  }
}
