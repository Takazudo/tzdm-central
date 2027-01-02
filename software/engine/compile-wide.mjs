// Control-thread binary compiler. No document or host opts into this path
// implicitly. The target validates its own slot and bus tables.
import { compilePhysicalRack } from './compile-v3.mjs'
import { packWide, u32, wideBytes as bytes } from './wide-image.mjs'

export function encodeWide(api, handle, plan) {
  const features = u32(plan.features ?? 0)
  if (typeof api?.tzdm_wide_bytes !== 'function' || api.tzdm_wide_bytes(3, features) !== bytes ||
      !handle || typeof api.tzdm_wide_buffer !== 'function' || typeof api.tzdm_validate_wide !== 'function' ||
      typeof api.tzdm_stage_wide_reset !== 'function' || typeof api.tzdm_stage_wide_remap !== 'function')
    throw new Error('Unsupported wide target')
  const image = packWide(plan)
  const ptr = api.tzdm_wide_buffer(handle)
  if (!ptr) throw new Error('Missing wide scratch')
  new Uint8Array(api.memory.buffer, ptr, bytes).set(image)
  const status = api.tzdm_validate_wide(ptr, bytes)
  if (status) throw new RangeError('Wide image rejected (' + status + ')')
  return image
}

// Conformance bridge for the eight existing tuples. Keep their full document
// checks and host holes in one place. The shipped compiler still emits ABI 2.
export function compileWideRack(api, handle, rack, generation) {
  const legacy = compilePhysicalRack(rack, generation)
  const view = new DataView(legacy.buffer)
  const read = offset => view.getUint32(offset, true)
  const modules = [], connections = []
  for (let i = 0; i < read(8); ++i) {
    const pos = 16 + i * 96
    let id = ''
    for (let k = 0; k < 48 && legacy[pos + k]; ++k) id += String.fromCharCode(legacy[pos + k])
    const params = Array.from({ length: 4 }, (_, k) => view.getFloat64(pos + 64 + 8 * k, true))
    modules.push({ id, model: read(pos + 48), params })
    for (let k = 0; k < 3; ++k) {
      const source = read(pos + 52 + k * 4)
      if (source) connections.push([source, 261 + i * 12 + k])
    }
  }
  return encodeWide(api, handle, { generation, modules, connections, monitor: read(12) })
}
