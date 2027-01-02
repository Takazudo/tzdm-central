import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import { descriptor } from '../contracts/rack-v3.mjs'
import { registry } from '../contracts/registry-v2.mjs'
import { registry as extended } from '../contracts/registry-v3.mjs'
import { variants } from '../contracts/variants.mjs'
import { manifest } from '../panels/manifest.mjs'
import { compilePhysicalRack } from './compile-v3.mjs'
import { buildWide, receivers } from './wide-build.mjs'
import { testReceivers } from './receiver-test.mjs'
import { compileWideRack, encodeWide } from './compile-wide.mjs'

const size = 5408, edge = 32 + 32 * 152
const sparse = 0xf001, quartet = 0xf002, dual = 0xf003, observer = 0xf004
const input = (node, slot = 0) => 261 + node * 12 + slot
const contact = (node, slot = 0) => 645 + node * 8 + slot
const output = (node, slot = 0) => 1 + node * 8 + slot
const node = (model, i, params = []) => ({ id: 'n' + i, model, params })
const wide = (i, v = 0) => node(sparse, i, [...Array(11).fill(0), v])
const fixture = (modules, connections, monitor = 0, generation = 1) =>
  ({ generation, modules, connections, monitor, features: 1 })
const vector = name => JSON.parse(readFileSync(new URL('../contracts/test/vectors-v3/' + name + '.json', import.meta.url)))
const lesson = vector('r02')
const blocks = [1, 16, 64, 128, 192, 257, 512, 2048, 2048, 2048, 3]
const rates = [8000, 24000, 36000, 44100, 48000, 96000, 384000]

function inventory() {
  const { faces } = manifest({ variants, registry: extended, descriptor })
  const rows = Object.values(faces).map(({ id, parts }) => {
    const count = (...kinds) => parts.filter(p => kinds.includes(p.jack?.direction ?? p.kind)).length
    return [id.slice(5), count('knob', 'trimmer', 'slider', 'toggle', 'octave'), count('button'),
      count('in'), count('out'), count('link'), count('screen')]
  })
  const doc = readFileSync(new URL('wide.md', import.meta.url), 'utf8')
  assert.equal(rows.length, 20)
  for (const row of rows) assert(doc.includes('| ' + row.join(' | ') + ' |'), row[0])
  for (const { slots, variant } of extended) {
    const row = rows.find(([id]) => id === variant.model.slice(5) + '-3u')
    for (const [group, column, capacity] of [['params', 1, 12], ['inputs', 3, 12], ['outputs', 4, 8]]) {
      assert(row[column] + slots[group].filter(x => x === null).length <= capacity)
    }
  }
  console.log('PASS 20 approved faces, passive contacts, screens and append-only slot bounds')
}

// Feature mask 1 builds the fixtures, 2 the receiver revisions.
export function target(dir, features) {
  const fixtures = features === 1, extra = features === 2 ? [receivers] : []
  const name = join(dir, 'wide-' + features)
  buildWide('native', name, fixtures, ['wide-traces.cpp', ...extra])
  buildWide('wasm', name + '.wasm', fixtures, extra)
  const mod = new WebAssembly.Module(readFileSync(name + '.wasm'))
  assert.deepEqual(WebAssembly.Module.imports(mod), [])
  const api = new WebAssembly.Instance(mod).exports
  assert.equal(api.memory.buffer.byteLength, 1048576)
  assert.throws(() => api.memory.grow(1))
  assert.equal(api.tzdm_plan_buffer, undefined)
  for (const abi of [0, 1, 2, 4, 0xffffffff]) assert.equal(api.tzdm_wide_bytes(abi, 0), 0)
  assert.equal(api.tzdm_wide_bytes(3, 0), size)
  for (const bits of [1, 2, 3, 4, 0x10000]) assert.equal(api.tzdm_wide_bytes(3, bits), bits === features ? size : 0)
  for (const bad of [0, api.memory.buffer.byteLength - size + 1, 0xffffffff])
    assert.equal(api.tzdm_validate_wide(bad, size), 1)
  for (let i = 0; i < 10; ++i) {
    const handles = Array.from({ length: 4 }, () => api.tzdm_create(48000))
    assert.equal(new Set(handles).size, 4)
    assert(!handles.includes(0))
    assert.equal(api.tzdm_create(48000), 0)
    assert(handles[1] - handles[0] <= 112 * 1024)
    if (!i) console.log('Wide handle stride', handles[1] - handles[0], 'bytes')
    handles.forEach(e => api.tzdm_destroy(e))
  }
  return { api, name, features }
}

