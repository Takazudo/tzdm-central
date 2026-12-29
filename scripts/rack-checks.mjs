import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { lstatSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('../', import.meta.url))
const app = join(root, 'apps/rack-private')
const requirePrivate = createRequire(join(app, 'package.json'))
const { build } = requirePrivate('esbuild')

async function bundle(platform) {
  const result = await build({
    absWorkingDir: app, stdin: {
      contents: "export { default } from '@tzdm/rack-private/worker'",
      resolveDir: app
    },
    platform, conditions: platform === 'neutral' ? ['workerd'] : [],
    external: platform === 'neutral' ? ['node:*'] : [],
    format: 'esm', bundle: true, write: false, logLevel: 'silent'
  })
  return result.outputFiles[0].text
}

async function checkWorker(script) {
  await assert.rejects(bundle('browser'), /Could not resolve "@tzdm\/rack-private\/worker"/)
  const { Miniflare, convertV4MiniflareOptions } = requirePrivate('miniflare')
  let attempts = 0
  const worker = new Miniflare(convertV4MiniflareOptions({
    script, modules: true, compatibilityDate: '2026-12-01',
    compatibilityFlags: ['nodejs_compat'],
    outboundService() {
      attempts++
      return new Response(null, { status: 403 })
    }
  }))
  const originalFetch = globalThis.fetch
  globalThis.fetch = () => {
    attempts++
    throw new Error('Unexpected network request')
  }
  try {
    const local = (await import('../apps/rack-private/verify.mjs')).default
    for (const path of ['/', '/api/auth/session', '/api/auth/sign-in/social']) {
      const url = 'https://synthetic.invalid' + path
      const init = { method: path.endsWith('social') ? 'POST' : 'GET' }
      for (const response of [await local.fetch(new Request(url, init)), await worker.dispatchFetch(url, init)]) {
        assert.equal(response.status, 404)
        assert.equal(response.headers.get('cache-control'), 'no-store')
        assert.equal(response.headers.has('set-cookie'), false)
        assert.equal(await response.text(), '')
      }
    }
    assert.equal(attempts, 0)
  } finally {
    globalThis.fetch = originalFetch
    await worker.dispose()
  }
}

function present(path) {
  return lstatSync(path, { throwIfNoEntry: false }) !== undefined
}

function files(dir, source = true) {
  assert(lstatSync(dir).isDirectory(), dir)
  return readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const path = join(dir, entry.name)
    if (entry.isDirectory()) return source && entry.name === 'node_modules' ? [] : files(path, source)
    assert(entry.isFile(), path)
    return [path]
  }).sort()
}

// Each source has a sibling test or an explicit shared test in rack-tests.json.
// Run shared tests once, and never infer an optional root from its runner.
function tests(dir, privateApp = false) {
  const paths = files(dir).map(path => path.slice(dir.length + 1))
  const manifest = 'rack-tests.json'
  const shared = paths.includes(manifest) ? JSON.parse(readFileSync(join(dir, manifest))) : {}
  assert(shared && typeof shared === 'object' && !Array.isArray(shared), manifest)
  const suite = new Set(paths.filter(path => path.endsWith('.test.mjs')))
  for (const [source, test] of Object.entries(shared)) {
    assert(paths.includes(source) && suite.has(test), 'Invalid test mapping for ' + source)
  }
  for (const source of paths) {
    if (suite.has(source) || (privateApp && source === 'verify.mjs')) continue
    if (!/\.(?:[cm]?[jt]sx?|cpp|cc|h|hpp|zig|py)$/.test(source)) continue
    const test = shared[source] ?? source.replace(/\.[^.]+$/, '.test.mjs')
    assert(suite.has(test), 'Missing test for ' + join(dir, source))
  }
  assert(privateApp || suite.size, 'No tests in ' + dir)
  return [...suite].map(path => join(dir, path))
}

function publicFile(path, bytes) {
  assert(!/rack-private|better-auth|node_modules|(?:^|\/)(?:worker|server|verify)\.[cm]?js$|\.server\.[cm]?js$|\.env|wrangler\./i.test(path), path)
  for (const marker of ['@tzdm/rack-private', 'better-auth', 'Private runtime fixture failed']) {
    assert(!bytes.includes(marker), 'Server code in ' + path)
  }
}

function packRunner(dir) {
  assert(lstatSync(dir).isDirectory(), dir)
  const runner = join(dir, 'runtime/check.mjs')
  assert(lstatSync(runner, { throwIfNoEntry: false })?.isFile(), 'Missing pack runner')
  assert(lstatSync(join(dir, 'runtime')).isDirectory())
  return runner
}

function scan(dist) {
  for (const path of files(dist, false)) publicFile(path.slice(dist.length + 1), readFileSync(path))
}

function negativeFixtures() {
  const dir = mkdtempSync(join(tmpdir(), 'rack-checks-'))
  try {
    writeFileSync(join(dir, 'one.test.mjs'), 'throw Error()')
    writeFileSync(join(dir, 'two.mjs'), 'export default 2')
    assert.throws(() => tests(dir), /Missing test for .*two.mjs/)
    assert.throws(() => packRunner(dir), /Missing pack runner/)
    writeFileSync(join(dir, 'auth.server.js'), '')
    assert.throws(() => scan(dir), /auth\.server\.js/)
    writeFileSync(join(dir, 'app.js'), 'import "better-auth/cookies"')
    assert.throws(() => scan(dir), /Server code in app.js/)
  } finally {
    rmSync(dir, { recursive: true })
  }
}

function run(args) {
  execFileSync(process.execPath, args, { cwd: root, stdio: 'inherit', timeout: 180_000 })
}

async function main(mode) {
  assert([undefined, '--private', '--build'].includes(mode))
  const script = await bundle('neutral')
  console.log('Local rack Worker bytes', Buffer.byteLength(script))
  if (mode === '--build') return
  negativeFixtures()
  await checkWorker(script)
  const suite = tests(app, true)
  if (!mode) {
    for (const name of ['midi', 'trials', 'host-parity']) {
      const dir = join(root, 'software', name)
      if (present(dir)) suite.push(...tests(dir))
    }
    const packs = join(root, 'software/packs')
    if (present(packs)) run([packRunner(packs), '--all'])
    const dist = join(root, 'doc/dist')
    if (present(dist)) scan(dist)
  }
  if (suite.length) run(['--test', ...suite])
  console.log('Rack isolation checks passed')
}

await main(process.argv[2])
