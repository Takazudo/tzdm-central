// Plays all v3 tuples, old and new, on the receivers build of the wide engine.
// Same runtime shape as physicalRuntime, which stays the default.
import { descriptor, limits, openPatch, saveRack, validateRack } from '../contracts/rack-v3.mjs'
import { descriptorFor } from '../contracts/registry-v3.mjs'
import { packWide } from './wide-image.mjs'

const receivers = 2 // TZDM_FEATURE_RECEIVERS in wide.h
const sources = descriptor.sources

function probeAddress(modules, id) {
  if (typeof id !== 'string') throw new TypeError('Invalid probe')
  if (Object.hasOwn(sources, id)) return sources[id].address
  const [instance, key, ...extra] = id.split('.')
  const node = modules.findIndex(m => m.id === instance)
  if (node >= 0 && key && !extra.length) {
    const { slots } = descriptorFor(modules[node].model, modules[node].revision)
    const input = slots.inputs.indexOf(key), output = slots.outputs.indexOf(key)
    if (input >= 0) return 261 + 12 * node + input
    if (output >= 0) return 1 + 8 * node + output
  }
  throw new RangeError('Unknown probe')
}

export function compileReceiverRack(rack, generation) {
  const { modules, cables, monitor } = validateRack(rack).sound
  const entries = modules.map(m => descriptorFor(m.model, m.revision))
  return packWide({
    generation,
    modules: modules.map((m, i) => ({ id: m.id, model: entries[i].code,
      params: entries[i].slots.params.map(id => id === null ? 0 : m.params[id]) })),
    connections: cables.map(({ from, to }) => [probeAddress(modules, from), probeAddress(modules, to)]),
    monitor: monitor === null ? 0 : probeAddress(modules, monitor),
    features: entries.some(e => e.code > 8) ? receivers : 0,
  })
}

export const receiverRuntime = /* @__PURE__ */ Object.freeze({
  compile: compileReceiverRack, probeAddress, descriptorFor, limits, openPatch, saveRack,
  abi: 3, engine: 'wide.wasm',
})
