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
  // rack-v3 is an exported barrel. Its five private files can only be
  // reached from another contracts module, never across a package edge.
  const internal = new Set(['wire', 'document', 'commands', 'legacy', 'layout'].map(name =>
    new URL('../../software/contracts/v3/' + name + '.mjs', import.meta.url).href))
  for (const path of internal) owners.set(path, packages.get('@tzdm/contracts'))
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
      if (from === app && specifier === 'esbuild') {
        assert.equal(app.devDependencies.esbuild, '0.28.2')
        return result
      }
      if (from && !result.url.startsWith('node:')) {
        const to = owners.get(result.url)
        assert(to, 'Non-exported source: ' + result.url)
        if (internal.has(result.url)) assert.equal(from, to)
        if (from !== to) assert.equal(from.dependencies?.[to.name], 'workspace:*')
        if (from === app) assert(specifier.startsWith('@tzdm/'), specifier)
      }
      return result
    },
  })
  try {
    const { inputs } = await import('./build.mjs')
    for (const [name, file] of Object.entries(inputs)) {
      if (!name.startsWith('src/')) continue
      for (const { path, original } of file.imports) {
        if (path.startsWith('src/') || path === '<define:PANEL_INDEX>') continue
        assert(original.startsWith('@tzdm/'))
        const resolved = import.meta.resolve(original)
        assert.equal(new URL(path, import.meta.url).href, resolved)
        assert.equal(app.dependencies[owners.get(resolved).name], 'workspace:*')
      }
    }
    await import('@tzdm/editor/session')
    await import('@tzdm/web-audio/session')
    await import('@tzdm/web-audio/rack')
    await assert.rejects(import('@tzdm/web-audio/editor'), { code: 'ERR_PACKAGE_PATH_NOT_EXPORTED' })
  } finally {
    hook.deregister()
  }
})

