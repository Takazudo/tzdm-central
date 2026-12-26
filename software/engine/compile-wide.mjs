// Private, control-thread binary compiler. No document or host opts into
// this path implicitly. The target validates its own slot and bus tables.
import { compilePhysicalRack } from './compile-v3.mjs'

const bytes = 5408
const nodes = 32
const cables = 64
const stride = 152
const edges = 32 + nodes * stride

function u32(value) {
  if (!Number.isInteger(value) || value < 0 || value > 0xffffffff) throw new RangeError('Expected uint32')
  return value
}

export function encodeWide(api, handle, { generation, modules, connections, monitor = 0, features = 0 }) {
  u32(features)
  if (typeof api?.tzdm_wide_bytes !== 'function' || api.tzdm_wide_bytes(3, features) !== bytes ||
      !handle || typeof api.tzdm_wide_buffer !== 'function' || typeof api.tzdm_validate_wide !== 'function' ||
      typeof api.tzdm_stage_wide_reset !== 'function' || typeof api.tzdm_stage_wide_remap !== 'function')
    throw new Error('Unsupported wide target')
  if (!Array.isArray(modules) || !Array.isArray(connections) || modules.length > nodes || connections.length > cables)
    throw new RangeError('Wide plan capacity')
  const image = new Uint8Array(bytes)
  const view = new DataView(image.buffer)
  const write = (offset, value) => view.setUint32(offset, u32(value), true)
  const header = [3, bytes, generation, modules.length, monitor, connections.length, features, 0]
  header.forEach((value, i) => write(4 * i, value))
  for (const [i, { id, model, params = [] }] of modules.entries()) {
    if (typeof id !== 'string' || !/^[a-z][a-z0-9-]{0,47}$/.test(id)) throw new RangeError('Wide ID')
    if (!Array.isArray(params) || params.length > 12) throw new RangeError('Wide parameter capacity')
    const offset = 32 + stride * i
    for (let k = 0; k < id.length; ++k) image[offset + k] = id.charCodeAt(k)
    write(offset + 48, model)
    for (const [k, value] of params.entries()) {
      if (!Number.isFinite(value)) throw new RangeError('Wide parameter')
      view.setFloat64(offset + 56 + k * 8, value, true)
    }
  }
  for (const [i, pair] of connections.entries()) {
    if (!Array.isArray(pair) || pair.length !== 2) throw new RangeError('Wide cable')
    write(edges + 8 * i, pair[0])
    write(edges + 8 * i + 4, pair[1])
  }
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
