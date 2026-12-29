import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { run as runTests } from 'node:test'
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
function tests(dir, { privateApp = false, catalogueTest } = {}) {
  const paths = files(dir).map(path => path.slice(dir.length + 1))
  const manifest = 'rack-tests.json'
  const shared = paths.includes(manifest) ? JSON.parse(readFileSync(join(dir, manifest))) : {}
  assert(shared && typeof shared === 'object' && !Array.isArray(shared), manifest)
  const suite = new Set(paths.filter(path => path.endsWith('.test.mjs')))
  const registered = new Set()
  // CAT's contract bridge is outside trials. Its viewer check is also run
  // against the built site. No other file inherits this registration.
  const catalogue = ['source/catalogue.py', 'source/test_catalogue.py', 'source/check-viewer.mjs']
  if (catalogueTest && (present(catalogueTest) || catalogue.some(path => paths.includes(path)))) {
    assert(lstatSync(catalogueTest, { throwIfNoEntry: false })?.isFile(), 'Missing CAT contract test')
    for (const path of catalogue) {
      assert(paths.includes(path) && !Object.hasOwn(shared, path), 'Invalid CAT source mapping: ' + path)
      assert(readFileSync(join(dir, path), 'utf8').trim(), 'Empty CAT source: ' + path)
      registered.add(path)
    }
  }
  for (const [source, test] of Object.entries(shared)) {
    assert(paths.includes(source) && !suite.has(source) && suite.has(test), 'Invalid test mapping for ' + source)
  }
  for (const source of paths) {
    if (suite.has(source) || registered.has(source) || (privateApp && source === 'verify.mjs')) continue
    if (!/\.(?:[cm]?[jt]sx?|c|cpp|cc|cxx|h|hh|hpp|hxx|m|mm|swift|zig|py)$/i.test(source)) continue
    const test = shared[source] ?? source.replace(/\.[^.]+$/, '.test.mjs')
    assert(suite.has(test), 'Missing test for ' + join(dir, source))
  }
  const selected = [...suite].map(path => join(dir, path))
  if (registered.size) selected.push(catalogueTest)
  assert(privateApp || selected.length, 'No tests in ' + dir)
  return selected
}

function publicFile(path, bytes) {
  assert(!/rack-private|better-auth|node_modules|(?:^|\/)(?:worker|server|verify)\.[cm]?[jt]sx?$|\.server\.|\.env|wrangler\./i.test(path), path)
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

// Node reports a successful file wrapper even for empty files. Only the
// per-file summary counts actual tests, excluding skips, todos and suites.
async function checkTests(suite) {
  const pending = new Set(suite)
  let success = false
  for await (const { type, data } of runTests({
    files: [...pending], cwd: root, signal: AbortSignal.timeout(180_000)
  })) {
    if (type === 'test:fail') console.error(data.file, data.name, data.details.error)
    if (type !== 'test:summary') continue
    if (!data.file) success = data.success
    else if (data.success && data.counts.passed > 0) pending.delete(data.file)
  }
  assert(success, 'Rack test run failed')
  assert(!pending.size, 'No executed passing tests in ' + [...pending].join(', '))
}

async function negativeFixtures() {
  const dir = mkdtempSync(join(tmpdir(), 'rack-checks-'))
  try {
    const passing = join(dir, 'one.test.mjs')
    writeFileSync(passing, "import { test } from 'node:test'; test('one', t => t.assert.ok(true))")
    for (const ext of ['mjs', 'c', 'cxx', 'swift']) {
      const source = join(dir, 'two.' + ext)
      writeFileSync(source, '')
      assert.throws(() => tests(dir), /Missing test for .*two\./)
      rmSync(source)
    }
    const trials = join(dir, 'trials')
    mkdirSync(join(trials, 'source'), { recursive: true })
    for (const file of ['catalogue.py', 'test_catalogue.py', 'check-viewer.mjs']) {
      writeFileSync(join(trials, 'source', file), '1')
    }
    const catalogueTest = join(dir, 'trial-source.test.mjs')
    const discover = () => tests(trials, { catalogueTest })
    assert.throws(discover, /Missing CAT contract test/)
    for (const body of ['', "test.skip('skip', () => {})", "test.todo('todo')"]) {
      writeFileSync(catalogueTest, body && "import { test } from 'node:test'; " + body)
      assert.deepEqual(discover(), [catalogueTest])
      await assert.rejects(checkTests([passing, ...discover()]), /No executed passing tests in .*trial-source\.test\.mjs/)
    }
    writeFileSync(catalogueTest, readFileSync(passing))
    writeFileSync(join(trials, 'source/future.py'), '')
    assert.throws(discover, /Missing test for .*future\.py/)
    writeFileSync(join(trials, 'source/future.test.mjs'), readFileSync(passing))
    await checkTests(discover())
    assert.throws(() => packRunner(dir), /Missing pack runner/)
    for (const file of ['auth.server.js', 'auth.server.ts', 'worker.mts', 'server.tsx']) {
      writeFileSync(join(dir, file), '')
      assert.throws(() => scan(dir), { message: file })
      rmSync(join(dir, file))
    }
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
  await negativeFixtures()
  await checkWorker(script)
  const suite = tests(app, { privateApp: true })
  if (!mode) {
    for (const name of ['midi', 'trials', 'host-parity']) {
      const dir = join(root, 'software', name)
      const catalogueTest = name === 'trials' ? join(root, 'software/contracts/test/trial-source.test.mjs') : undefined
      if (present(dir) || (catalogueTest && present(catalogueTest))) suite.push(...tests(dir, { catalogueTest }))
    }
    const packs = join(root, 'software/packs')
    if (present(packs)) run([packRunner(packs), '--all'])
    const dist = join(root, 'doc/dist')
    if (present(dist)) {
      scan(dist)
      const viewer = join(root, 'software/trials/source/check-viewer.mjs')
      if (present(viewer)) run([viewer])
    }
  }
  if (suite.length) await checkTests(suite)
  console.log('Rack isolation checks passed')
}

await main(process.argv[2])
