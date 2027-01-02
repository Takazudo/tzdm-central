// The receiver revisions inside the private ABI 3 build. Called by wide-test.mjs.
import assert from 'node:assert/strict'
import { receivers } from '../contracts/receivers.mjs'
import { registry } from '../contracts/registry-v2.mjs'
import { createInstance, registry as extended } from '../contracts/registry-v3.mjs'
import { connect, descriptor } from '../contracts/rack-v3.mjs'
import { compileReceiverRack, receiverRuntime } from './compile-receivers.mjs'
import { compilePhysicalRack } from './compile-v3.mjs'
import { code, units } from '../dsp/receiver-units.mjs'

const input = (node, slot) => 261 + node * 12 + slot
const output = (node, slot = 0) => 1 + node * 8 + slot
const features = 2
const old = Object.fromEntries(receivers.map(r =>
  [r.model, registry.find(e => e.variant.model === r.model && e.model.revision === r.from)]))
const specs = ({ model, params }) => ({ ...old[model].model.params,
  ...Object.fromEntries(Object.entries(params).map(([id, { spec }]) => [id, spec])) })
const defaults = r => Object.fromEntries(Object.entries(specs(r)).map(([id, s]) => [id, s.type === 'choice' ? 0 : s.default]))
const pack = (r, values = {}) => r.slots.params.map(id => id ? { ...defaults(r), ...values }[id] : 0)
const byName = Object.fromEntries(receivers.map(r => [r.model.slice(5), r]))

function pairs({ encode, plan }) {
  const modules = [], ins = [], outs = [257, 258, 259, 260], holes = []
  const add = (model, slots, params) => {
    const i = modules.push({ id: 'n' + modules.length, model, params }) - 1
    for (let j = 0; j < 12; ++j) (slots.inputs[j] ? ins : holes).push(input(i, j))
    for (let j = 0; j < 8; ++j) (slots.outputs[j] ? outs : holes).push(output(i, j))
  }
  for (const { code, slots, model } of registry) add(code, slots, slots.params.map(id => id ? model.params[id].default : 0))
  for (const r of receivers) add(code[r.model], r.slots, pack(r))
  const image = { modules, generation: 1, features }
  for (const from of outs) for (const to of ins)
    for (const pair of [[from, to], [to, from]]) plan('V', encode({ ...image, connections: [pair] }))
  for (const hole of holes) {
    assert.throws(() => encode({ ...image, connections: [[hole, hole < 257 ? ins[0] : 257]] }), /rejected/)
    if (hole < 257) assert.throws(() => encode({ ...image, connections: [], monitor: hole }), /rejected/)
  }
  console.log('PASS receiver slots,', outs.length * ins.length, 'pairs in both orientations,', holes.length, 'holes refused')
}

// Every tuple twice, from a saved v3 document to an image that the engine takes.
function documents({ encode, plan }) {
  const modules = extended.flatMap(({ variant, model, code }) => ['a', 'b'].map(id => createInstance(id + code, variant.model, model.revision)))
  const camera = { panX: 0, panY: 0, zoom: 1 }
  const rack = {
    format: 'tzdm.rack', version: 3, sound: { modules, cables: [], monitor: 'a13.saw' }, bindings: { macros: [], legacy: [] },
    layout: { cameras: { rack: camera, diagram: camera }, diagram: { positions: modules.map(({ id }, i) => ({ id, x: i, y: 0 })) },
      rack: { rows: [{ id: 'row-1', u: 3, hp: 512 }], placements: modules.map(({ id }, i) => ({ id, row: 'row-1', left: i * 10, locked: false })) } },
  }
  const outs = Object.entries(descriptor.sources).map(([id, { address }]) => [id, address]), ins = []
  modules.forEach((m, i) => {
    const { slots } = extended[Math.floor(i / 2)]
    slots.outputs.forEach((id, j) => { if (id) outs.push([m.id + '.' + id, output(i, j)]) })
    slots.inputs.forEach((id, j) => { if (id) ins.push([m.id + '.' + id, input(i, j)]) })
  })
  assert.deepEqual([outs.length, ins.length], [58, 62])
  const plans = modules.map((m, i) => {
    const { code, slots } = extended[Math.floor(i / 2)]
    return { id: m.id, model: code, params: slots.params.map(id => id ? m.params[id] : 0) }
  })
  const monitor = output(modules.findIndex(m => m.id === 'a13'), 2)
  for (const [from, a] of outs) for (const [to, b] of ins) {
    const image = compileReceiverRack(connect(rack, from, to), 7)
    assert.deepEqual(compileReceiverRack(connect(rack, to, from), 7), image)
    assert.deepEqual(image, encode({ modules: plans, connections: [[a, b]], monitor, generation: 7, features }))
    plan('V', image)
  }
  for (const [id, at] of [...outs, ...ins]) assert.equal(receiverRuntime.probeAddress(modules, id), at)
  for (const id of ['a13.ramp', 'a14.bip', 'a15.hp', 'a13', 'c1.sin', '@test.clock', 'a13.fm.x'])
    assert.throws(() => receiverRuntime.probeAddress(modules, id), RangeError)
  assert.throws(() => compilePhysicalRack(rack, 1), /Unsupported model/)
  const old = { ...rack, sound: { modules: modules.slice(0, 2), cables: [], monitor: null },
    layout: { ...rack.layout, diagram: { positions: rack.layout.diagram.positions.slice(0, 2) },
      rack: { ...rack.layout.rack, placements: rack.layout.rack.placements.slice(0, 2) } } }
  assert.equal(new DataView(compileReceiverRack(old, 1).buffer).getUint32(24, true), 0)
  console.log('PASS v3 documents on ABI 3,', outs.length * ins.length, 'pairs from either end, ABI 2 refuses the new tuples')
}

