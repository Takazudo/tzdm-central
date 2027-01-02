import { freeze } from '../models.mjs'
import { limits as legacy } from '../patch.mjs'

export const limits = freeze({ ...legacy, legacyBytes: legacy.bytes, bytes: 128 * 1024,
  rows: 32, hp: 512, macros: 8 })

// Stable machine codes. Paths are JSON pointers, empty for the whole input.
export const diagnostics = freeze({
  SIZE: 'The patch exceeds its byte limit',
  UTF8: 'Expected UTF-8 text or bytes',
  JSON: 'Invalid JSON',
  DEPTH: 'JSON nesting limit exceeded',
  MEMBER: 'Repeated decoded JSON member',
  VERSION: 'Unsupported format or version',
  LEGACY: 'Invalid legacy study or rack',
  SHAPE: 'Expected exact data fields or a dense list',
  CAPACITY: 'Capacity exceeded',
  ID: 'Invalid identifier',
  DUPLICATE: 'Duplicate identity',
  TUPLE: 'Unsupported model, variant, revision or fixed mode',
  RANGE: 'Invalid value or out of bounds',
  PORT: 'Unknown or inactive socket',
  DIRECTION: 'Wrong socket direction',
  OCCUPIED_OUT: 'Output already connected',
  OCCUPIED_IN: 'Input already connected',
  PLACEMENT: 'Missing, repeated or incompatible placement',
  OVERLAP: 'Overlapping panels',
  LOCKED: 'Placement is locked',
  BINDING: 'Invalid binding, orphan or repeated target or macro slot',
  STALE: 'Unknown instance, cable or moved end',
  CONVERSION: 'Select exactly how to resolve each legacy branch',
  LOSSY: 'The original cannot represent these edits',
})

export class PatchError extends TypeError {
  constructor(code, path = '', details = {}) {
    super(diagnostics[code])
    this.name = 'PatchError'
    this.code = code
    this.path = path
    this.details = details
  }
}

export function check(condition, code, path, details) {
  if (!condition) throw new PatchError(code, path, details)
}

function data(object, key) {
  const field = Object.getOwnPropertyDescriptor(object, key)
  return field?.enumerable && Object.hasOwn(field, 'value')
}

export function fields(object, path, keys) {
  check(object && Object.getPrototypeOf(object) === Object.prototype &&
    Reflect.ownKeys(object).length === keys.length && keys.every(key => data(object, key)), 'SHAPE', path)
}

export function list(items, path, max) {
  check(Array.isArray(items) && Object.getPrototypeOf(items) === Array.prototype, 'SHAPE', path)
  check(items.length <= max, 'CAPACITY', path)
  check(Reflect.ownKeys(items).length === items.length + 1, 'SHAPE', path)
  for (let i = 0; i < items.length; i++) check(data(items, i), 'SHAPE', path + '/' + i)
}

export function identifier(id, path) {
  check(typeof id === 'string' && id.length <= limits.idLength && /^[a-z][a-z0-9-]*$/.test(id), 'ID', path)
}

export function range(value, min, max, path, integer = false) {
  check((integer ? Number.isInteger(value) : Number.isFinite(value)) &&
    value >= min && value <= max, 'RANGE', path)
}

// Object keys in the saved schema are ASCII and never array-index strings.
// Array order (including execution order) is data. JSON.stringify emits shortest
// round-trippable binary64 numbers and normalizes negative zero.
export function canonical(value) {
  return JSON.stringify(value, (_, item) => {
    if (!item || typeof item !== 'object' || Array.isArray(item)) return item
    return Object.fromEntries(Object.keys(item).sort().map(key => [key, item[key]]))
  }) + '\n'
}

// JSON.parse alone discards duplicate keys. Scan only delimiters and strings
// before parsing, including escaped quotes, and leave grammar to JSON.parse.
export function parse(text) {
  const stack = []
  for (let i = 0; i < text.length; i++) {
    const c = text[i]
    if (c === '[' || c === '{') {
      check(stack.length < limits.jsonDepth, 'DEPTH')
      stack.push(c === '{' ? new Set() : null)
    } else if (c === ']' || c === '}') {
      stack.pop()
    } else if (c === '"') {
      const start = i
      while (++i < text.length && text[i] !== '"') if (text[i] === '\\') i++
      const keys = stack.at(-1)
      if (!keys) continue
      let next = i + 1
      while (next < text.length && /[ \n\r\t]/.test(text[next])) next++
      if (text[next] !== ':') continue
      const key = JSON.parse(text.slice(start, i + 1))
      check(!keys.has(key), 'MEMBER')
      keys.add(key)
    }
  }
  return JSON.parse(text)
}

export function read(input) {
  let text, size
  if (typeof input === 'string') {
    check(input.length <= limits.bytes, 'SIZE')
    check(input.isWellFormed(), 'UTF8')
    size = new TextEncoder().encode(input).length
    check(size <= limits.bytes, 'SIZE')
    text = input
  } else {
    check(input instanceof Uint8Array, 'UTF8')
    size = input.byteLength
    check(size <= limits.bytes, 'SIZE')
    try {
      // Keep a BOM visible to the grammar, just like a string input.
      text = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(input)
    } catch {
      throw new PatchError('UTF8')
    }
  }
  let value
  try {
    value = parse(text)
  } catch (error) {
    if (error instanceof PatchError) throw error
    throw new PatchError('JSON')
  }
  if (value?.format === 'tzdm.rack' && value.version === 3) return { text, value, legacy: false }
  check((value?.format === 'tzdm.rack' && [1, 2].includes(value.version)) ||
    (value?.format === 'tzdm.patch' && value.version === 1), 'VERSION')
  check(size <= limits.legacyBytes, 'SIZE')
  return { text, value, legacy: true }
}
