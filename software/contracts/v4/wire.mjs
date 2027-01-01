import { freeze } from '../models.mjs'
import { check, limits as old, PatchError } from '../v3/wire.mjs'

export const limits = freeze({ ...old, v3Bytes: old.bytes, bytes: 256 * 1024,
  groups: 32, midi: 32, boundaries: 64, label: 80 })

export function label(value, path) {
  check(typeof value === 'string' && value.length <= 2 * limits.label &&
    value.isWellFormed() && value.trim() && !/\p{Cc}/u.test(value) &&
    value.normalize('NFC') === value && [...value].length <= limits.label, 'RANGE', path)
}

export function encoded(text) {
  check(text.length <= limits.bytes, 'SIZE')
  const bytes = new TextEncoder().encode(text)
  check(bytes.length <= limits.bytes, 'SIZE')
  return bytes
}

// Tokenize strings before JSON.parse can collapse differently escaped keys.
// Syntax errors (including a leading BOM) belong to the JSON grammar.
function parse(text) {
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
      while (/[ \n\r\t]/.test(text[next])) next++
      if (text[next] !== ':') continue
      const key = JSON.parse(text.slice(start, i + 1))
      check(!keys.has(key), 'MEMBER')
      keys.add(key)
    }
  }
  return JSON.parse(text)
}

export function read(input) {
  let text
  if (typeof input === 'string') {
    check(input.length <= limits.bytes, 'SIZE')
    check(input.isWellFormed(), 'UTF8')
    encoded(input)
    text = input
  } else {
    check(input instanceof Uint8Array, 'UTF8')
    check(input.byteLength <= limits.bytes, 'SIZE')
    try {
      text = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(input)
    } catch {
      throw new PatchError('UTF8')
    }
  }
  try {
    return { text, value: parse(text) }
  } catch (error) {
    if (error instanceof PatchError) throw error
    throw new PatchError('JSON')
  }
}