test('standalone build, exact files, no implicit audio requests or docs host', {
  skip: process.env.ZIG ? false : 'Set ZIG to Zig 0.14.1 for the dual-lesson build',
}, async t => {
  const { build, inventory } = await import('./build.mjs')
  const temp = mkdtempSync(join(tmpdir(), 'tzdm-app-'))
  const dir = join(temp, 'dist')
  t.after(() => rmSync(temp, { recursive: true }))
  const hashes = build(dir)
  assert.equal(Object.keys(hashes).length, 12)
  assert.deepEqual(build(dir), hashes)
  const mime = { '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml', '.js': 'text/javascript', '.wasm': 'application/wasm' }
  const server = createServer((req, res) => {
    const [pathname] = req.url.split('?')
    const name = pathname === '/playground/' ? 'playground/index.html' : pathname.slice(1)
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
  assert.equal(await page.locator('.face').count(), 0)
  assert.deepEqual(requests.sort(), [url, url + 'app.js', url + 'style.css'].sort())
  await page.goto(url + '?lesson=01')
  assert.equal(await page.locator('.face').count(), 3)
  await page.click('#lessons')
  const choices = await page.locator('#items button').allTextContents()
  assert.equal(choices.length, 5)
  assert.match(choices[2], /^Patch lab/)
  assert.match(choices[3], /^One oscillator, several jobs/)
  assert.match(choices[4], /^New inputs/)
  assert.deepEqual(choices.slice(0, 2), [
    '01 · Folding a triangle · 20 HP · 2 cables', '02 · One envelope, two jobs · 40 HP · 8 cables',
  ])
  assert.deepEqual(requests.sort(), [url, url + '?lesson=01', url + 'app.js', url + 'style.css', ...['app.js', 'style.css', ...['osc', 'ar', 'fold']
    .map(id => 'panels/tzdm-' + id + '-3u.svg')].map(name => url + name)].sort())
  await page.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
  await page.waitForLoadState('networkidle')
  assert.equal(await page.locator('.face').count(), 6)
  assert.deepEqual(requests.sort(), [url, url + '?lesson=01', url + 'app.js', url + 'style.css', ...Object.keys(hashes)
    .filter(name => name.startsWith('playground/') && !name.endsWith('html'))
    .map(name => new URL('/' + name, url).href)].sort())
  for (const name of Object.keys(hashes)) {
    const response = await fetch(new URL('/' + name, url))
    assert.equal(response.headers.get('content-type'), mime[extname(name)])
    assert.deepEqual(Buffer.from(await response.arrayBuffer()), readFileSync(join(dir, name)))
  }
  const { splitChecks, virtualDrop } = await import('./test/split.mjs')
  await splitChecks(browser, url)
  await virtualDrop(browser, url)
  const leak = join(dir, 'playground/test.map')
  writeFileSync(leak, 'TZDM_CANARY_7b400')
  assert.throws(() => inventory(dir), /Unexpected output/)
  rmSync(leak)
  const engine = join(dir, 'playground-audio/engine.wasm')
  rmSync(engine)
  symlinkSync('worklet.js', engine)
  assert.throws(() => build(dir), /Unexpected output/)
})

test('only exact lesson values and free contiguous HP spans', async () => {
  const { launch, lessons, emptyRack } = await import('./src/lessons.mjs')
  const { nearestSpan } = await import('./src/placement.mjs')
  assert.equal(launch('').fallback, emptyRack)
  for (const item of lessons) assert.equal(launch('?lesson=' + item.id).initial, item.input)
  for (const query of ['1', '01%20', '01&lesson=01', '02&lesson=', '03', 'file.json']) {
    assert.equal(launch('?lesson=' + query).invalid, true)
    assert.equal(launch('?lesson=' + query).initial, undefined)
  }
  const target = { rows: [{ id: 'one', u: 1, hp: 84 }, { id: 'r', u: 3, hp: 20 }], left: 7 }
  const variant = { hp: 6, units: 3 }
  const peers = [{ id: 'locked', row: 'r', left: 8, locked: true }]
  assert.deepEqual(nearestSpan(target, variant, peers, () => 4), { row: 'r', left: 2 })
  assert.deepEqual(nearestSpan({ ...target, left: 7.1 }, variant, peers, () => 4), { row: 'r', left: 12 })
  assert.equal(nearestSpan(target, { ...variant, hp: 9 }, peers, () => 4), undefined)
  assert.equal(nearestSpan({ ...target, left: 1.5 }, variant, [], () => 0).left, 1)
})

test('Panel capabilities expose all 924 voltage paths from either end with exact sparse slots', async () => {
  const { descriptor, openPatch } = await import('@tzdm/contracts/rack-v3')
  const { createInstance } = await import('@tzdm/contracts/rack-v2')
  const { registry } = await import('@tzdm/contracts/registry-v3')
  const { variants } = await import('@tzdm/contracts/variants')
  const { manifest } = await import('@tzdm/panels/manifest')
  const { panelParts, socket, reduce } = await import('@tzdm/editor/commands')
  const { compilePhysicalRack } = await import('@tzdm/engine/compile-v3')
  const { pickup } = await import('./src/plugs.mjs')
  const { examples } = await import('./src/lessons.mjs')
  const index = manifest({ variants, registry, descriptor })
  const ports = new Map(), modules = [], disabled = []
  for (const [address, spec] of Object.entries(descriptor.sources)) ports.set(address, { part: { address, spec } })
  for (const { code, model, variant, slots } of descriptor.registry.filter(e => e.code <= 8)) for (const prefix of ['a', 'b']) {
    const m = createInstance(prefix + code, variant.model, model.revision)
    modules.push(m)
    for (const part of panelParts(index, m)) {
      if (!['in', 'out'].includes(part.kind)) continue
      if (!part.enabled) {
        assert.equal(part.address, null)
        disabled.push({ part })
        continue
      }
      assert.equal(slots[part.group][part.slot], part.id)
      assert.equal(part.address, m.id + '.' + part.id)
      assert.equal(part.spec.direction, part.kind)
      ports.set(part.address, { part })
    }
  }
  assert.equal(ports.get('a4.pitch').part.slot, 1)
  assert.equal(ports.get('a5.sig').part.slot, 1)
  const active = openPatch(JSON.stringify({ format: 'tzdm.rack', version: 2,
    sound: { modules, cables: [], monitor: 'a4.tri' } })).rack
  const state = { active, mode: 'physical', audio: { phase: 'stopped' } }
  let starts = 0, self = 0
  for (const [address, item] of ports) {
    const start = pickup(state, item)
    const opposite = socket(active, address).direction === 'in' ? 'out' : 'in'
    const { free, occupied } = start.choices(ports)
    assert.equal(free.length, opposite === 'out' ? 42 : 22)
    assert.equal(occupied.length, 0)
    for (const [end, target] of ports) {
      const eligible = socket(active, end).direction === opposite
      assert.equal(!start.reason(target), eligible)
      assert.equal(free.includes(target), eligible)
      if (!eligible) continue
      starts++
      if (address.split('.')[0] === end.split('.')[0]) self++
    }
    for (const target of disabled) assert(start.reason(target))
  }
  assert.deepEqual([starts, self], [1848, 96])
  for (const address of ['a1.pitch', 'a2.sig', 'a4.fm', 'a5.trigger', 'b7.hp', 'b8.in2', '@test.clock'])
    assert.throws(() => socket(active, address))
  const lab = examples[0].rack
  const inputs = ['source.pitch', 'motion.sig', 'tone.in', 'tone.fold-cv', 'tone.bias-cv',
    'split.a-in', 'split.b-in', 'filter.in', 'filter.freq-cv', 'mix.in1', 'mix.cv1']
  for (const wave of ['sin', 'tri', 'saw', 'pul']) for (const end of inputs) {
    const rack = reduce(lab, { type: 'connect', start: 'source.' + wave, end })
    assert.equal(compilePhysicalRack(rack, 1).length, 3088)
    assert.equal(rack.sound.monitor, 'source.tri')
    assert.equal(rack.sound.cables.length, 1)
  }
})