function refused({ encode, plan, command, render }) {
  const osc = byName.osc, mode = osc.slots.params.indexOf('sync-mode')
  const make = (params, extra = {}) => ({ modules: [{ id: 'osc', model: 13, params }], connections: [], monitor: 1, generation: 1, features, ...extra })
  const good = encode(make(pack(osc)))
  const poke = (offset, write) => {
    const bad = good.slice()
    write(new DataView(bad.buffer), offset)
    for (const op of ['V', 'X', 'M']) plan(op, bad, 1)
  }
  for (const bits of [0, 1, 3, 4, 0x10000]) poke(24, (v, at) => v.setUint32(at, bits, true))
  for (const model of [0, 9, 10, 11, 12, 17, 0xf001]) poke(80, (v, at) => v.setUint32(at, model, true))
  for (const r of receivers) {
    const params = pack(r)
    for (let slot = 0; slot < 12; ++slot) {
      const spec = specs(r)[r.slots.params[slot]]
      const bad = !spec ? [1, -0] : spec.type === 'choice' ? [0.5, 2, -1, NaN] : [spec.min - 0.01, spec.max + 0.01, NaN, Infinity]
      for (const value of bad) poke(0, v => {
        v.setUint32(80, code[r.model], true)
        for (let k = 0; k < 12; ++k) v.setFloat64(88 + 8 * k, k === slot ? value : params[k] ?? 0, true)
      })
    }
  }
  plan('X', good)
  render(1)
  for (const value of [0.5, 2, -1, NaN]) {
    command('K', 1, 1, 0, 0, mode, value)
    command('T', 1, 1, 0, mode, value)
  }
  command('K', 1, 1, 0, 0, 1, 0)
  command('K', 0, 1, 0, 0, mode, 1)
  command('T', 0, 1, 0, mode, 0)
}

// With the new jacks empty, each revision repeats the one before it bit by bit.
function unchanged(rate, { encode, plan, render }) {
  const source = { id: 'source', model: 4, params: [330, 0, 0, 0] }, slow = { id: 'slow', model: 4, params: [55, 0, 0, 0] }
  for (const r of receivers) {
    const { code: before, slots, model } = old[r.model]
    const values = Object.fromEntries(Object.entries(model.params).map(([id, s]) => [id, s.min + 0.6 * (s.max - s.min)]))
    const params = slots.params.map(id => id ? values[id] : 0)
    const connections = slots.inputs.flatMap((id, j) => id ? [[output(j % 2, 1), input(2, j)]] : [])
    for (const port of slots.outputs.keys()) {
      if (!slots.outputs[port]) continue
      const traces = [[before, params], [code[r.model], pack(r, values)]].map(([model, params], i) => {
        plan('X', encode({ modules: [source, slow, { id: 'unit', model, params }], connections, monitor: output(2, port), generation: ++generation, features }))
        return Array.from({ length: 4 }, () => [...render(2048).raw]).flat()
      })
      const at = traces[0].findIndex((v, i) => !Object.is(v, traces[1][i]))
      assert.equal(at, -1, [r.model, rate, 'frame', at, traces[0][at], traces[1][at]].join(' '))
      assert(traces[0].some(v => v !== traces[0][0]), r.model)
    }
  }
}
let generation = 0

