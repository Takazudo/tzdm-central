// Opt-in only. The existing lessons, compiler and host keep their v1/v2 API.
export { PatchError, limits, diagnostics } from './v3/wire.mjs'
export { descriptor, validateRack, saveRack, encodeRack } from './v3/document.mjs'
export { openPatch, exportOriginal, previewConversion } from './v3/legacy.mjs'
export {
  connect, movePlug, unplug, inputConnection, duplicateInstance, movePlacement, removeInstance,
} from './v3/commands.mjs'
