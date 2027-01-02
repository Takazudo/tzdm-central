import assert from 'node:assert/strict'
import test from 'node:test'
import { readFileSync } from 'node:fs'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { createInstance, registry, sources, migrateStudy } from '@tzdm/contracts/rack-v2'
import * as v3 from '@tzdm/contracts/registry-v3'
import { openPatch, inputConnection } from '@tzdm/contracts/rack-v3'
import { variants } from '@tzdm/contracts/variants'
import { descriptor } from '@tzdm/contracts/rack-v3'
import { manifest } from '@tzdm/panels/manifest'
import { createSession, storageKey } from '@tzdm/editor/session'
import { adjust, detent, panelParts, parameter } from '@tzdm/editor/commands'
import { faults, studies } from '../../contracts/test/fixtures.mjs'
import { checkHistoryIds } from './identity.mjs'

const voice = JSON.stringify(voiceLesson.patch)
const oldKey = 'tzdm.playground.v1'
const code = code => ({ name: 'PatchError', code })
const edit = (id, key, value) => ({ type: 'set', id, key, value })
const tune = value => edit('source', 'hz', value)
const undo = { type: 'undo' }, redo = { type: 'redo' }
const here = { row: 'row-1', left: 40, x: -20, y: 33 }
const cables = s => s.state.active.sound.cables
const modules = s => s.state.active.sound.modules
const placements = s => s.state.active.layout.rack.placements

function memory(entries = {}) {
  const items = new Map(Object.entries(entries))
  return {
    writes: [], items,
    getItem(key) { return items.get(key) ?? null },
    setItem(key, value) {
      assert.equal(key, storageKey)
      this.writes.push(value)
      if (this.full) throw new Error('Quota')
      items.set(key, value)
    },
  }
}

function setup(initial, storage = memory()) {
  const plans = [], actions = []
  const audio = {
    state: { phase: 'stopped', generation: 0, muted: false },
    open() {},
    dispose() {},
    subscribe(fn) { this.notify = fn },
    onScope(fn) { this.scope = fn },
    onProbes(fn) { this.send = fn },
    update(phase, muted = false) {
      this.state = { phase, muted, generation: phase === 'running' ? 1 : 0 }
      this.notify(this.state)
    },
    start() { this.update('running') },
    stop() { this.update('stopped') },
    panic() { this.update('running', true) },
    resume() { this.update('running') },
    noteOn: (...args) => actions.push(['down', ...args]),
    noteOff: (...args) => actions.push(['up', ...args]),
    apply(rack, reset) {
      plans.push({ rack, reset })
      return this.wait?.promise
    },
    beginAudition(id, key) {
      return {
        preview: value => actions.push([id, key, value]),
        cancel: () => actions.push(['restore']),
        commit: value => actions.push(['commit', value]),
      }
    },
  }
  let time = 0
  const s = createSession({ initial, audio, storage, now: () => time })
  return { s, audio, storage, plans, actions, tick(ms) { time += ms } }
}

test('G1 opens byte vectors, studies, old views and bindings without side effects', async () => {
  const { s, storage, plans } = setup()
  assert.equal(s.exportOriginal(), JSON.stringify(lesson.patch))
  const vectors = JSON.parse(readFileSync(new URL('../../contracts/test/vectors-v3/cases.json', import.meta.url)))
  const raw = migrateStudy(lesson.patch)
  raw.sound.modules.reverse()
  raw.view = { panX: 3, panY: -10, zoom: 2, positions: [{ id: 'tone', x: 45, y: 17 }] }
  raw.bindings = [{ kind: 'device', id: 'd', target: 'tone.bias' }]
  const examples = [raw, voiceLesson.patch, ...Array.from(studies(), item => item.patch)]
  for (const input of [...examples.map(p => JSON.stringify(p)), ...vectors.filter(v => !v.code).map(v => v.text)]) {
    await s.dispatch({ type: 'open', input: Buffer.from(input) })
    assert.equal(s.exportOriginal(), input)
    assert.deepEqual(s.state.active, openPatch(input).rack)
    assert.equal(s.state.audio.phase, 'stopped')
    if (s.state.mode === 'physical') {
      const text = s.exportText()
      assert.equal(setup(setup(text).s.exportText()).s.exportText(), text)
    }
  }
  const before = s.state, count = plans.length
  for (const input of [
    ...Array.from(faults(), p => JSON.stringify(p)),
    ...vectors.filter(v => v.code).map(v => v.hex ? Buffer.from(v.hex, 'hex') : v.text),
    voice.padEnd(32769), ' '.repeat(131073), '['.repeat(33), '{"a":0,"\\u0061":0}', Buffer.from([255]),
  ]) {
    await assert.rejects(s.dispatch({ type: 'open', input }))
    assert.equal(s.state, before)
  }
  assert.equal(plans.length, count)
  assert.equal(storage.writes.length, 0)
})

