import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { studies, faults } from '../../contracts/test/fixtures.mjs'
import { createInstance, migrateStudy } from '../../contracts/rack-v2.mjs'
import { lesson } from '../../contracts/lesson.mjs'
import { voiceLesson } from '../../contracts/voice-lesson.mjs'
import { connect, descriptor, openPatch, saveRack, PatchError } from '../../contracts/rack-v3.mjs'
import { compilePhysicalRack } from '../../engine/compile-v3.mjs'
import { compileRack } from '../../engine/compile-v2.mjs'

const corpus = new URL('../../contracts/test/vectors-v3/', import.meta.url)
const vector = file => readFileSync(new URL(file, corpus))
const physical = data => structuredClone(openPatch(JSON.stringify(data)).rack)
const rack = (modules, cables = [], monitor = null) => ({
  format: 'tzdm.rack', version: 2, sound: { modules, cables, monitor },
})

export function testCodec(client) {
  execFileSync('sha256sum', ['--quiet', '-c', 'SHA256SUMS'], { cwd: corpus })
  let accepted = 0, legacy = 0, rejected = 0
  let queue = []
  function flush() {
    const input = Buffer.concat(queue.flatMap(({ raw }) => {
      const n = Buffer.alloc(4)
      n.writeUInt32LE(raw.length)
      return [n, raw]
    }))
    const output = execFileSync(client, { input, maxBuffer: 2 ** 24 })
    let offset = 0
    function read() {
      const n = output.readUInt32LE(offset)
      offset += 4
      const bytes = output.subarray(offset, offset + n)
      offset += n
      return bytes
    }
    for (const { label, mode, detail, plan } of queue) {
      assert.equal(read().toString(), mode, label)
      const actual = read()
      if (mode === 'legacy') assert.deepEqual(JSON.parse(actual), detail, label)
      else assert.equal(actual.toString(), detail, label)
      if (plan) assert.deepEqual(read(), Buffer.from(plan), label)
    }
    assert.equal(offset, output.length)
    queue = []
  }
  function replay(label, data, fixture = {}) {
    const raw = Buffer.isBuffer(data) ? data : Buffer.from(typeof data === 'string' ? data : JSON.stringify(data))
    let result
    try {
      const { mode, rack, conflicts } = openPatch(raw)
      assert(!fixture.code)
      if (mode === 'legacy') {
        if (fixture.conflicts) assert.deepEqual(conflicts, fixture.conflicts)
        result = { mode, detail: conflicts, plan: compileRack(rack, 37) }
        legacy++
      } else {
        const detail = saveRack(rack)
        if (fixture.file) assert.equal(detail, vector(fixture.file).toString())
        result = { mode, detail, plan: compilePhysicalRack(rack, 37) }
        accepted++
      }
    } catch (e) {
      if (!(e instanceof PatchError)) throw e
      if (fixture.id) assert.deepEqual([e.code, e.path], [fixture.code, fixture.path])
      result = { mode: e.code, detail: e.path }
      rejected++
    }
    queue.push({ label, raw, ...result })
    if (queue.length === 128) flush()
  }
  for (const c of JSON.parse(vector('cases.json')))
    replay(c.id, c.hex ? Buffer.from(c.hex, 'hex') : c.text, c)
  for (const { patch } of studies()) replay('study', patch)
  for (const patch of faults()) replay('study fault', patch)
  for (const version of [1, 2]) replay('empty', { ...rack([]), version })
  const v1 = migrateStudy(lesson.patch)
  v1.sound.modules.reverse()
  v1.sound.modules.push(createInstance('cable-1', 'tzdm-fold', 1))
  v1.sound.cables.push({ from: 'tone.out', to: 'cable-1.in' }, { from: 'cable-1.out', to: 'tone.bias-cv' })
  v1.view = { panX: -2.5, panY: 16384, zoom: 0.125, positions: [{ id: 'source', x: 0, y: 0 }] }
  v1.bindings = [{ kind: 'macro', id: 'm', target: 'tone.bias' }, { kind: 'device', id: 'd', target: 'source.hz' }]
  replay('old camera, cycle and collision', v1)
  v1.sound.cables.push({ from: 'tone.out', to: 'cable-1.fold-cv' })
  replay('ABI 1 legacy branch', v1)
  const voice = structuredClone(voiceLesson.patch)
  voice.sound.cables.push({ from: 'motion.env', to: 'tone.fold-cv' }, { from: '@test.gate', to: 'tone.bias-cv' })
  replay('module and test branches', voice)
  const doc = physical(voiceLesson.patch)
  for (const input of [lesson.patch, v1, voice, doc]) {
    const bytes = JSON.stringify(input).padEnd(input.version === 3 ? 131072 : 32768)
    replay('cap', bytes)
    replay('over cap', bytes + ' ')
  }
  for (const raw of ['\ufeff{}', '\0', ' '.repeat(8), '{"a":1,}', '{"😀":1,"\\ud83d\\ude00":1}',
    '{"é":1,"\\u00e9":2}', '{"a":?,"a":3}', '?' + '['.repeat(33), '[[1e]]', '[00]', '[1.]', '["\\u00#1"]', '[+8]', '{}[]',
    ...['80', 'eda080', 'f4908080', 'c080', 'f08f8080', 'ee91'].map(hex => Buffer.from(hex, 'hex'))])
    replay('raw grammar', raw)
  for (const n of [-0, -5e-324, 1e-7, 1e-6, 0.0000010000000000000002, 1.2345678901234567, 16384]) {
    doc.layout.cameras.diagram.panX = n
    replay('decimal', doc)
  }
  for (const n of ['-0', '-1e-9999', '9e9999']) replay('exponent', JSON.stringify(doc).replace('"bias":0', '"bias":' + n))
  for (const mutate of [
    d => { d.sound.monitor = 'source.pitch' },
    d => { d.sound.monitor = '@test.pitch' },
    d => { d.sound.modules[1].fixed.mode = 'loop' },
    d => { d.sound.modules[1].id = 'SOURCE' },
    d => { d.sound.modules[1].variantRevision++ },
    d => { d.sound.modules[1].dspRevision++ },
    d => { d.sound.modules[0].params.hz = null },
    d => { d.sound.cables[2].from = 'motion.eoc' },
    d => { d.sound.cables[0].id = 'source' },
    d => { d.sound.cables.push(d.sound.cables[0]) },
    d => { d.layout.rack.placements[1].left-- },
    d => { d.layout.rack.placements[0].locked = 0 },
    d => { d.layout.diagram.positions.pop() },
    d => { d.layout.cameras.diagram.zoom = 0 },
    d => { d.bindings.legacy.push({ kind: 'device', id: 'old', target: null, orphan: 'gone.hz' }) },
    d => { d.bindings.macros.push({ slot: 1, target: 'tone.bias' }, { slot: 1, target: 'source.hz' }) },
    d => { d.bindings.macros.push({ slot: 1, target: 'gone.hz' }) },
    d => { d.bindings.macros.push({ slot: 1, target: null, orphan: 'source.hz' }) },
    d => { d.bindings.macros.push({ slot: 1, target: null, orphan: 'cable-1.hz' }) },
    d => { d.bindings.macros.push({ slot: 1, target: null, orphan: 'gone.nope' }) },
  ]) {
    const candidate = structuredClone(doc)
    mutate(candidate)
    replay(String(mutate), candidate)
  }
  const many = Array.from({ length: 32 }, (_, i) => createInstance(('node' + i).padEnd(48, 'x'),
    i < 8 ? 'tzdm-b-mult' : 'tzdm-fold', 1))
  const max = physical(rack(many))
  const addresses = group => many.flatMap(m => descriptor.registry.find(t => t.variant.model === m.model)
    .slots[group].filter(Boolean).map(k => m.id + '.' + k))
  const outputs = addresses('outputs'), params = addresses('params')
  max.sound.cables = addresses('inputs').slice(0, 64).map((to, i) =>
    ({ from: outputs[i], to, id: ('edge' + i).padEnd(48, 'x') }))
  max.bindings.legacy = params.slice(0, 32).map((target, i) => ({ target, kind: 'device', id: 'b' + i }))
  max.bindings.macros = params.slice(32, 40).map((target, i) => ({ target, slot: i + 1 }))
  max.layout.rack.rows = many.map((m, i) => ({ id: 'row' + i, u: 3, hp: 512 }))
  max.layout.rack.placements.forEach((p, i) => { p.row = 'row' + i })
  replay('all capacities', saveRack(max))
  for (const list of [max.sound.modules, max.sound.cables, max.layout.rack.rows, max.bindings.legacy, max.bindings.macros]) {
    list.push(list[0])
    replay('capacity refusal', max)
    list.pop()
  }
  flush()
  assert.deepEqual([accepted, legacy, rejected], [32, 5, 80])
  console.log('PASS G1 native import, canonical replay twice and plan bytes', { accepted, legacy, rejected })

  // Sweep the address limit in JS code units with raw, escaped, paired and
  // lone surrogates. Also check which fault wins over slot and ID errors.
  const symbols = ['é', 'ß', 'λ', '中', 'ࠀ', 'ａ', '😀', '𐐀', '𐀀', '🧩', 'e\u0301',
    '\ud800', '\udc00', '\udfff', '\udbff', '\u0000', '\uffff']
  const counts = [1, 2, 3, 4, 5, 8, 10, 15, 16, 22, 23, 24, 25, 30, 31, 32, 33, 44,
    45, 46, 47, 48, 49, 92, 93, 94, 95, 96, 97]
  const original = JSON.parse(vector('r02.json'))
  const beforeUnicode = rejected
  for (const symbol of symbols) for (const count of counts) {
    const token = symbol.repeat(count)
    const address = token + '.hz'
    const name = JSON.stringify(symbol) + ' × ' + count
    const target = { target: address }
    const orphan = { target: null, orphan: address }
    const tests = [
      { slot: 1, ...target }, { slot: 1, ...orphan },
      { slot: 0, ...target }, { slot: 9, ...orphan },
      { slot: 1, target: 'source.' + token },
      { slot: 1, target: null, orphan: 'gone.' + token },
      { slot: 1, target: token + '.hz.extra' },
      { slot: 1, target: 'source.hz', orphan: address },
      { slot: 1, target: token },
      { id: 'a', kind: 'device', ...target }, { id: 'a', kind: 'macro', ...orphan },
      { id: '0', kind: 'macro', ...target }, { id: '0', kind: 'bad', ...orphan },
      { id: 'a', kind: 'device', target: 'source.' + token },
      { id: 'a', kind: 'device', target: null, orphan: 'gone.' + token },
    ]
    for (const [i, item] of tests.entries()) {
      const field = 'slot' in item ? 'macros' : 'legacy'
      const bindings = { legacy: [], macros: [], [field]: [item] }
      let raw = JSON.stringify({ ...original, bindings })
      if (i % 3 === 2) raw = raw.replace(/[^\x00-\x7f]/g,
        c => '\\u' + c.charCodeAt(0).toString(16).padStart(4, '0'))
      replay(name + ' case ' + i, raw)
    }
  }
  flush()
  assert.equal(rejected - beforeUnicode, 7395)
  console.log('PASS 7395 Unicode binding diagnostics including paths and error priority')

  const modules = [], origins = Object.keys(descriptor.sources), inputs = []
  for (const { code, model, variant } of descriptor.registry) for (const id of ['a' + code, 'b' + code]) {
    modules.push(createInstance(id, variant.model, model.revision))
    for (const [port, spec] of Object.entries(model.ports))
      (spec.direction === 'in' ? inputs : origins).push(id + '.' + port)
  }
  const base = physical(rack(modules, [], 'a4.tri'))
  let pairs = 0, self = 0
  for (const from of origins) for (const to of inputs) {
    const next = connect(base, from, to)
    replay('forward', next)
    replay('reverse', connect(base, to, from))
    const bad = structuredClone(next)
    bad.sound.cables.push({ from, to: inputs.find(x => x !== to), id: 'bad' })
    replay('occupied OUT', bad)
    bad.sound.cables[1] = { from: origins.find(x => x !== from), to, id: 'bad' }
    replay('occupied IN', bad)
    pairs++
    if (from.split('.')[0] === to.split('.')[0]) self++
  }
  flush()
  assert.deepEqual([pairs, self], [924, 48])
  console.log('PASS G2 native plans and diagnostics', { pairs, self, starts: 2 * pairs, refusals: 2 * pairs })
}