// All 14 inputs and the jacks before them, in one patch without a loop. The
// reference laws run the same graph with one frame of delay per cable.
const patch = {
  modules: [
    ['lfo', 'osc', { hz: 55, pw: 0.3 }], ['car', 'osc', { hz: 330, 'fm-depth': 0.7, pw: 0.4, 'pwm-depth': -0.6, 'sync-mode': 1 }],
    ['ar', 'ar', { rise: 0.02, fall: 0.03 }], ['vcf', 'vcf', { res: 0.2, 'res-depth': 0.8, gain: 0.1, 'gain-depth': 0.9 }],
    ['mod', 'osc', { hz: 97 }], ['two', 'vcf', { freq: 0.6, gain: 0.5 }], ['env', 'ar', { rise: 0.05, fall: 0.01 }],
    ['mix', 'mix4', { level1: 0.2, level2: 0.5, level3: 0.3, level4: 0.9, depth: 0.5, depth2: -0.8, depth3: 1, depth4: -1, master: 0.6, 'master-depth': 0.4 }],
  ],
  cables: ['@test.pitch car.pitch', 'lfo.sin car.fm', 'lfo.tri car.pwm', 'mod.pul car.sync', '@test.gate ar.sig',
    'mod.tri ar.rise-cv', 'mod.sin ar.fall-cv', 'car.saw vcf.in', 'lfo.saw vcf.res-cv', 'ar.env vcf.gain-cv',
    'car.tri two.in', 'lfo.pul env.sig', 'vcf.lp mix.in1', 'vcf.out mix.in2', 'two.out mix.in3', 'two.lp mix.in4',
    'mod.saw mix.cv1', 'car.pul mix.cv2', 'env.env mix.cv3', '@test.cc1 mix.cv4', 'car.sin mix.master-cv'],
}
const covered = new Set(patch.cables.map(c => c.split(' ')[1].split('.')).map(([id, key]) =>
  patch.modules.find(m => m[0] === id)[1] + '.' + key))
assert(receivers.every(r => Object.keys(r.inputs).every(id => covered.has(r.model.slice(5) + '.' + id))))
const strip = ['@test.pitch', '@test.gate', '@test.velocity', '@test.cc1']

function address(at) {
  if (at.startsWith('@')) return 257 + strip.indexOf(at)
  const [id, key] = at.split('.'), n = patch.modules.findIndex(m => m[0] === id)
  const { slots } = byName[patch.modules[n][1]]
  return slots.inputs.includes(key) ? input(n, slots.inputs.indexOf(key)) : output(n, slots.outputs.indexOf(key))
}

function graph(rate, { encode, plan, command, render, select, read }) {
  const nodes = patch.modules.map(([id, name, values]) => {
    const r = byName[name]
    const wires = patch.cables.map(c => c.split(' ')).filter(c => c[1].startsWith(id + '.')).map(([from, to]) => [from, to.split('.')[1]])
    return { id, r, step: units[r.model](rate), params: { ...defaults(r), ...values },
      empty: Object.fromEntries(r.slots.inputs.filter(Boolean).map(key => [key, null])), wires }
  })
  const modules = nodes.map(({ id, r, params }) => ({ id, model: code[r.model], params: pack(r, params) }))
  const connections = patch.cables.map(c => c.split(' ').map(address))
  const watched = ['mix.out', 'car.sin', 'car.pul', 'ar.env', 'vcf.lp', 'vcf.out', 'two.out', 'env.env']
  plan('X', encode({ modules, connections, monitor: address('mix.out'), generation: 1, features }))
  render(1)
  // One reading per render shows each watched output at the block's last frame.
  select(1, watched.map(address))
  let last = Object.fromEntries(strip.map(id => [id, 0])), held = { ...last }, worst = 0, frame = 0
  function next() {
    const now = { ...held }
    for (const { id, r, step, params, empty, wires } of nodes) {
      const jacks = { ...empty }
      for (const [from, to] of wires) jacks[to] = last[from] ?? 0
      step(params, jacks).forEach((v, k) => { now[id + '.' + r.slots.outputs[k]] = v })
    }
    last = now
    return now
  }
  next()
  command('N', 0, 1, 0, 0, 67, 90)
  command('C', 0, 1, 0, 80)
  held = { '@test.pitch': 7 / 12, '@test.gate': 5, '@test.velocity': 90 * 5 / 127, '@test.cc1': 80 * 5 / 127 }
  const near = (got, want, id) => {
    const delta = Math.abs(got - want)
    if (!(delta <= 1e-8)) assert.fail([id, rate, 'frame', frame, got, want].join(' '))
    worst = Math.max(worst, delta)
  }
  const range = Object.fromEntries(watched.map(id => [id, [Infinity, -Infinity]]))
  const blocks = [...Array(64).fill(1), 64, 128, 192, 257, 512, 2048, 2048, 2048, 2048]
  for (const [n, size] of blocks.entries()) {
    if (n === blocks.length - 2) {
      command('F', 0, 1, 0, 0, 67)
      held['@test.gate'] = 0
    }
    const { raw } = render(size)
    for (const v of raw) {
      next()
      near(v, last['mix.out'], 'mix.out')
      for (const id of watched) range[id] = [Math.min(range[id][0], last[id]), Math.max(range[id][1], last[id])]
      ++frame
    }
    const taps = read()
    watched.forEach((id, k) => near(taps[k].last, last[id], id))
  }
  for (const [id, [lo, hi]] of Object.entries(range)) assert(hi - lo > 0.1, id + ' ' + [lo, hi])
  return worst
}