test('G1 opens 32 nodes and 64 edges, refuses additional modules and nonfinite edits', async () => {
  const modules = Array.from({ length: 32 }, (_, i) => createInstance('unit-' + i,
    i < 8 ? 'tzdm-b-mult' : 'tzdm-fold', 1))
  const ports = direction => modules.flatMap(m => Object.entries(registry.find(t =>
    t.variant.model === m.model).model.ports).filter(([, spec]) =>
    spec.direction === direction).map(([key]) => m.id + '.' + key))
  const outs = ports('out')
  const cables = ports('in').slice(0, 64).map((to, i) => ({ from: outs[i], to }))
  const { s, plans } = setup(JSON.stringify({ format: 'tzdm.rack', version: 2, sound: { modules, cables, monitor: null } }))
  assert.equal(s.state.active.sound.cables.length, 64)
  assert.equal(setup(s.exportText()).s.exportText(), s.exportText())
  await assert.rejects(s.dispatch({ type: 'duplicate', id: 'unit-10', ...here }), code('CAPACITY'))
  await assert.rejects(s.dispatch(edit('unit-10', 'fold', NaN)), code('RANGE'))
  assert.equal(plans.length, 0)
})

test('G1 legacy fan-out is isolated, conversion is reviewed, bounded and explicit', async () => {
  const branched = structuredClone(voiceLesson.patch)
  branched.sound.cables.push({ from: 'motion.env', to: 'tone.bias-cv' }, { from: '@test.gate', to: 'tone.fold-cv' })
  const input = JSON.stringify(branched, null, 2)
  const storage = memory({ [oldKey]: input })
  const { s, plans } = setup(undefined, storage)
  assert.equal(s.state.mode, 'legacy')
  assert.equal(s.state.conflicts.length, 2)
  assert.equal(s.exportText(), input)
  await assert.rejects(s.dispatch(tune(330)), code('LEGACY'))
  await assert.rejects(s.dispatch({ type: 'upgrade', id: 'source', revision: 2 }), code('LEGACY'))
  const choices = { split: ['motion.env', '@test.gate'], remove: [], hp: 40 }
  assert.throws(() => s.conversion(choices), code('CAPACITY'))
  const alternate = s.conversion({ split: [], remove: ['cable-9', 'cable-10'], hp: 40 })
  assert.equal(alternate.report.removed.length, 2)
  const proposal = s.conversion({ ...choices, hp: 44 })
  assert.equal(proposal.report.added.length, 2)
  assert.equal(proposal.report.timing[0].afterSamples, 2)
  assert.equal(plans.length + storage.writes.length + s.state.undoDepth, 0)
  await proposal.confirm()
  assert.equal(s.state.mode, 'physical')
  assert.equal(cables(s).length, 12)
  assert.equal(storage.getItem(oldKey), input)
  assert.equal(storage.getItem(storageKey), s.exportText())
  assert.throws(() => s.exportOriginal(), code('LOSSY'))
  await assert.rejects(alternate.confirm(), code('STALE'))
  await s.dispatch(undo)
  assert.equal(s.exportText(), input)
  await s.dispatch(redo)
  assert.equal(s.state.mode, 'physical')
  assert(plans.every(p => p.reset))
})

test('G1 storage denial, quota, external replacement and newer data preserve recovery', async () => {
  const denied = setup(undefined, { getItem() { throw new Error('private') } })
  await denied.s.dispatch(tune(220))
  assert(denied.s.state.dirty)
  assert.equal(denied.s.state.recovery.key, storageKey)
  const newer = '{"format":"tzdm.rack","version":4}'
  const fallback = setup(undefined, memory({ [storageKey]: newer, [oldKey]: voice }))
  assert.equal(fallback.s.exportOriginal(), voice)
  await fallback.s.dispatch(tune(221))
  assert.equal(fallback.s.state.storageError, 'PROTECTED')
  assert.equal(fallback.storage.getItem(storageKey), newer)
  const { s, storage } = setup(undefined, memory({ [oldKey]: voice }))
  storage.full = true
  await s.dispatch(tune(330))
  assert.equal(modules(s)[0].params.hz, 330)
  assert.equal(s.state.storageError, 'WRITE')
  assert.equal(s.state.dirty, true)
  storage.full = false
  s.save()
  assert.equal(s.state.dirty, false)
  const saved = s.exportText()
  const other = setup(undefined, storage).s
  assert.equal(other.exportText(), saved)
  await other.dispatch(tune(300))
  await s.dispatch(tune(280))
  assert.equal(s.state.storageError, 'CHANGED')
  assert.equal(storage.getItem(storageKey), other.exportText())
  assert.equal(storage.getItem(oldKey), voice)
})

