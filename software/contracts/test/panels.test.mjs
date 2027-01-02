import assert from 'node:assert/strict'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import test from 'node:test'
import { variants } from '../variants.mjs'
import { registry } from '../registry-v3.mjs'
import { descriptor, saveRack } from '@tzdm/contracts/rack-v3'
import { manifest, project, sources, fingerprints } from '../../panels/manifest.mjs'
import { build } from '../../engine/build.mjs'
import { compileRack } from '../../engine/compile-v2.mjs'
import voice from './vectors-v3/r02.json' with { type: 'json' }

const contracts = { variants, registry, descriptor }
const index = manifest(contracts)
const face = 'tzdm-fold-3u'
const panel = data => data.panels.find(p => p.id === face)
const jack = data => panel(data).parts.find(p => p.ref === 'J1')

test('all source parts, sparse slots and per-target bindings are stable by ref', () => {
  const data = sources()
  data.panels.reverse()
  for (const p of data.panels) p.parts.reverse()
  assert.equal(JSON.stringify(manifest(contracts, data)), JSON.stringify(index))
  const faces = Object.values(index.faces)
  assert.equal(faces.length, 20)
  assert.equal(new Set(faces.map(f => f.family)).size, 15)
  const entries = faces.flatMap(f => Object.values(f.capabilities))
  assert.equal(entries.length, 12)
  // The default build offers the eight codes of its engine. The option adds four.
  const offered = faces => Object.values(faces).flatMap(f => Object.values(f.capabilities))
    .filter(c => c.targets.playground).map(c => c.code).sort((a, b) => a - b)
  assert.deepEqual(offered(index.faces), [1, 2, 3, 4, 5, 6, 7, 8])
  assert.deepEqual(offered(manifest({ ...contracts, receivers: true }).faces), [1, 2, 3, 4, 5, 6, 7, 8, 13, 14, 15, 16])
  for (const f of faces) {
    for (const p of f.parts) {
      assert(p.state && p.reason && !p.enabled)
      assert(Object.isFrozen(p.motion.hit))
    }
    for (const c of Object.values(f.capabilities)) {
      assert.deepEqual(Object.keys(c.parts), f.parts.map(p => p.ref))
      for (const [group, slots] of Object.entries(c.slots)) {
        for (const [slot, id] of slots.entries()) {
          const matches = Object.values(c.parts).filter(p => p.enabled && p.group === group && p.slot === slot)
          assert.deepEqual(matches.map(p => p.id), id === null ? [] : [id])
        }
      }
      assert.equal(c.targets.rack, f.id === face)
      assert.equal(c.targets.metamodule, f.id === face)
    }
  }
  const byCode = code => entries.find(c => c.code === code).parts
  assert.equal(byCode(1).J1.enabled, false)
  assert.equal(byCode(4).J1.slot, 1)
  assert.equal(byCode(1).RV4.value, 0.5)
  assert.equal(byCode(2).SW1.value, 'loop')
  assert.equal(byCode(5).SW1.value, 'asr')
  assert.equal(byCode(5).SW2.value, 'linear')
  assert.equal(byCode(6).J5.spec.normalFrom, 'a-in')
  assert.equal(byCode(6).J1.spec.normalV, 0)
  assert.equal(index.faces['tzdm-scopes-3u'].parts.find(p => p.ref === 'J1').state, 'passive')
})

test('each exported part has a unique front SVG cutout within 0.01 mm', () => {
  for (const face of Object.values(index.faces)) {
    const svg = readFileSync(new URL('../../../doc/public' + face.asset.path, import.meta.url), 'utf8')
    const path = svg.match(/id="metal"[^>]* d="([^"]+)"/)[1]
    // The first polygon is the outline. Consume each matched hole just once.
    const centres = path.split('M').slice(2).map(polygon => {
      const coords = polygon.slice(0, -1).split(' ').map(Number)
      return [0, 1].map(axis => {
        const values = coords.filter((_, i) => i % 2 === axis)
        return (Math.min(...values) + Math.max(...values)) / 2
      })
    })
    const used = new Set()
    for (const { ref, x, y } of face.parts) {
      const matches = centres.filter(([a, b]) => Math.hypot(a - x, b - y) < 0.01)
      assert.equal(matches.length, 1, face.id + '.' + ref)
      assert(!used.has(matches[0]))
      used.add(matches[0])
    }
  }
})

test('package resolves the public rack-v3 entry and keeps v3 internals private', async () => {
  for (const entry of ['lesson', 'voice-lesson', 'models', 'variants', 'patch', 'rack-v2', 'registry-v2', 'rack-v3']) {
    assert.equal(await import('@tzdm/contracts/' + entry), await import('../' + entry + '.mjs'))
  }
  for (const name of ['commands', 'document', 'layout', 'legacy', 'wire']) {
    for (const suffix of ['', '.mjs']) {
      await assert.rejects(import('@tzdm/contracts/v3/' + name + suffix), { code: 'ERR_PACKAGE_PATH_NOT_EXPORTED' })
    }
  }
})