// Replay the same byte stream in C++ and Wasm, including rejected commands.
// Compare every result byte. Check independent voltage oracles below as well.
export function replay({ api, name, features }, rate, exercise) {
  const e = api.tzdm_create(rate)
  assert(e)
  const ptr = api.tzdm_wide_buffer(e), mem = api.memory.buffer
  const scratch = new Uint8Array(mem, ptr, size)
  const requests = [], results = []
  function record(op, status, ...args) {
    const cmd = new Float64Array(7)
    cmd.set([op.charCodeAt(0), status, ...args])
    requests.push(Buffer.from(cmd.buffer))
  }
  function command(op, status, ...args) {
    record(op, status, ...args)
    const call = { N: 'note_on', F: 'note_off', C: 'cc1', K: 'set', T: 'preview', A: 'cancel_preview',
      G: 'generation', U: 'resume', P: 'panic', R: 'render' }[op]
    assert.equal(api['tzdm_' + call](e, ...args) ?? 0, status, op)
  }
  exercise({
    encode: plan => encodeWide(api, e, plan),
    compile: (rack, generation = 1) => compileWideRack(api, e, rack, generation),
    command,
    plan(op, image, status = 0, bytes = size) {
      record(op, status, bytes)
      assert.equal(image.length, size)
      requests.push(Buffer.from(image))
      scratch.set(image)
      const actual = op === 'V' ? api.tzdm_validate_wide(ptr, bytes)
        : op === 'X' ? api.tzdm_stage_wide_reset(e, ptr, bytes) : api.tzdm_stage_wide_remap(e, ptr, bytes)
      assert.equal(actual, status, op)
      assert.deepEqual(scratch, image)
      scratch.fill(0)
    },
    select(generation, addresses, status = 0) {
      const p = api.tzdm_probe_buffer(e)
      const targets = new Uint32Array(mem, p, 8)
      targets.fill(0)
      targets.set(addresses.slice(0, 8))
      record('S', status, generation, addresses.length)
      requests.push(Buffer.from(new Uint8Array(mem, p, 32)))
      assert.equal(api.tzdm_select_probes(e, generation, p, addresses.length), status)
    },
    read() {
      record('D', 0)
      const bytes = Buffer.from(new Uint8Array(mem, api.tzdm_probe_results(e), 320))
      results.push(bytes)
      return Array.from({ length: 8 }, (_, i) => ({
        frame: Number(bytes.readBigUInt64LE(40 * i)), frames: bytes.readUInt32LE(40 * i + 36),
        min: bytes.readDoubleLE(40 * i + 8), max: bytes.readDoubleLE(40 * i + 16),
        last: bytes.readDoubleLE(40 * i + 24), flags: bytes.readUInt32LE(40 * i + 32),
      }))
    },
    render(n) {
      command('R', 0, n)
      const raw = new Float64Array(mem, api.tzdm_volts(e), n).slice()
      const audio = new Float32Array(mem, api.tzdm_monitor(e), n).slice()
      results.push(Buffer.from(raw.buffer), Buffer.from(audio.buffer))
      return { raw, audio }
    },
  })
  api.tzdm_destroy(e)
  const expected = Buffer.concat(results)
  const actual = execFileSync(name, [String(rate), String(features)], {
    input: Buffer.concat(requests), maxBuffer: expected.length + 1024,
  })
  assert(actual.equals(expected), 'Wide native/Wasm trace mismatch at ' + rate)
}

function allPairs({ encode, plan }) {
  const modules = [], inputs = [], outputs = [257, 258, 259, 260]
  for (const { code, model, slots } of registry) for (let copy = 0; copy < 2; ++copy) {
    const i = modules.length
    modules.push(node(code, i, slots.params.map(key => key ? model.params[key].default : 0)))
    slots.inputs.forEach((key, j) => { if (key) inputs.push(input(i, j)) })
    slots.outputs.forEach((key, j) => { if (key) outputs.push(output(i, j)) })
  }
  for (const from of outputs) for (const to of inputs) {
    for (const pair of [[from, to], [to, from]]) {
      plan('V', encode({ modules, connections: [pair], generation: 1 }))
    }
  }
  assert.equal(outputs.length * inputs.length, 924)
  console.log('PASS wide compiler and validation, 924 pairs in both orientations')
}