test('G2 all 924 pairs through editor commands from both ends, including two of each tuple', async () => {
  const modules = [], outs = Object.keys(sources), ins = []
  for (const { code, variant, model } of registry) {
    for (const prefix of ['a', 'b']) {
      const id = prefix + code
      modules.push(createInstance(id, variant.model, model.revision))
      for (const [key, port] of Object.entries(model.ports)) {
        (port.direction === 'out' ? outs : ins).push(id + '.' + key)
      }
    }
  }
  const input = JSON.stringify({ format: 'tzdm.rack', version: 2, sound: { modules, cables: [], monitor: 'a4.tri' } })
  let count = 0, self = 0
  for (const from of outs) for (const to of ins) {
    if (from.split('.')[0] === to.split('.')[0]) self++
    for (const [start, end] of [[from, to], [to, from]]) {
      const { s, plans } = setup(input)
      const token = s.begin({ kind: 'plug', address: start }, 10)
      await s.drop(token, 10, end)
      assert.deepEqual(cables(s), [{ id: 'cable-1', from, to }])
      assert.equal(plans.length, 1)
      assert.equal(s.state.active.sound.monitor, 'a4.tri')
      count++
    }
  }
  assert.deepEqual([count, self], [1848, 48])
  const { s } = setup(voice)
  assert.equal(inputConnection(s.state.active, 'split.b-in').normal, 'split.a-in')
  await s.dispatch({ type: 'connect', start: 'split.b-in', end: '@test.cc1' })
  assert.equal(inputConnection(s.state.active, 'split.b-in').connected, true)
  for (const [start, end, reason] of [
    ['motion.env', 'tone.fold-cv', 'OCCUPIED_OUT'], ['tone.in', 'source.sin', 'OCCUPIED_IN'],
    ['source.sin', 'source.saw', 'DIRECTION'], ['filter.hp', 'tone.fold-cv', 'PORT'],
    ['tone.in', 'source.tri', 'OCCUPIED_OUT'], ['@test.cc1', 'tone.bias-cv', 'OCCUPIED_OUT'],
  ]) await assert.rejects(s.dispatch({ type: 'connect', start, end }), code(reason))
})

test('G4 exact capability, continuous travel, discrete fixture, press/release and cancellation', async () => {
  const { s, audio, storage, actions } = setup()
  const index = manifest({ registry: v3.registry, variants, descriptor, receivers: true })
  for (const { variant, model, slots } of v3.registry) {
    const m = v3.createInstance('test', variant.model, model.revision)
    const parts = panelParts(index, m)
    for (const part of parts.filter(p => p.enabled)) {
      assert.equal(part.address, 'test.' + slots[part.group][part.slot])
    }
    assert(parts.filter(p => !p.enabled).every(p => p.address === null))
    for (const p of parts) {
      if (p.enabled || p.state === 'fixed') assert.equal(p.reason, undefined)
      else assert(p.reason)
    }
    assert.throws(() => panelParts(index, { ...m, variantRevision: 999 }), code('TUPLE'))
  }
  const hz = parameter(s.state.active, 'source', 'hz')
  assert.equal(adjust(hz, 55, 1), 440)
  assert.equal(adjust(hz, 110, 0.01, true), 110 * 8 ** 0.001)
  assert.equal(detent(['a', 'b', 'c'], 'c'), 'a')
  assert.equal(detent(['a', 'b', 'c'], 'a', -1), 'c')
  assert.throws(() => s.begin({ kind: 'parameter', id: 'source', key: 'pulseDuty' }, 1), code('TUPLE'))
  await s.start()
  await s.noteOn(0, 60)
  await s.noteOn(0, 60)
  await s.noteOn(0, 60, 0)
  await s.noteOff(0)
  assert.deepEqual(actions.splice(0), [['down', 0, 60, 127], ['up', 0, 60]])
  const start = () => s.begin({ kind: 'parameter', id: 'source', key: 'hz' }, 2)
  let g = start()
  await s.preview(g, 2, 220)
  await s.preview(g, 2, 330)
  await s.switchView('diagram')
  assert.deepEqual(actions.splice(0), [['source', 'hz', 220], ['source', 'hz', 330], ['restore']])
  await assert.rejects(s.drop(g, 2, 330), code('STALE'))
  g = start()
  await s.preview(g, 2, 200)
  await assert.rejects(s.drop(g, 2, 999), code('RANGE'))
  assert.equal(actions.at(-1)[0], 'restore')
  assert.equal(storage.writes.length + s.state.undoDepth, 0)
  g = start()
  await s.preview(g, 2, 200)
  await s.drop(g, 2, 200)
  assert.deepEqual([storage.writes.length, s.state.undoDepth], [1, 1])
  await s.dispatch({ type: 'default', id: 'source', key: 'hz' })
  assert.equal(modules(s)[0].params.hz, 110)
  assert.equal(audio.state.phase, 'running')
})