test('refuse drift including disabled parts and coordinated but unreviewed source changes', () => {
  for (const mutate of [
    d => { jack(d).x++ },
    d => { jack(d).x = -1 },
    d => { jack(d).ref = 'J99' },
    d => { panel(d).parts.push(jack(d)) },
    d => { panel(d).parts.pop() },
    d => { panel(d).parts.find(p => p.kind === 'slider').sideways = true },
    d => { d.signals['tzdm-fold'].jacks.IN.direction = 'out' },
    d => { d.signals['tzdm-scopes'].jacks['IN 1'].direction = 'in' },
    d => { d.assets[face] = '0'.repeat(64) },
    d => { d.hub[0].commit = '0'.repeat(40) },
    d => { d.host['tzdm-fold'].params.pop() },
    d => { d.panels.find(p => p.module === 'tzdm-noise').parts[0].y++ },
    d => { d.panels.find(p => p.module === 'tzdm-noise').parts.pop() },
  ]) {
    const data = sources()
    mutate(data)
    assert.throws(() => manifest(contracts, data), assert.AssertionError)
  }
  const changed = structuredClone(contracts)
  for (const entries of [changed.registry, changed.descriptor.registry])
    entries.find(e => e.code === 6).model.ports['b-in'].normalFrom = 'b-in'
  assert.throws(() => manifest(changed), /Unreviewed panel change/)
})

function moved() {
  const data = sources()
  const changed = structuredClone(contracts)
  jack(data).x++
  changed.registry.find(e => e.code === 3).variant.panel.bindings.in.x++
  assert.throws(() => manifest(changed, data), /Unreviewed panel change/)
  return project(changed, data)
}

// Exercise a synthetic reviewed candidate through the existing R02 ABI.
// Resolve cable ends and automation via stable IDs from each projection.
function replay(view) {
  const rack = structuredClone(voice)
  rack.bindings.macros.push({ slot: 1, target: 'tone.fold' })
  const resolve = address => {
    if (address.startsWith('@test.')) return address
    const [instance, id] = address.split('.')
    const module = rack.sound.modules.find(m => m.id === instance)
    const entry = Object.values(view.faces[module.variant].capabilities).find(c =>
      Object.entries(c.tuple).every(([k, v]) => module[k] === v))
    const part = Object.values(entry.parts).find(p => p.enabled && p.id === id)
    return instance + '.' + entry.slots[part.group][part.slot]
  }
  for (const cable of rack.sound.cables) {
    cable.from = resolve(cable.from)
    cable.to = resolve(cable.to)
  }
  rack.bindings.macros[0].target = resolve(rack.bindings.macros[0].target)
  const sound = { ...rack.sound, cables: rack.sound.cables.map(({ from, to }) => ({ from, to })) }
  return { bytes: saveRack(rack), plan: compileRack({ format: rack.format, version: 2, sound }, 1) }
}

test('moving only a plug anchor preserves tuple, slots, cable IDs, macro and plan bytes', () => {
  const candidate = moved()
  const input = view => view.faces[face].parts.find(p => p.ref === 'J1')
  assert.equal(input(candidate).x, input(index).x + 1)
  assert.deepEqual(candidate.faces[face].capabilities, index.faces[face].capabilities)
  assert.notDeepEqual(fingerprints(candidate), fingerprints(index))
  assert.deepEqual(replay(candidate), replay(index))
})

test('moved anchor gives identical non-silent R02 samples', {
  skip: process.env.ZIG ? false : 'Set ZIG to Zig 0.14.1 for the R02 Wasm replay',
}, t => {
  const temp = mkdtempSync(join(tmpdir(), 'panel-replay-'))
  t.after(() => rmSync(temp, { recursive: true }))
  const path = join(temp, 'engine.wasm')
  build('wasm', path)
  const module = new WebAssembly.Module(readFileSync(path))
  function render(view) {
    const api = new WebAssembly.Instance(module).exports
    const e = api.tzdm_create(48000)
    const ptr = api.tzdm_plan_buffer(e)
    new Uint8Array(api.memory.buffer, ptr, 3088).set(replay(view).plan)
    assert.equal(api.tzdm_stage(e, ptr), 0)
    assert.equal(api.tzdm_note_on(e, 1, 0, 0, 60, 100), 0)
    assert.equal(api.tzdm_render(e, 2048), 0)
    const samples = new Float64Array(api.memory.buffer, api.tzdm_volts(e), 2048).slice()
    assert(samples.every(Number.isFinite) && samples.some(v => v !== 0))
    api.tzdm_destroy(e)
    return samples
  }
  assert.deepEqual(render(moved()), render(index))
})