function matrix(legacy, runtime) {
  let frames = 0
  for (const rate of rates) for (const rack of [vector('r01'), lesson]) {
    const e = legacy.tzdm_create(rate)
    const p = legacy.tzdm_plan_buffer(e)
    new Uint8Array(legacy.memory.buffer, p, 3088).set(compilePhysicalRack(rack, 1))
    assert.equal(legacy.tzdm_stage_physical_reset(e, p, 3088), 0)
    replay(runtime, rate, ({ plan, compile, command, render, select, read }) => {
      plan('X', compile(rack))
      if (rack === lesson) {
        command('N', 0, 1, 127, 0, 60, 100)
        command('F', 0, 1, 4097, 0, 60)
        assert.equal(legacy.tzdm_note_on(e, 1, 127, 0, 60, 100), 0)
        assert.equal(legacy.tzdm_note_off(e, 1, 4097, 0, 60), 0)
      }
      for (const [i, n] of blocks.entries()) {
        const { raw, audio } = render(n)
        assert.equal(legacy.tzdm_render(e, n), 0)
        assert.deepEqual(raw, new Float64Array(legacy.memory.buffer, legacy.tzdm_volts(e), n))
        assert.deepEqual(audio, new Float32Array(legacy.memory.buffer, legacy.tzdm_monitor(e), n))
        if (rack === lesson) {
          if (!i) select(1, [2, input(3), 258, input(1, 1), 9, input(2, 1), 17, 41])
          else {
            const taps = read()
            assert.equal(taps[3].flags, taps[3].last === 5 ? 25 : 9)
            assert.equal(taps[5].flags, 4)
          }
        }
        frames += n
      }
    })
    legacy.tzdm_destroy(e)
  }
  console.log('PASS wide native/Wasm and ABI 2 exact lesson parity,', frames, 'frames, seven rates')
}

function malformed({ encode, plan, command, render, read, select }) {
  const base = fixture([wide(0, -2), node(dual, 1), node(quartet, 2), wide(3)],
    [[258, contact(1)], [contact(1, 1), contact(2)], [contact(2, 1), input(3, 11)]], output(3, 7))
  plan('M', encode(base))
  command('N', 0, 1, 0, 0, 60, 127)
  command('F', 0, 1, 10, 0, 60)
  select(1, [1], 4)
  command('R', 2, 2049)
  render(0)
  command('G', 0)
  const good = encode({ ...base, generation: 2 })
  plan('M', good, 4)
  assert.deepEqual([...render(5).raw], [0, 0, 0, 5, 5])
  plan('M', encode(base), 3)
  select(1, [258, input(3, 11), contact(2, 1), contact(2, 3)])
  for (const p of [[0], [2], [input(3, 1)], [contact(2, 4)], [901], [0xffffffff], [1, 1]]) select(1, p, 1)
  select(1, Array(9).fill(1), 2)
  select(2, [], 3)
  const reject = (image, status = 1, bytes = size) => {
    for (const op of ['V', 'X', 'M']) plan(op, image, status, bytes)
  }
  for (const bytes of [0, 3088, size - 1, size + 1, 0xffffffff]) reject(good, 1, bytes)
  for (const [offset, value, status] of [
    [0, 2], [0, 4], [4, 3088], [8, 0], [12, 33, 2], [12, 0xffffffff, 2],
    [16, 2], [16, 257], [16, contact(1)], [16, 0xffffffff], [20, 65, 2],
    [24, 0], [24, 2], [28, 1], [32, 0], [36, 97], [80, 0xf005], [84, 1],
    [32 + 3 * 152, 48 * 256 + 110], [32 + 4 * 152, 1], [edge + 24, 1], [size - 4, 1],
    [edge, 0], [edge, 0xffffffff], [edge, 2], [edge, input(0, 1)], [edge, contact(2, 4)],
    [edge, contact(1)], [edge, contact(1, 1)], [edge + 4, 259], [edge + 4, 1],
    [edge + 16, input(0)], [edge + 16, 258], [edge + 20, input(4)],
  ]) {
    const bad = good.slice()
    new DataView(bad.buffer).setUint32(offset, value, true)
    reject(bad, status)
  }
  for (const [slot, value] of [[0, 1], [0, -0], [11, NaN], [11, Infinity], [11, -13]]) {
    const bad = good.slice()
    new DataView(bad.buffer).setFloat64(32 + 56 + slot * 8, value, true)
    reject(bad)
  }
  for (const pair of [
    [258, input(0)], [1, input(3, 11)], [contact(2, 2), 257], [contact(2, 2), 1],
    [contact(1, 2), contact(1, 3)], [contact(1, 2), contact(2, 2)],
    [contact(2), contact(1, 1)], [input(0), input(0, 11)], [1, 8],
  ]) {
    assert.throws(() => encode({ ...base, connections: [...base.connections, pair] }), /rejected/)
    const bad = good.slice()
    const view = new DataView(bad.buffer)
    view.setUint32(20, 4, true)
    pair.forEach((v, i) => view.setUint32(edge + 24 + 4 * i, v, true))
    reject(bad)
  }
  for (const changes of [
    { modules: Array(33).fill(wide(0)) }, { connections: Array(65).fill([1, 2]) },
    { modules: [{ ...wide(0), id: 'a'.repeat(49) }] }, { modules: [node(sparse, 0, Array(13).fill(0))] },
    { modules: [node(sparse, 0, [NaN])] }, { connections: [[1, 2 ** 32 + 261]] },
    { generation: -1 }, { generation: 2 ** 32 }, { monitor: 1.5 }, { features: 2 ** 32 },
  ]) assert.throws(() => encode({ ...base, ...changes }))
  command('G', 1)
  assert.deepEqual([...render(9).raw], [...Array(8).fill(5), 0])
  assert.deepEqual(read().slice(0, 4).map(t => [t.flags, t.min, t.max]), [[1, 0, 5], [1, 0, 5], [1, 0, 5], [0, 0, 5]])
  plan('X', good)
  render(1)
  command('G', 2)
  assert(read().every(t => t.frames === 0))
  console.log('PASS wide malformed headers, lengths, holes, plugs, passive cycles/conflicts and atomic rollback')
}

