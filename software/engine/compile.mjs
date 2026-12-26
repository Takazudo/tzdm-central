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
  const validated = validateRack(rack)
  for (const node of validated.sound.modules) {
    if (!slots[node.model] || node.revision !== 1 || node.dspRevision !== 1 || node.variantRevision !== 1)
      throw new TypeError('Unsupported engine model')
  }
  return encodePlan(validated, generation, name => ({ code: slots[name].model, slots: slots[name] }), 4, {})
}

// Both entry points validate with their own contract before packing. Keep the
// R01 host's reviewed imports unchanged until it opts into compile-v2.mjs.
export function encodePlan({ version, sound }, generation, descriptorFor, stride, sources) {
  const { modules, cables, monitor } = sound
  if (!Number.isInteger(generation) || generation < 1 || generation > 0xffffffff)
    throw new RangeError('Invalid generation')
  const image = new Uint8Array(16 + 32 * 96)
  const view = new DataView(image.buffer)
  function write(offset, value) {
    if (offset === undefined || value === undefined) throw new TypeError('Unsupported engine slot')
    view.setUint32(offset, value, true)
  }
  write(0, version)
  write(4, generation)
  write(8, modules.length)
  const outputs = new Map(), inputs = new Map()
  for (const [i, node] of modules.entries()) {
    const pos = 16 + i * 96
    const { code, slots } = descriptorFor(node.model, node.revision)
    for (let j = 0; j < node.id.length; ++j) image[pos + j] = node.id.charCodeAt(j)
    write(pos + 48, code)
    for (const [j, key] of slots.params.entries()) {
      if (key === null) continue
      if (j >= 4) throw new TypeError('Unsupported parameter slot')
      view.setFloat64(pos + 64 + 8 * j, node.params[key], true)
    }
    for (const [j, key] of slots.outputs.entries()) {
      if (key === null) continue
      if (j >= stride) throw new TypeError('Unsupported output slot')
      outputs.set(node.id + '.' + key, 1 + i * stride + j)
    }
    for (const [j, key] of slots.inputs.entries()) {
      if (key === null) continue
      if (j >= 3) throw new TypeError('Unsupported input slot')
      inputs.set(node.id + '.' + key, pos + 52 + j * 4)
    }
  }
  for (const { from, to } of cables) {
    const external = version === 2 && Object.hasOwn(sources, from)
    write(inputs.get(to), external ? sources[from].address : outputs.get(from))
  }
  if (monitor !== null) write(12, outputs.get(monitor))
  return image
}
