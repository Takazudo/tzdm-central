import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createServer } from 'node:http'
import { once } from 'node:events'
import { join } from 'node:path'
import { chromium } from 'playwright'
import { lesson } from '../../contracts/lesson.mjs'
import { migrateStudy } from '../../contracts/patch.mjs'
import { compileRack } from '../../engine/compile.mjs'

export async function testBrowser(directory, module) {
  // Only the two built assets and the host's reviewed imports are served.
  const files = new Map()
  for (const name of ['web/rack', 'contracts/models', 'contracts/variants', 'contracts/patch', 'engine/compile'])
    files.set('/' + name + '.mjs', readFileSync(new URL('../../' + name + '.mjs', import.meta.url)))
  for (const asset of ['worklet.js', 'engine.wasm'])
    files.set('/playground-audio/' + asset, readFileSync(join(directory, asset)))
  const requests = []
  let missing = true
  const server = createServer((req, res) => {
    const path = req.url
    requests.push(path)
    if (path === '/') {
      res.writeHead(200, {
        'Content-Type': 'text/html',
        'Content-Security-Policy': "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'",
      })
      return res.end('<!doctype html><title>Audio test</title><button>Start</button>')
    }
    if (!files.has(path) || (missing && path.endsWith('.wasm'))) return res.writeHead(404).end()
    res.writeHead(200, { 'Content-Type': path.endsWith('.wasm') ? 'application/wasm' : 'text/javascript' })
    res.end(files.get(path))
  })
  server.listen(0, '127.0.0.1')
  await once(server, 'listening')
  let browser
  try {
    browser = await chromium.launch({ executablePath: process.env.CHROME })
    const page = await browser.newPage()
    const errors = []
    page.on('pageerror', error => errors.push(error.message))
    await page.goto('http://127.0.0.1:' + server.address().port)
    const initial = migrateStudy(lesson.patch)
    await page.evaluate(async rack => {
      const { mountRack } = await import('/web/rack.mjs')
      window.audio = mountRack(rack, { sampleRate: 48000 })
      window.scopes = []
      audio.onScope(packet => {
        scopes.push({ ...packet, samples: [...packet.samples], generation: audio.state.generation })
        if (scopes.length > 80) scopes.splice(1, 1)
      })
      document.querySelector('button').onclick = () => audio.start().catch(e => { window.failure = e.message })
    }, initial)
    assert.equal(requests.some(path => path.startsWith('/playground-audio/')), false)
    await page.click('button')
    await page.waitForFunction(() => window.failure)
    assert.match(await page.evaluate(() => failure), /404/)
    missing = false
    await page.click('button')
    await page.waitForFunction(() => scopes.length || audio.state.phase === 'error')
    const info = await page.evaluate(() => ({
      phase: audio.state.phase, error: audio.state.error, requested: audio.state.requestedRate,
      actual: audio.state.sampleRate, isolated: crossOriginIsolated, first: scopes[0],
    }))
    assert.equal(info.phase, 'running', info.error)
    assert.equal(info.isolated, false)
    assert.equal(info.first.frame, 0)
    assert.ok(info.first.peak > 0 && info.first.peak <= 0.25)
    // Check the graph's first complete real scope against a fresh offline instance.
    const api = new WebAssembly.Instance(module).exports
    const engine = api.tzdm_create(info.actual)
    const ptr = api.tzdm_plan_buffer(engine)
    new Uint8Array(api.memory.buffer, ptr, api.tzdm_plan_bytes()).set(compileRack(initial, 1))
    assert.equal(api.tzdm_stage(engine, ptr), 0)
    const monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(engine), 2048)
    for (let i = 0; i < info.first.samples.length; i += 2048) {
      const count = Math.min(2048, info.first.samples.length - i)
      assert.equal(api.tzdm_render(engine, count), 0)
      assert.deepEqual(info.first.samples.slice(i, i + count), [...monitor.slice(0, count)])
    }
    api.tzdm_destroy(engine)
    const assets = requests.filter(p => p.startsWith('/playground-audio/')).length
    await page.evaluate(async () => {
      await audio.schedule('source', 'hz', 220, 257)
      const original = audio.state.active
      const reroute = structuredClone(original)
      reroute.sound.cables[1].to = 'tone.bias-cv'
      const pending = audio.commit(reroute, original)
      if (audio.state.active !== original || audio.state.undo.length) throw new Error('Premature adoption')
      await pending
    })
    await page.waitForFunction(() => scopes.filter(p => p.generation === 2).length >= 2)
    assert.ok(await page.evaluate(() => scopes.at(-1).peak > 0))
    for (const [generation, change] of [[3, 'unplug'], [4, 'mute'], [5, 'restore']]) {
      await page.evaluate(async change => {
        const rack = structuredClone(audio.state.active)
        if (change === 'unplug') rack.sound.cables.pop()
        if (change === 'mute') rack.sound.monitor = null
        if (change === 'restore') return audio.undo()
        await audio.commit(rack)
      }, change)
      await page.waitForFunction(g => scopes.filter(p => p.generation === g).length >= 2, generation)
      const peak = await page.evaluate(() => scopes.at(-1).peak)
      if (change === 'mute') assert.equal(peak, 0)
      else assert.ok(peak > 0 && peak <= 0.25)
    }
    assert.equal(requests.filter(p => p.startsWith('/playground-audio/')).length, assets)
    await page.keyboard.press('Escape')
    assert.equal(await page.evaluate(() => audio.state.phase), 'stopped')
    const final = await page.evaluate(() => {
      audio.dispose()
      return { phase: audio.state.phase, windows: scopes.length }
    })
    assert.equal(final.phase, 'stopped')
    assert.deepEqual(errors, [])
    console.log('Running Chromium', browser.version(), 'AudioWorklet, requested/actual Hz',
      info.requested, info.actual, 'first window exact,', final.windows, 'scope windows, peak', info.first.peak)
  } finally {
    await browser?.close()
    server.close()
    server.closeAllConnections()
  }
}