function passive({ encode, plan, command, render, select, read }) {
  // Two independent quadruples, a chained quartet, four isolated through
  // pairs and one ordinary two-bank buffered normal. Reverse and mix ends.
  const modules = [node(dual, 0), node(quartet, 1), node(observer, 2), node(6, 3), wide(4, -3)]
  const a = contact(0), b = a + 4, c = contact(1), d = contact(2)
  const edges = [[input(3), d + 1], [d, c + 1], [c, a + 1], [258, a],
    [a + 2, input(4)], [b, input(3, 1)], [d + 2, 257], [259, d + 5], [260, d + 6]]
  const patch = (generation, connections) => encode(fixture(modules, connections, output(3, 3), generation))
  plan('X', patch(1, edges))
  render(1)
  select(1, [258, a + 3, c, d + 1, input(3), b, input(3, 1), output(4)])
  command('N', 0, 1, 0, 0, 72, 127)
  command('C', 0, 1, 0, 63)
  for (let i = 0; i < 6; ++i) {
    assert.equal(render(1).raw[0], 0) // connected floating B displaces A
    const taps = read()
    assert.deepEqual(taps.map(t => t.flags), [1, 0, 1, 1, 1, 33, 1, 0])
    assert.deepEqual(taps.map(t => t.last), [0, 1, 2, 3, 4, 99, 99, 2].map(delay => i >= delay ? 5 : 0))
    assert(taps.every(t => t.frame === 1 + i && t.frames === 1))
  }
  select(1, [d, d + 2, d + 4, d + 6, b + 3])
  render(1)
  assert.deepEqual(read().slice(0, 5).map(t => t.last), [5, 1, 5, 63 * 5 / 127, 0])
  assert.equal(read()[4].flags, 32)
  const normal = edges.filter(([from]) => from !== b)
  plan('M', patch(2, normal))
  // A new normal on a previously independent B leaves the held A intact.
  assert.equal(render(1).raw[0], 5)
  select(2, [input(3, 1)])
  render(1)
  assert.equal(read()[0].flags, 4)
  const reorder = normal.toReversed().map(pair => pair.toReversed())
  plan('M', patch(3, reorder))
  assert.equal(render(1).raw[0], 5)
  // Same driver and bank, different physical inlet on the required route.
  plan('M', patch(4, normal.map(([x, y]) => [x, y === a ? a + 3 : y])))
  assert(render(8).raw.every(v => v === 0))
  command('N', 0, 4, 0, 0, 60, 127)
  assert.deepEqual([...render(5).raw], [0, 0, 0, 0, 5])
  command('P', 0)
  command('U', 0, 4)
  assert(render(128).raw.every(v => !v))
  plan('X', patch(5, []))
  assert(render(1).raw.every(v => !v))
  select(5, [input(3), input(3, 1), a])
  render(1)
  assert.deepEqual(read().slice(0, 3).map(t => t.flags), [2, 4, 32])
}

