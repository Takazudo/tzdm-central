// Generate a private build input. Keep the frozen corpus and the live
// descriptor in lockstep. No parser or SDK dependency in the audio callback.
import assert from 'node:assert/strict'
import { readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { descriptor } from '../contracts/rack-v3.mjs'

export function generate(dir) {
  const file = new URL('../contracts/test/vectors-v3/descriptor.json', import.meta.url)
  assert.deepEqual(JSON.parse(readFileSync(file)), descriptor)
  assert.equal(descriptor.outputStride, 8)
  assert.equal(descriptor.registry.length, 8)
  for (const { slots, model } of descriptor.registry) {
    for (const [key, size] of [['inputs', 3], ['outputs', 8], ['params', 4]]) {
      assert(slots[key].slice(size).every(k => k === null))
    }
    assert.deepEqual(slots.params.filter(Boolean), Object.keys(model.params))
    assert.deepEqual([...slots.inputs, ...slots.outputs].filter(Boolean).sort(), Object.keys(model.ports).sort())
  }
  const json = JSON.stringify(descriptor)
  assert(!json.includes(')tzdm"'))
  writeFileSync(join(dir, 'descriptor.inc'), 'R"tzdm(' + json + ')tzdm"\n')
}

if (import.meta.main) generate(process.argv[2])