test('G5 one tether, both starts, explicit unplug, lock, refusal and stale or wrong owners', async () => {
  const { s, storage, plans, audio } = setup()
  const begin = address => s.begin({ kind: 'plug', address }, 5)
  const initial = s.state.active
  for (const view of ['rack', 'diagram']) {
    await s.switchView(view)
    const g = begin('tone.fold-cv')
    assert.equal(s.state.gesture.cable, 'cable-2')
    await assert.rejects(s.drop(g, 7, 'tone.bias-cv'), code('STALE'))
    assert.equal((await s.preview(g, 5, 'tone.bias-cv')).sound.cables[1].to, 'tone.bias-cv')
    assert.deepEqual(s.state.active, initial)
    const count = plans.length
    await s.drop(g, 5, 'tone.bias-cv')
    assert.equal(s.state.gesture, null)
    assert.deepEqual(cables(s)[1], { id: 'cable-2', from: 'motion.env', to: 'tone.bias-cv' })
    assert.equal(plans.length, count + 1)
    await s.dispatch(undo)
    await s.dispatch(redo)
    await s.drop(begin('source.tri'), 5, 'source.saw')
    assert.deepEqual(cables(s)[0], { id: 'cable-1', from: 'source.saw', to: 'tone.in' })
    await s.drop(begin('source.saw'), 5, 'unplug')
    await s.drop(begin('tone.in'), 5, 'source.tri')
    assert.equal(cables(s)[1].id, 'cable-3')
    for (let i = 0; i < 4; i++) await s.dispatch(undo)
  }
  const writes = storage.writes.length
  await s.drop(begin('tone.fold-cv'), 5, 'tone.fold-cv')
  await s.drop(begin('tone.fold-cv'), 5, null)
  await assert.rejects(s.drop(begin('tone.fold-cv'), 5, 'tone.in'), code('OCCUPIED_IN'))
  await assert.rejects(s.drop(begin('tone.bias-cv'), 5, 'motion.env'), code('OCCUPIED_OUT'))
  await assert.rejects(s.drop(begin('source.tri'), 5, 'tone.bias-cv'), code('DIRECTION'))
  const lost = begin('motion.env')
  await s.cancel(lost, 5)
  await assert.rejects(s.drop(lost, 5, 'source.saw'), code('STALE'))
  const locked = begin('motion.env')
  await s.lockCables(true)
  await assert.rejects(s.drop(locked, 5, 'source.saw'), code('STALE'))
  assert.throws(() => begin('motion.env'), code('LOCKED'))
  await assert.rejects(s.dispatch({ type: 'remove', id: 'motion' }), code('LOCKED'))
  await s.lockCables(false)
  audio.wait = Promise.withResolvers()
  const failed = s.drop(begin('tone.fold-cv'), 5, 'tone.bias-cv')
  audio.wait.reject(new Error('Processor refused'))
  await assert.rejects(failed, /refused/)
  assert.deepEqual(s.state.active, initial)
  assert.equal(storage.writes.length, writes)
  assert.equal(s.state.gesture, null)
  assert.equal(s.state.undoDepth, 0)
})

test('G5 the cable lock keeps history in this document even when wiring is identical', async () => {
  const { s, storage, plans, actions } = setup(voice)
  const open = { type: 'open', input: voice }
  await s.dispatch(open)
  s.save()
  await s.start()
  await s.lockCables(true)
  await s.noteOn(0, 60)
  const refused = async command => {
    const before = s.state, bytes = s.exportText()
    const counts = () => [plans.length, storage.writes.length, actions.length]
    const prior = counts()
    await assert.rejects(s.dispatch(command), code('LOCKED'))
    assert.equal(s.state, before)
    assert.equal(s.exportText(), bytes)
    assert.deepEqual(counts(), prior)
  }
  await refused(undo)
  await refused(open)
  // Parameter and layout history stay usable on this side of the boundary.
  await s.dispatch(tune(110))
  await s.dispatch(undo)
  assert.equal(modules(s)[0].params.hz, 220)
  await refused(undo)
  await s.dispatch(redo)
  assert.equal(modules(s)[0].params.hz, 110)
  await s.dispatch(undo)
  const count = plans.length
  await s.dispatch({ type: 'position', id: 'tone', x: 37, y: 42 })
  await s.dispatch(undo)
  await s.dispatch(redo)
  await s.dispatch(undo)
  assert.equal(plans.length, count)
  assert.deepEqual(s.state.held, [{ owner: 0, note: 60 }])
  await refused(undo)
  await s.lockCables(false)
  await s.dispatch(undo)
  assert.equal(plans.at(-1).reset, true)
  assert.equal(s.state.held.length, 0)
  await s.lockCables(true)
  await s.noteOn(1, 60)
  await refused(redo)
  await s.lockCables(false)
  await s.dispatch(redo)
  assert.equal(plans.at(-1).reset, true)
  assert.equal(s.state.held.length, 0)
})

