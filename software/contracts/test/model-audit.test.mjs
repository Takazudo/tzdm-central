// Keep the independent nominal fixtures in the existing offline contract job.
// None of these imports go into the public client or alter the registry.
import assert from 'node:assert/strict'
import test from 'node:test'
import { audit } from '../../model-audit/audit.mjs'
import '../../model-audit/original.test.mjs'
import '../../model-audit/utilities.test.mjs'
import '../../model-audit/contacts.test.mjs'

const rows = audit()
test('the 20 drawings resolve every part of 15 physical families, excluding virtual layouts', () => {
  assert.equal(rows.length, 20)
  assert.equal(new Set(rows.map(row => row.family)).size, 15)
  assert.equal(rows.filter(row => row.units === 1).length, 5)
  assert.equal(rows.flatMap(row => row.parts).length, 197)
  for (const row of rows) {
    assert.match(row.drawing, /\/blob\/[a-f0-9]{40}\/hardware\/.+\/cad\/drawings\/panel-front\.svg$/)
    assert.equal(row.id, row.family + '-' + row.units + 'u')
    assert.equal(new Set(row.parts.map(part => part.ref)).size, row.parts.length)
    for (const { x, y, ref, binding } of row.parts) {
      assert(x > 0 && x < row.width && y > 0 && y < row.height, row.id + '/' + ref)
      if (!binding.enabled) {
        assert(binding.reason || binding.state === 'fixed')
        continue
      }
      assert(row.tuple && binding.spec && Number.isInteger(binding.slot))
      assert.equal(binding.state, 'editable')
    }
  }
})

test('latest supported Web bindings include all fourteen receiver additions and dry OUT', () => {
  const live = rows.filter(row => row.tuple)
  assert.deepEqual(live.map(row => [row.id, row.code]), [
    ['tzdm-ar-3u', 14], ['tzdm-osc-3u', 13], ['tzdm-fold-3u', 3],
    ['tzdm-b-mult-3u', 6], ['tzdm-vcf-3u', 15], ['tzdm-mix4-3u', 16],
  ])
  const ports = (code, group) => live.find(row => row.code === code).parts
    .filter(p => p.binding.enabled && p.binding.group === group)
    .map(p => Number(p.ref.slice(1))).sort((a, b) => a - b)
  assert.deepEqual(ports(13, 'inputs'), [1, 2, 3, 4])
  assert.deepEqual(ports(14, 'inputs'), [1, 2, 3])
  assert.deepEqual(ports(15, 'inputs'), [1, 2, 3, 4])
  assert.deepEqual(ports(15, 'outputs'), [5, 8])
  assert.deepEqual(ports(16, 'inputs'), [1, 2, 3, 4, 6, 7, 8, 9, 10])
  const parts = live.flatMap(row => row.parts)
  assert.equal(parts.filter(p => p.binding.enabled).length, 67)
  assert.deepEqual(parts.filter(p => p.binding.state === 'fixed').map(p => p.binding.value), ['asr', 'linear'])
})
