import { copyFileSync, mkdirSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { build, buildWide, receivers as feature } from '../engine/build.mjs'

// The host and contracts are bundled with the consuming site. Only these
// three files need their own same-origin URLs. Never use a cached engine.
// The lessons and older patches play on engine.wasm, the rack on wide.wasm.
export function buildAudio(directory) {
  mkdirSync(directory, { recursive: true })
  build('wasm', join(directory, 'engine.wasm'))
  buildWide('wasm', join(directory, 'wide.wasm'), false, [feature])
  copyFileSync(new URL('worklet.mjs', import.meta.url), join(directory, 'worklet.js'))
}

if (import.meta.main) {
  if (!process.argv[2]) throw new Error('Usage: node software/web/build.mjs OUTPUT_DIRECTORY')
  buildAudio(resolve(process.argv[2]))
}