test('G6 rack insertion, locks, independent diagram, two FOLDs, binding orphans and empty reload', async () => {
  const { s, plans, storage } = setup(voice)
  await s.start()
  await s.noteOn(0, 60)
  await s.dispatch({ type: 'add', code: 3, ...here })
  await s.dispatch(edit('module-1', 'fold', 0.71))
  await s.dispatch({ type: 'duplicate', id: 'module-1', ...here, left: 46, y: 99 })
  assert.equal(modules(s).at(-1).params.fold, 0.71)
  await s.dispatch(edit('module-2', 'fold', 0.33))
  const count = plans.length, before = s.state.active
  const g = s.begin({ kind: 'move', id: 'module-2' }, 'key')
  const point = { left: 0.5, row: 'row-1' }
  const ghost = await s.preview(g, 'key', point)
  assert.deepEqual(ghost.layout.rack.placements.map(p => p.left), [6, 14, 20, 22, 28, 36, 46, 0])
  assert.equal(s.state.active, before)
  await s.drop(g, 'key', point)
  assert.deepEqual(s.state.active, ghost)
  assert.deepEqual(s.state.active.layout.diagram, before.layout.diagram)
  assert.deepEqual(s.state.active.sound, before.sound)
  await s.dispatch(undo)
  await s.dispatch(redo)
  await s.dispatch({ type: 'position', id: 'module-2', x: 121, y: -300 })
  assert.deepEqual(s.state.active.layout.rack, ghost.layout.rack)
  await s.dispatch({ type: 'lock', id: 'motion', locked: true })
  const move = { type: 'move', id: 'source', row: 'row-1', left: 10 }
  await assert.rejects(s.dispatch(move), code('LOCKED'))
  await assert.rejects(s.dispatch({ ...move, left: 84 }), code('RANGE'))
  await s.dispatch({ type: 'addRow', id: 'short', hp: 32, u: 1 })
  await assert.rejects(s.dispatch({ ...move, row: 'short' }), code('PLACEMENT'))
  await s.dispatch({ type: 'macro', slot: 8, target: 'module-2.depth' })
  assert.equal(plans.length, count)
  assert.deepEqual(s.state.held, [{ owner: 0, note: 60 }])
  await s.dispatch({ type: 'monitor', address: 'module-2.out' })
  await s.dispatch({ type: 'connect', start: 'module-2.in', end: 'source.pul' })
  const bound = s.exportText()
  s.select('module-2.depth')
  await s.dispatch({ type: 'remove', id: 'module-2' })
  assert.equal(s.state.selection, null)
  assert.equal(s.state.active.sound.monitor, null)
  assert.equal(cables(s).length, 8)
  assert.deepEqual(s.state.active.bindings.macros, [{ slot: 8, target: null, orphan: 'module-2.depth' }])
  await s.dispatch(undo)
  assert.equal(s.exportText(), bound)
  assert.equal(setup(undefined, storage).s.exportText(), bound)
  await s.dispatch(redo)
  await s.dispatch({ type: 'add', code: 3, ...here, left: 60 })
  assert.equal(modules(s).at(-1).id, 'module-3')
  await s.dispatch({ type: 'lock', id: 'motion', locked: false })
  await s.dispatch({ type: 'remove', id: 'motion' })
  assert.deepEqual(s.state.held, [])
  await s.dispatch(undo)
  assert.deepEqual(s.state.held, [])
  for (const m of modules(s)) await s.dispatch({ type: 'remove', id: m.id })
  assert.deepEqual(placements(s), [])
  assert.equal(setup(undefined, storage).s.exportText(), s.exportText())
  assert.deepEqual(s.state.active.sound, { modules: [], cables: [], monitor: null })
})

test('G6 reserve legacy module IDs for additions, duplicates and cables in both history directions', () =>
  checkHistoryIds(initial => setup(initial).s))