function swaps({ encode, plan, command, render, select, read }) {
  const modules = [wide(0, 3), node(quartet, 1), wide(2)]
  const first = fixture(modules, [[8, contact(1)], [contact(1, 1), input(2, 11)]], output(2, 7))
  plan('X', encode(first))
  assert.deepEqual([...render(4).raw], [0, 0, 3, 3])
  command('K', 1, 1, 0, 0, 1, 9)
  command('T', 0, 1, 0, 11, -5)
  command('A', 4, 1)
  assert.deepEqual([...render(3).raw], [3, 3, -5])
  command('A', 0, 1)
  assert.deepEqual([...render(3).raw], [-5, -5, 3])
  command('K', 0, 1, 1, 0, 11, 4)
  plan('M', encode(fixture(modules.toReversed(), [[24, contact(1)], [contact(1, 1), input(0, 11)]], 8, 2)))
  assert.deepEqual([...render(5).raw], [3, 3, 3, 4, 4])
  // The old signal must not seed a newly closed active/passive feedback loop.
  plan('M', encode(fixture(modules, [[output(2, 7), contact(1)], [contact(1, 1), input(2, 11)]], output(2, 7), 3)))
  assert(render(2048).raw.every(v => !v))
  select(3, [input(2, 11), output(2, 7)])
  command('N', 0, 3, 0, 15, 127, 100)
  for (let i = 1; i < 128; ++i) command('K', 0, 3, i, 0, 11, 1)
  command('K', 2, 3, 128, 0, 11, 1)
  for (let i = 0; i < 16; ++i) command('F', 0, 3, 128, i, 127)
  plan('M', encode({ ...first, generation: 4 }))
  command('F', 2, 4, 128, 0, 60)
  command('G', 3)
  assert(render(129).audio.every(v => !v))
  assert.equal(read()[0].frames, 129)
  plan('M', encode({ ...first, generation: 4 }), 3)
  command('U', 0, 3)
  plan('X', encode({ ...first, generation: 5 }))
  assert.deepEqual([...render(3).raw], [0, 0, 3])
}

function chain() {
  const modules = Array.from({ length: 32 }, (_, i) => i ? node(observer, i) : wide(i))
  // Include group 127, all 64 physical edges and the last contact address.
  const links = Array.from({ length: 63 }, (_, i) => contact(31, 6) - 2 * i)
  const connections = links.map((a, i) => [a, i ? links[i - 1] + 1 : 258])
  connections.push([input(0, 11), links.at(-1) + 1])
  return fixture(modules, connections.reverse(), 8)
}

function observers({ encode, plan, render, command, select, read }) {
  const modules = Array.from({ length: 32 }, (_, i) => node(observer, i))
  // Four independent chains, interleaved across 16 modules. Leave the
  // other 64 banks floating, including ones on both sides of the word split.
  const connections = Array.from({ length: 64 }, (_, i) => {
    const a = contact(31 - Math.floor(i / 4), (i % 4) * 2)
    return [a, i < 4 ? 257 + i : a + 9]
  })
  plan('M', encode(fixture(modules, connections.reverse())))
  command('N', 0, 1, 0, 0, 72, 64)
  command('C', 0, 1, 0, 100)
  render(17)
  const expected = [1, 5, 64 * 5 / 127, 100 * 5 / 127]
  for (let i = 0; i < 32; ++i) {
    select(1, Array.from({ length: 8 }, (_, k) => contact(i, k)))
    assert.equal(render(1).raw[0], 0)
    read().forEach(({ last, flags }, k) => {
      assert.equal(last, i >= 16 ? expected[k >> 1] : 0)
      assert.equal(flags, i < 16 ? 32 : i === 16 && k % 2 ? 0 : 1)
    })
  }
}

