import { copyFileSync, mkdirSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { build } from '../engine/build.mjs'

// The host and contracts are bundled with the consuming site. Only these
// two files need their own same-origin URLs. Never use a cached engine.
export function buildAudio(directory) {
  mkdirSync(directory, { recursive: true })
  build('wasm', join(directory, 'engine.wasm'))
  copyFileSync(new URL('worklet.mjs', import.meta.url), join(directory, 'worklet.js'))
}

if (import.meta.main) {
  if (!process.argv[2]) throw new Error('Usage: node software/web/build.mjs OUTPUT_DIRECTORY')
  buildAudio(resolve(process.argv[2]))
}