test('G6 combine orphan IDs in undo with unbound legacy IDs in redo before clearing redo', async () => {
  const study = JSON.stringify(lesson.patch)
  const prior = structuredClone(openPatch(study).rack)
  prior.bindings.macros.push({ slot: 1, target: null, orphan: 'module-2.fold' })
  prior.bindings.legacy.push({ kind: 'device', id: 'b', target: null, orphan: 'cable-4.hz' })
  const old = JSON.parse(voice.replaceAll('tone', 'module-1').replaceAll('source', 'cable-3'))
  old.sound.cables.push({ from: '@test.gate', to: 'split.b-in' })
  for (const command of [
    { type: 'duplicate', id: 'tone', ...here },
    { type: 'connect', start: 'source.saw', end: 'tone.bias-cv' },
  ]) {
    const { s, storage } = setup(JSON.stringify(prior))
    await s.dispatch({ type: 'open', input: study })
    await s.dispatch({ type: 'open', input: JSON.stringify(old) })
    assert.equal(s.state.mode, 'legacy')
    await s.dispatch(undo)
    const restored = s.exportText()
    await s.dispatch(command)
    if (command.type === 'connect') assert.equal(cables(s).at(-1).id, 'cable-5')
    else assert.equal(modules(s).at(-1).id, 'module-3')
    assert.deepEqual(storage.writes, [restored, s.exportText()])
    await s.dispatch(undo)
    await s.dispatch(undo)
    assert.deepEqual(s.state.active, prior)
  }
})

test('G6 revision and session identity, 32-entry history, redo invalidation, no mutation by consumers', async () => {
  const { s } = setup()
  const old = s.capture()
  await assert.rejects(setup().s.dispatch(tune(220), old), code('STALE'))
  await s.dispatch(tune(220))
  await s.dispatch(undo)
  await assert.rejects(s.dispatch(tune(330), old), code('STALE'))
  assert.throws(() => { modules(s)[0].id = 'other' })
  assert.throws(() => { s.state.held.push(1) })
  for (let i = 0; i < 40; i++) await s.dispatch(tune(200 + i))
  assert.equal(s.state.undoDepth, 32)
  for (let i = 0; i < 32; i++) await s.dispatch(undo)
  assert.equal(s.state.redoDepth, 32)
  assert.equal(modules(s)[0].params.hz, 207)
  await assert.rejects(s.dispatch(undo), code('STALE'))
  await s.dispatch(tune(120))
  assert.equal(s.state.redoDepth, 0)
  assert.equal(s.state.undoDepth, 1)
})

test('G7 one pending change, view continuity, both cameras, held releases and history across projections', async () => {
  const { s, audio, storage, actions, plans } = setup()
  await s.start()
  await s.noteOn(0, 60)
  s.select('cable-2')
  audio.wait = Promise.withResolvers()
  const edit = s.drop(s.begin({ kind: 'plug', address: 'tone.fold-cv' }, 2), 2, 'tone.bias-cv')
  assert.equal(s.state.pending, true)
  await s.switchView('diagram')
  await assert.rejects(s.dispatch(tune(140)), code('STALE'))
  assert.equal(storage.writes.length + s.state.undoDepth, 0)
  assert.equal(cables(s)[1].to, 'tone.fold-cv')
  assert.equal(s.state.selection, 'cable-2')
  audio.wait.resolve()
  await edit
  assert.equal(cables(s)[1].to, 'tone.bias-cv')
  await s.dispatch(tune(120))
  for (let i = 0; i < 100; i++) {
    await s.switchView(i % 2 ? 'diagram' : 'rack')
    assert.equal(s.state.held.length, 1)
  }
  s.camera('diagram', { panX: 12, panY: 80, zoom: 2 })
  s.camera('rack', { panX: 6, panY: 0, zoom: 0.5 })
  const cameras = s.state.active.layout.cameras
  assert.equal(plans.length, 2)
  assert.equal(storage.writes.length, 2)
  await s.noteOn(1, 72)
  await s.noteOff(1)
  await s.switchView('rack')
  await s.noteOff(0)
  assert.deepEqual(actions, [['down', 0, 60, 127], ['down', 1, 72, 127], ['up', 1, 72], ['up', 0, 60]])
  await s.dispatch(undo)
  assert.equal(modules(s)[0].params.hz, 110)
  assert.deepEqual(setup(s.exportText()).s.state.active.layout.cameras, cameras)
  await s.noteOn(1, 60)
  const writes = storage.writes.length
  await s.dispatch({ type: 'open', input: voice })
  assert.equal(s.state.held.length, 0)
  assert.equal(plans.at(-1).reset, true)
  assert.equal(storage.writes.length, writes)
  await s.dispatch(undo)
  assert.equal(plans.at(-1).reset, true)
  assert.deepEqual(s.state.active.layout.cameras, cameras)
})

