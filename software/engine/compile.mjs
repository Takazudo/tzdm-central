import { freeze } from '../contracts/models.mjs'
import { validateRack } from '../contracts/patch.mjs'

// ABI 1 mirrors engine.h and the enabled slots in contracts/host-map.json.
// Never derive slot indices from object order, labels or coordinates.
export const slots = freeze({
  'tzdm-osc': { model: 1, params: ['hz'], inputs: [], outputs: ['sin', 'tri', 'saw', 'pul'] },
  'tzdm-ar': { model: 2, params: ['rise', 'fall'], inputs: [], outputs: ['env'] },
  'tzdm-fold': { model: 3, params: ['fold', 'depth', 'bias', 'level'],
    inputs: ['in', 'fold-cv', 'bias-cv'], outputs: ['out'] },
})

// Run on the control thread. Copy the returned bytes to tzdm_plan_buffer
// before staging. Event node indices refer to this generation's module order.
export function compileRack(rack, generation) {
  const { modules, cables, monitor } = validateRack(rack).sound
  if (!Number.isInteger(generation) || generation < 1 || generation > 0xffffffff)
    throw new RangeError('Invalid generation')
  const image = new Uint8Array(16 + 32 * 96)
  const view = new DataView(image.buffer)
  function write(offset, value) {
    if (offset === undefined || value === undefined) throw new TypeError('Unsupported engine slot')
    view.setUint32(offset, value, true)
  }
  write(0, 1)
  write(4, generation)
  write(8, modules.length)
  const outputs = new Map(), inputs = new Map()
  for (const [i, node] of modules.entries()) {
    const pos = 16 + i * 96
    const spec = slots[node.model]
    if (!spec || node.revision !== 1 || node.dspRevision !== 1 || node.variantRevision !== 1)
      throw new TypeError('Unsupported engine model')
    for (let j = 0; j < node.id.length; ++j) image[pos + j] = node.id.charCodeAt(j)
    write(pos + 48, spec.model)
    spec.params.forEach((key, j) => view.setFloat64(pos + 64 + 8 * j, node.params[key], true))
    spec.outputs.forEach((key, j) => outputs.set(node.id + '.' + key, 1 + i * 4 + j))
    spec.inputs.forEach((key, j) => inputs.set(node.id + '.' + key, pos + 52 + j * 4))
  }
  for (const { from, to } of cables) write(inputs.get(to), outputs.get(from))
  if (monitor !== null) write(12, outputs.get(monitor))
  return image
}