function held({ encode, plan, render, command, select, read }) {
  const nodes = [node(6, 0), node(6, 1), node(8, 2, [0, 1, 1]), wide(3, 2), node(quartet, 4)]
  const cables = [[258, input(0)], [output(0), contact(4)], [contact(4, 1), input(1)],
    [output(1), input(2, 1)], [output(3, 7), input(2)]]
  plan('X', encode(fixture(nodes, cables, output(1))))
  command('N', 0, 1, 0, 0, 60, 127)
  command('F', 0, 1, 12, 0, 60)
  assert.equal(render(6).raw.at(-1), 5)
  const reordered = [nodes[4], nodes[1], nodes[2], nodes[3], nodes[0]]
  const moved = [[258, input(4)], [output(4), contact(0)], [contact(0, 1), input(1)], ...cables.slice(3)]
  plan('M', encode(fixture(reordered, moved, output(1), 2)))
  assert.deepEqual([...render(10).raw], [...Array(9).fill(5), 0])
  command('N', 0, 2, 0, 0, 72, 127)
  command('N', 0, 2, 15, 1, 48, 127)
  assert.equal(render(5).raw.at(-1), 5)
  // Deleting the independent upstream contributor to the gated mixer must
  // also discard both the held note and the future one.
  const removed = nodes.filter((_, i) => i !== 3)
  const edited = [[258, input(0)], [output(0), contact(3)], [contact(3, 1), input(1)], cables[3]]
  plan('M', encode(fixture(removed, edited, output(1), 3)))
  assert.equal(render(1).raw[0], 0)
  select(3, [258, contact(3), output(1)])
  render(32)
  assert(read().slice(0, 3).every(t => !t.max && !t.min))
}

function maximum({ encode, plan, render, command, select, read }) {
  const source = chain()
  plan('X', encode(source))
  render(1)
  const probes = [258, 900, 898, 896, 894, 776, input(0, 11), 8]
  select(1, probes)
  command('N', 0, 1, 0, 15, 73, 127)
  command('F', 0, 1, 2048, 15, 73)
  let start = 0
  for (const n of blocks) {
    const { raw, audio } = render(n)
    for (let i = 0; i < n; ++i) {
      const high = start + i >= 64 && start + i < 2112
      assert.equal(raw[i], high ? 5 : 0)
      assert.equal(audio[i], high ? Math.fround(0.2) : 0)
    }
    const taps = read()
    for (const [i, delay] of [0, 1, 2, 3, 4, 63, 64, 64].entries()) {
      const t = taps[i]
      assert.equal(t.frame, start + 1)
      assert.equal(t.frames, n)
      assert.equal(t.last, start + n - 1 >= delay && start + n - 1 < 2048 + delay ? 5 : 0)
    }
    start += n
  }
  command('N', 0, 1, 0, 0, 60, 127)
  assert.equal(render(65).raw.at(-1), 5)
  command('P', 0)
  command('U', 0, 1)
  assert(render(2048).raw.every(v => !v))
  assert(read().every(t => !t.max && !t.min))
  const all = Array.from({ length: 32 }, (_, i) => wide(i, 2))
  const edges = all.flatMap((_, i) => [[output(i), input((i + 1) % 32)],
    [output(i, 7), input((i + 1) % 32, 11)]])
  plan('X', encode(fixture(all, edges, 256, 2)))
  render(1)
  select(2, [256, 644])
  assert(render(2048).raw.every(v => !v))
  assert(read().slice(0, 2).every(t => t.flags === 1))
}

export function testWide(legacy, dir) {
  inventory()
  const ordinary = fixture([wide(0)], [])
  assert.throws(() => encodeWide(legacy, 1, ordinary), /Unsupported wide target/)
  if (!process.env.ZIG) {
    console.log('SKIP wide traces. Set ZIG to Zig 0.14.1.')
    return
  }
  const runtime = target(dir, 0), fixtures = target(dir, 1)
  let image
  replay(fixtures, 48000, ({ encode }) => { image = encode(ordinary) })
  const e = legacy.tzdm_create(48000), p = legacy.tzdm_plan_buffer(e)
  new Uint8Array(legacy.memory.buffer, p, 3088).set(image.subarray(0, 3088))
  assert.equal(legacy.tzdm_validate(p), 1)
  assert.equal(legacy.tzdm_stage_physical_reset(e, p, size), 1)
  assert.equal(legacy.tzdm_stage_physical_reset(e, p, 3088), 1)
  legacy.tzdm_destroy(e)
  replay(runtime, 48000, ({ encode, plan }) => {
    assert.throws(() => encode(ordinary), /Unsupported wide target/)
    plan('V', image, 1)
    plan('M', image, 1)
    const disguised = image.slice()
    disguised[24] = 0
    plan('X', disguised, 1)
  })
  replay(runtime, 48000, allPairs)
  matrix(legacy, runtime)
  for (const check of [malformed, passive, swaps, observers, held]) replay(fixtures, 48000, check)
  for (const rate of rates) replay(fixtures, rate, maximum)
  testReceivers(target(dir, 2), replay, { allPairs, matrix: matrix.bind(null, legacy), plain: runtime })
  console.log('PASS wide passive banks, normals, edit/reset, probes, panic and 32 nodes / 64 cables / 128 groups')
}