test('G8 selection receipts reject stale sessions and generations, loss expires without a new packet', async () => {
  const { s, audio, tick } = setup()
  const id = 'tone.in'
  assert.equal(s.voltage(id).status, 'stopped')
  await s.start()
  audio.selectProbes = () => ({ generation: 1, sequence: 42, session: 9 })
  await s.observe([id])
  const packet = { generation: 1, selection: 42, session: 9, frame: 512, frames: 2000, sampleRate: 48000, readings: [{ id, last: 2 }] }
  for (const wrong of [{ session: 8 }, { selection: 41 }, { generation: 2 }]) audio.send({ ...packet, ...wrong })
  assert.deepEqual(s.voltage(id), { status: 'unavailable' })
  audio.send(packet)
  assert.equal(s.voltage(id).last, 2)
  tick(251)
  assert.deepEqual(s.voltage(id), { status: 'unavailable' })
  audio.send({ ...packet, frame: 0 })
  assert.deepEqual(s.voltage(id), { status: 'unavailable' })
  audio.scope({ frame: 24000, samples: new Float32Array(2000) })
  audio.send({ ...packet, frame: 2512 })
  assert.deepEqual(s.voltage(id), { status: 'unavailable' })
  await s.panic()
  audio.send({ ...packet, frame: 1024 })
  assert.deepEqual(s.voltage(id), { status: 'unavailable' })
  s.stop()
  assert.deepEqual(s.voltage(id), { status: 'stopped' })
})

test('G7 edge scrolling during capture and pending acknowledgement keeps the newest camera', async () => {
  const { s, audio, storage } = setup()
  const g = s.begin({ kind: 'plug', address: 'tone.fold-cv' }, 5)
  s.camera('rack', { panX: 3, panY: 12, zoom: 1 })
  audio.wait = Promise.withResolvers()
  const pending = s.drop(g, 5, 'tone.bias-cv')
  const latest = { panX: 40, panY: 12, zoom: 2 }
  s.camera('rack', latest)
  audio.wait.resolve()
  await pending
  assert.deepEqual(s.state.active.layout.cameras.rack, latest)
  assert.equal(storage.writes.length, 1)
  await s.dispatch(undo)
  assert.deepEqual(s.state.active.layout.cameras.rack, latest)
})

test('G8 clearing a plug that normalizes B to a direct test source invalidates held contacts', async () => {
  const { s } = setup(voice)
  await s.dispatch({ type: 'movePlug', id: 'cable-3', oldEnd: 'motion.env', end: '@test.cc1' })
  await s.dispatch({ type: 'connect', start: 'split.b-in', end: 'motion.env' })
  await s.start()
  await s.noteOn(2, 60)
  await s.dispatch({ type: 'unplug', id: 'cable-9', oldEnd: 'split.b-in' })
  assert.equal(s.state.held.length, 0)
})

test('Upgrade a classic in place only after ACK, retain common values, IDs, bindings and guest bytes', async () => {
  const original = JSON.stringify(lesson.patch)
  const { s, storage, audio, plans } = setup(undefined, memory({ [oldKey]: original }))
  const upgrade = id => ({ type: 'upgrade', id, revision: 2 })
  await s.dispatch(tune(220))
  await s.dispatch({ type: 'macro', slot: 1, target: 'source.hz' })
  const before = s.state.active
  const stale = s.capture()
  const initial = [s.exportText(), s.state.undoDepth, storage.writes.length, plans.length]
  await s.lockCables(true)
  await assert.rejects(s.dispatch(upgrade('source')), code('LOCKED'))
  await s.lockCables(false)
  for (const invalid of [upgrade('tone'), { ...upgrade('motion'), revision: 4 }, { ...upgrade('motion'), revision: '3' }])
    await assert.rejects(s.dispatch(invalid), code('TUPLE'))
  assert.deepEqual([s.exportText(), s.state.undoDepth, storage.writes.length, plans.length], initial)
  audio.wait = Promise.withResolvers()
  const refused = s.dispatch(upgrade('source'))
  assert(s.state.pending)
  await assert.rejects(s.dispatch(upgrade('motion')))
  audio.wait.reject(Error('Refused'))
  await assert.rejects(refused, /Refused/)
  assert.deepEqual([s.exportText(), s.state.undoDepth, storage.writes.length], initial.slice(0, 3))
  audio.wait = null
  await s.dispatch(upgrade('source'))
  await assert.rejects(s.dispatch(upgrade('motion'), stale), code('STALE'))
  await assert.rejects(s.dispatch(upgrade('source')), code('TUPLE'))
  assert.equal(s.state.undoDepth, initial[1] + 1)
  assert.equal(storage.writes.length, initial[2] + 1)
  const expected = structuredClone(before)
  expected.sound.modules[0] = createInstance('source', 'tzdm-osc', 2)
  expected.sound.modules[0].params.hz = 220
  assert.deepEqual(s.state.active, expected)
  await s.dispatch(undo)
  assert.deepEqual(s.state.active, before)
  await s.dispatch(redo)
  assert.deepEqual(s.state.active, expected)
  await s.dispatch({ type: 'lock', id: 'motion', locked: true })
  await assert.rejects(s.dispatch(upgrade('motion')), code('LOCKED'))
  await s.dispatch(undo)
  await s.dispatch(upgrade('motion'))
  assert.equal(modules(s)[1].fixed.mode, 'asr')
  assert.deepEqual(modules(s)[1].params, before.sound.modules[1].params)
  assert.deepEqual(cables(s), before.sound.cables)
  assert.equal(storage.getItem(oldKey), original)
  assert.equal(setup(s.exportText()).s.exportText(), s.exportText())
})

