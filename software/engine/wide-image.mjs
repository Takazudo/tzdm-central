// The 5,408-byte ABI 3 image, without an engine at hand. The engine still
// checks every slot, range and bus before it accepts one.
export const wideBytes = 5408
const nodes = 32
const cables = 64
const stride = 152
const edges = 32 + nodes * stride

export function u32(value) {
  if (!Number.isInteger(value) || value < 0 || value > 0xffffffff) throw new RangeError('Expected uint32')
  return value
}

export function packWide({ generation, modules, connections, monitor = 0, features = 0 }) {
  if (!Array.isArray(modules) || !Array.isArray(connections) || modules.length > nodes || connections.length > cables)
    throw new RangeError('Wide plan capacity')
  const image = new Uint8Array(wideBytes)
  const view = new DataView(image.buffer)
  const write = (offset, value) => view.setUint32(offset, u32(value), true)
  const header = [3, wideBytes, generation, modules.length, monitor, connections.length, features, 0]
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
  return image
}
