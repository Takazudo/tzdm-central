// Physical authoring is an explicit opt-in. All currently enabled v3 tuples
// fit ABI 2, including the old processors. The legacy compilers stay separate.
import { descriptor, limits, openPatch, saveRack, validateRack } from '../contracts/rack-v3.mjs'
import { descriptorFor } from '../contracts/rack-v2.mjs'
import { encodePlan } from './compile.mjs'

export function compilePhysicalRack(rack, generation) {
  const { sound } = validateRack(rack)
  return encodePlan({ version: 2, sound }, generation, descriptorFor, descriptor.outputStride, descriptor.sources)
}

// The control side owns the mapping from stable port IDs to ABI 2 slots.
function probeAddress(modules, id) {
  if (typeof id !== 'string') throw new TypeError('Invalid probe')
  if (Object.hasOwn(descriptor.sources, id)) return descriptor.sources[id].address
  const [instance, key, ...extra] = id.split('.')
  const node = modules.findIndex(m => m.id === instance)
  if (node >= 0 && key && !extra.length) {
    const m = modules[node]
    const { slots } = descriptorFor(m.model, m.revision)
    const input = slots.inputs.indexOf(key), output = slots.outputs.indexOf(key)
    if (input >= 0) return 261 + 3 * node + input
    if (output >= 0) return 1 + descriptor.outputStride * node + output
  }
  throw new RangeError('Unknown probe')
}

// Pass this explicitly to mountRack. The R02 island need not load the v3
// codec or its migration code. Only the host handles document state.
export const physicalRuntime = Object.freeze({ compile: compilePhysicalRack, probeAddress, limits, openPatch, saveRack })