test('A revision change releases affected strip owners, keeps unrelated contacts, never revives an old press', async () => {
  const { s } = setup(JSON.stringify(lesson.patch))
  await s.dispatch({ type: 'connect', start: '@test.gate', end: 'tone.bias-cv' })
  await s.dispatch({ type: 'add', code: 1, ...here })
  await s.start()
  await s.noteOn(5, 60)
  await s.dispatch({ type: 'upgrade', id: 'module-1', revision: 2 })
  assert.equal(s.state.held.length, 1)
  await s.dispatch({ type: 'upgrade', id: 'source', revision: 2 })
  assert.deepEqual(s.state.held, [])
  await s.dispatch(undo)
  assert.deepEqual(s.state.held, [])
})

test('The receiver revisions keep settings and cables, start neutral, and refuse a value between switch positions', async () => {
  const { s, audio, actions } = setup(voice)
  const patch = s.state.active
  const revisions = { 'tzdm-osc': 3, 'tzdm-ar': 3, 'tzdm-vcf': 2, 'tzdm-mix4': 2 }
  const added = { 'fm-depth': 0, pw: .5, 'pwm-depth': 0, 'sync-mode': 0, 'res-depth': 0, gain: 0, 'gain-depth': 0,
    level2: 0, level3: 0, level4: 0, depth2: 0, depth3: 0, depth4: 0, 'master-depth': 0 }
  const seen = new Set()
  for (const { id, model } of patch.sound.modules) {
    const revision = revisions[model]
    if (!revision) continue
    await s.dispatch({ type: 'upgrade', id, revision })
    const before = patch.sound.modules.find(m => m.id === id), after = modules(s).find(m => m.id === id)
    for (const [key, value] of Object.entries(after.params)) {
      if (Object.hasOwn(before.params, key)) assert.equal(value, before.params[key])
      else { assert.equal(value, added[key], key); seen.add(key) }
    }
  }
  assert.deepEqual(seen, new Set(Object.keys(added)))
  assert.deepEqual(cables(s), patch.sound.cables)
  assert.equal(s.state.active.sound.monitor, patch.sound.monitor)
  await s.dispatch({ type: 'connect', start: '@test.cc1', end: 'source.fm' })

  const mode = parameter(s.state.active, 'source', 'sync-mode')
  assert.deepEqual([adjust(mode, 0, .01, true), adjust(mode, 1, .01), adjust(mode, 1, -.3), adjust(mode, 0, -1)], [1, 1, 0, 0])
  await assert.rejects(s.dispatch(edit('source', 'sync-mode', .5)), code('RANGE'))
  await assert.rejects(s.dispatch(edit('source', 'sync-mode', 'hard')), code('RANGE'))
  await s.start()
  const g = s.begin({ kind: 'parameter', id: 'source', key: 'sync-mode' }, 1)
  await assert.rejects(s.preview(g, 1, .5), code('RANGE'))
  await s.preview(g, 1, 1)
  await s.drop(g, 1, 1)
  assert.deepEqual(actions.splice(0), [['source', 'sync-mode', 1], ['commit', 1]])
  assert.equal(modules(s)[0].params['sync-mode'], 1)
  audio.stop()
  const text = s.exportText()
  assert.equal(setup(text).s.exportText(), text)
})

test('A saved rack that this engine cannot play stays protected', () => {
  const { s } = setup(voice)
  const text = s.exportText()
  const storage = memory({ [storageKey]: text })
  const { audio } = setup(voice)
  const blocked = createSession({ storage, fallback: voice, audio: { ...audio, check() { throw Error('Unsupported') } } })
  assert.deepEqual(blocked.state.recovery, { key: storageKey, code: 'READ' })
  blocked.save()
  assert.equal(storage.getItem(storageKey), text)
})