// SIG and SYNC report the receiver's own threshold. Panic and reset clear it,
// an edit that only moves the modules keeps it.
function state({ encode, plan, command, render, select, read }) {
  const modules = [{ id: 'osc', model: 13, params: pack(byName.osc, { 'sync-mode': 1 }) }, { id: 'ar', model: 14, params: pack(byName.ar, { rise: 0.01 }) }]
  const image = (generation, flip) => {
    const at = id => flip ? Number(id === 'osc') : Number(id === 'ar')
    return encode({ modules: flip ? modules.toReversed() : modules, generation, features, monitor: output(at('ar')),
      connections: [[258, input(at('ar'), 1)], [257, input(at('osc'), 1)], [260, input(at('osc'), 4)]] })
  }
  const flags = () => read().slice(0, 5).map(t => t.flags)
  plan('X', image(1))
  render(1)
  select(1, [input(1, 1), input(0, 4), input(1, 2), input(0, 2), input(0, 1)])
  command('N', 0, 1, 0, 0, 60, 127)
  command('C', 0, 1, 0, 127)
  render(300)
  assert.deepEqual(flags(), [25, 25, 2, 2, 1])
  // Below 2 V and above 0.5 V holds SYNC armed high. 0.5 V and less releases it.
  command('C', 0, 1, 0, 20)
  render(8)
  assert.equal(flags()[1], 25)
  command('C', 0, 1, 0, 12)
  render(8)
  assert.equal(flags()[1], 9)
  const before = render(1).raw[0]
  assert(before > 4)
  plan('M', image(2, true))
  const after = render(1).raw[0]
  assert(after > before && after - before < 0.1)
  command('P', 0)
  command('U', 0, 2)
  assert(render(64).raw.every(v => v === 0))
}

// 32 nodes and 64 cables of the largest revisions stay finite and bounded.
function full({ encode, plan, render }) {
  const names = Array.from({ length: 32 }, (_, i) => receivers[i % 4])
  const modules = names.map((r, i) => ({ id: 'n' + i, model: code[r.model],
    params: pack(r, Object.fromEntries(Object.entries(specs(r)).map(([id, s]) => [id, s.type === 'choice' ? 1 : s.max]))) }))
  const ins = names.flatMap((r, i) => r.slots.inputs.flatMap((id, j) => id ? [input(i, j)] : []))
  const outs = names.flatMap((r, i) => r.slots.outputs.flatMap((id, j) => id ? [output(i, j)] : []))
  assert(outs.length >= 64)
  const connections = Array.from({ length: 64 }, (_, i) => [outs[i], ins[(i * 37) % ins.length]])
  plan('X', encode({ modules, connections, monitor: outs.at(-1), generation: 1, features }))
  for (let i = 0; i < 8; ++i) assert(render(2048).raw.every(v => Math.abs(v) <= 12))
}

export function testReceivers(runtime, replay, { allPairs, matrix, plain }) {
  const image = { modules: [{ id: 'osc', model: 13, params: pack(byName.osc) }], connections: [], generation: 1, features }
  replay(plain, 48000, ({ encode }) => assert.throws(() => encode(image), /Unsupported wide target/))
  replay(runtime, 48000, allPairs)
  matrix(runtime)
  for (const check of [pairs, documents, refused, state, full]) replay(runtime, 48000, check)
  const worst = []
  for (const rate of [8000, 44100, 48000, 96000, 384000]) {
    generation = 0
    replay(runtime, rate, api => unchanged(rate, api))
    replay(runtime, rate, api => worst.push(graph(rate, api)))
  }
  console.log('PASS 14 inputs in native and Wasm against the reference, max difference', Math.max(...worst),
    'V, earlier revisions bit-exact with the new jacks empty, state, panic and 32 nodes / 64 cables')
}
