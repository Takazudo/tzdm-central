// Explicit opt-in, like rack-v2.mjs. Opening a legacy rack still emits ABI 1.
import { validateRack, descriptorFor, sources, outputStride } from '../contracts/rack-v2.mjs'
import { compileRack as legacy, encodePlan } from './compile.mjs'

export function compileRack(rack, generation) {
  if (rack?.version === 1) return legacy(rack, generation)
  return encodePlan(validateRack(rack), generation, descriptorFor, outputStride, sources)
}
