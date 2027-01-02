import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { buildAudio } from './build.mjs'
import { processor, testProcessor } from './test/processor.mjs'
import { testReceiverProcessor } from './test/receivers.mjs'
import { testHost } from './test/host.mjs'
import { testBrowser } from './test/browser.mjs'

execFileSync(process.execPath, ['--test', 'test/*.test.mjs'], {
  cwd: new URL('../editor/', import.meta.url), stdio: 'inherit',
})

const directory = mkdtempSync(join(tmpdir(), 'tzdm-audio-'))
try {
  const receivers = !!process.env.ZIG
  buildAudio(directory, { receivers })
  const wasm = readFileSync(join(directory, 'engine.wasm'))
  const module = await WebAssembly.compile(wasm)
  testProcessor(module)
  const wide = receivers && await WebAssembly.compile(readFileSync(join(directory, 'wide.wasm')))
  if (wide) testReceiverProcessor(wide, module, processor)
  await testHost(wasm)
  await testBrowser(directory, module, wide)
} finally {
  rmSync(directory, { recursive: true })
}
