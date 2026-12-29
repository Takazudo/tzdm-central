// Opt-in, data-only contracts. Callers own storage, history and acknowledgements.
import { freeze } from './models.mjs'
import { defaults, index } from './v4/descriptors.mjs'
import { inspect, snapshot } from './v4/document.mjs'
import { groupCommands } from './v4/groups.mjs'
import { migration } from './v4/migration.mjs'
import { historyStep } from './v4/history.mjs'
import { read } from './v4/wire.mjs'

export { diagnostics, PatchError, openPatch } from './rack-v3.mjs'
export { limits } from './v4/wire.mjs'
export { guestKeys } from './v4/migration.mjs'
export { defaults as descriptors }

/** @param {readonly import('./v4/types.d.mts').Descriptor[]} [entries]
 *  @returns {import('./v4/types.d.mts').Codec} */
export function createCodec(entries = defaults) {
  const registry = index(entries)
  const validateRack = rack => snapshot(rack, registry, 'tzdm.rack')
  const validatePreset = preset => snapshot(preset, registry, 'tzdm.group-preset')
  return freeze({
    validateRack, validatePreset,
    historyStep: (state, change) => historyStep(state, change, validateRack),
    decode: input => snapshot(read(input).value, registry),
    encode: doc => inspect(doc, registry).bytes,
    save: doc => inspect(doc, registry).text,
    ...groupCommands(registry), ...migration(validateRack, validatePreset),
  })
}
