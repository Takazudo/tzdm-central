import assert from 'node:assert/strict'
import { once } from 'node:events'
import { mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { createServer } from 'node:http'
import { registerHooks } from 'node:module'
import { tmpdir } from 'node:os'
import { extname, join } from 'node:path'
import { test } from 'node:test'
import { chromium } from 'playwright'

test('only declared workspace edges and explicit exports, including legacy relative imports', async () => {
  const owners = new Map()
  const packages = new Map()
  for (const dir of ['apps/playground', ...['contracts', 'engine', 'web', 'editor', 'panels'].map(d => 'software/' + d)]) {
    const base = new URL('../../' + dir + '/', import.meta.url)
    const pkg = JSON.parse(readFileSync(new URL('package.json', base)))
    assert.equal(pkg.private, true)
    packages.set(pkg.name, pkg)
    for (const [key, path] of Object.entries(pkg.exports)) {
      assert.match(key, /^\.\/[a-z0-9-]+$/)
      assert.equal(path, key + '.mjs')
      owners.set(new URL(path, base).href, pkg)
    }
  }
  const app = packages.get('@tzdm/playground')
  owners.set(new URL('build.mjs', import.meta.url).href, app)
  for (const pkg of packages.values()) {
    for (const [name, spec] of Object.entries(pkg.dependencies ?? {})) {
      assert(packages.has(name), name)
      assert.equal(spec, 'workspace:*')
    }
  }
  const hook = registerHooks({
    resolve(specifier, context, next) {
      const result = next(specifier, context)
      const from = owners.get(context.parentURL)
      if (from && !result.url.startsWith('node:')) {
        const to = owners.get(result.url)
        assert(to, 'Non-exported source: ' + result.url)
        if (from !== to) assert.equal(from.dependencies?.[to.name], 'workspace:*')
        if (from === app) assert(specifier.startsWith('@tzdm/'), specifier)
      }
      return result
    },
  })
  try {
    await import('./build.mjs')
    await import('@tzdm/web-audio/rack')
    await assert.rejects(import('@tzdm/web-audio/editor'), { code: 'ERR_PACKAGE_PATH_NOT_EXPORTED' })
  } finally {
    hook.deregister()
  }
})

test('standalone build, exact files, no implicit requests or docs host', {
  skip: process.env.ZIG ? false : 'Set ZIG to Zig 0.14.1 for the dual-lesson build',
}, async t => {
  const { build, inventory } = await import('./build.mjs')
  const temp = mkdtempSync(join(tmpdir(), 'tzdm-app-'))
  const dir = join(temp, 'dist')
  t.after(() => rmSync(temp, { recursive: true }))
  const hashes = build(dir)
  assert.equal(Object.keys(hashes).length, 9)
  assert.deepEqual(build(dir), hashes)
  const mime = { '.html': 'text/html', '.svg': 'image/svg+xml', '.js': 'text/javascript', '.wasm': 'application/wasm' }
  const server = createServer((req, res) => {
    const name = req.url === '/playground/' ? 'playground/index.html' : req.url.slice(1)
    if (!Object.hasOwn(hashes, name)) return res.writeHead(404).end()
    res.writeHead(200, { 'Content-Type': mime[extname(name)] }).end(readFileSync(join(dir, name)))
  })
  server.listen(0, '127.0.0.1')
  await once(server, 'listening')
  t.after(() => server.close())
  const browser = await chromium.launch({ executablePath: process.env.CHROME })
  t.after(() => browser.close())
  const page = await browser.newPage()
  const requests = []
  page.on('request', request => requests.push(request.url()))
  const url = 'http://127.0.0.1:' + server.address().port + '/playground/'
  await page.goto(url)
  assert.deepEqual(await page.locator('li').allTextContents(), [
    'Folding a triangle · 20 HP · 2 cables', 'One envelope, two jobs · 40 HP · 8 cables',
  ])
  assert.deepEqual(requests, [url])
  for (const name of Object.keys(hashes)) {
    const response = await fetch(new URL('/' + name, url))
    assert.equal(response.headers.get('content-type'), mime[extname(name)])
    assert.deepEqual(Buffer.from(await response.arrayBuffer()), readFileSync(join(dir, name)))
  }
  const leak = join(dir, 'playground/test.map')
  writeFileSync(leak, 'TZDM_CANARY_7b400')
  assert.throws(() => inventory(dir), /Unexpected output/)
  rmSync(leak)
  const engine = join(dir, 'playground-audio/engine.wasm')
  rmSync(engine)
  symlinkSync('worklet.js', engine)
  assert.throws(() => build(dir), /Unexpected output/)
})
