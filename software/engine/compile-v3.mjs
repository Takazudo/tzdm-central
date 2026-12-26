// Physical authoring is an explicit opt-in. All currently enabled v3 tuples
// fit ABI 2, including the old processors. The legacy compilers stay separate.
import { descriptor, validateRack } from '../contracts/rack-v3.mjs'
import { descriptorFor } from '../contracts/rack-v2.mjs'
import { encodePlan } from './compile.mjs'

export function compilePhysicalRack(rack, generation) {
  const { sound } = validateRack(rack)
  return encodePlan({ version: 2, sound }, generation, descriptorFor, descriptor.outputStride, descriptor.sources)
}
