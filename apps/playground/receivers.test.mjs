// The private candidate build with the 14 receiver inputs of #104. The public
// build has none of this. browser.test.mjs covers that one.
import assert from 'node:assert/strict'
import { once } from 'node:events'
import { mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { createServer } from 'node:http'
import { tmpdir } from 'node:os'
import { extname, join } from 'node:path'
import { test } from 'node:test'
import { chromium } from 'playwright'
import { receivers } from '@tzdm/contracts/receivers'
import { openPatch, saveRack } from '@tzdm/contracts/rack-v3'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'

process.env.TZDM_RECEIVERS = '1'
const key = 'tzdm.playground.v3'

test('receivers build: 14 inputs in Rack and Diagram, sound, switch, upgrade and saved racks', {
  skip: process.env.ZIG ? false : 'Set ZIG to Zig 0.14.1 for the receivers build',
}, async t => {
  const { build } = await import('./build.mjs')
  const { receiverExample } = await import('./src/lessons.mjs')
  const temp = mkdtempSync(join(tmpdir(), 'tzdm-receivers-'))
  const dir = join(temp, 'dist')
  t.after(() => rmSync(temp, { recursive: true }))
  const hashes = build(dir)
  assert(Object.hasOwn(hashes, 'playground-audio/wide.wasm'))
  const mime = { '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml', '.js': 'text/javascript', '.wasm': 'application/wasm' }
  const server = createServer((req, res) => {
    const path = req.url.split('?')[0]
    const name = path === '/playground/' ? 'playground/index.html' : path.slice(1)
    if (!Object.hasOwn(hashes, name)) return res.writeHead(404).end()
    res.writeHead(200, { 'Content-Type': mime[extname(name)] }).end(readFileSync(join(dir, name)))
  }).listen(0, '127.0.0.1')
  await once(server, 'listening')
  t.after(() => server.close())
  const browser = await chromium.launch({ executablePath: process.env.CHROME })
  t.after(() => browser.close())
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } })
  page.setDefaultTimeout(10000)
  const errors = [], audio = []
  page.on('pageerror', e => errors.push(e.message))
  page.on('response', r => { if (r.url().includes('/playground-audio/')) audio.push([r.status(), r.url().split('/').at(-1)]) })
  const url = 'http://127.0.0.1:' + server.address().port + '/playground/'
  const saved = async () => openPatch(await page.evaluate(k => localStorage.getItem(k), key)).rack
  const act = name => page.getByRole('button', { name, exact: true }).click()
  async function capture(name) {
    if (!process.env.W_CAPTURES) return
    mkdirSync(process.env.W_CAPTURES, { recursive: true })
    await page.screenshot({ path: join(process.env.W_CAPTURES, name + '.png') })
  }
  await page.goto(url)

  await t.test('each of the 14 jacks takes a cable in both views', async () => {
    const example = JSON.parse(receiverExample().input)
    assert.equal(saveRack(example), receiverExample().input)
    for (const view of ['rack', 'diagram']) {
      for (const r of receivers) for (const [id, { ref }] of Object.entries(r.inputs)) {
        const rack = structuredClone(example)
        rack.sound.cables = []
        rack.sound.monitor = null
        const target = rack.sound.modules.find(m => m.model === r.model && m.id !== 'drive')
        await page.evaluate(([k, v]) => localStorage.setItem(k, v), [key, saveRack(rack)])
        await page.reload()
        if (view === 'diagram') await page.click('#diagram')
        const jack = page.locator(`#world [data-port="${target.id}.${id}"]`)
        assert.equal(await jack.getAttribute('data-ref'), ref)
        assert.equal(await jack.getAttribute('data-state'), 'editable')
        await page.locator('#world [data-port="drive.sin"]').focus()
        await page.keyboard.press('Enter')
        await act('Choose jack')
        await page.locator('#items .destination button').filter({ hasText: target.id + '.' + id }).first().click()
        await page.waitForFunction(k => JSON.parse(localStorage.getItem(k)).sound.cables.length === 1, key)
        assert.deepEqual((await saved()).sound.cables, [{ id: 'cable-1', from: 'drive.sin', to: target.id + '.' + id }])
        assert(await jack.evaluate(n => n.classList.contains('occupied')))
      }
    }
  })

  await t.test('the example plays all four models, and SYNC switches while it plays', async () => {
    await page.evaluate(() => localStorage.clear())
    await page.goto(url)
    await page.click('#lessons')
    await page.locator('#items button').filter({ hasText: /^New inputs/ }).click()
    await page.locator('[data-instance="mix"]').waitFor()
    await capture('receivers-rack')
    await page.click('#power')
    await page.waitForFunction(() => document.querySelector('#power').ariaPressed === 'true' || /Stop/.test(document.querySelector('#power').textContent))
    assert(audio.some(([status, name]) => status === 200 && name === 'wide.wasm'))
    assert(!audio.some(([, name]) => name === 'engine.wasm'))
    await page.click('#diagram')
    const volts = async id => {
      await page.locator(`#world [data-port="${id}"]`).focus()
      await page.waitForFunction(id => document.querySelector(`#world [data-port="${id}"] .volts`).classList.contains('live'), id)
      return parseFloat(await page.locator(`#world [data-port="${id}"] .volts`).textContent())
    }
    for (const id of ['source.fm', 'filter.gain-cv', 'mix.out']) {
      const seen = new Set()
      for (let i = 0; i < 12 && seen.size < 2; i++) { seen.add(await volts(id)); await page.waitForTimeout(60) }
      assert(seen.size > 1, id)
    }
    await capture('receivers-diagram')
    const sync = '#world [data-param="source.sync-mode"]'
    assert.equal(await page.getAttribute(sync, 'aria-valuetext'), 'HARD')
    await page.click('#rack')
    await page.locator(sync).focus()
    await page.keyboard.press('ArrowDown')
    await page.waitForFunction(s => document.querySelector(s).ariaValueText === 'OFF', sync)
    assert.equal((await saved()).sound.modules.find(m => m.id === 'source').params['sync-mode'], 0)
    // A drag steps the switch, and the sheet names its positions.
    const box = await page.locator(sync).boundingBox()
    const x = box.x + box.width / 2, y = box.y + box.height / 2
    await page.mouse.move(x, y)
    await page.mouse.down()
    await page.mouse.move(x, y - 8)
    await page.mouse.move(x, y - 30, { steps: 4 })
    await page.mouse.up()
    await page.waitForFunction(k => JSON.parse(localStorage.getItem(k)).sound.modules.find(m => m.id === 'source').params['sync-mode'] === 1, key)
    await page.locator(sync).click()
    await page.getByRole('button', { name: 'OFF', exact: true }).waitFor()
    assert.match(await page.innerText('#items'), /SOFT is unavailable/)
    await act('OFF')
    await page.waitForFunction(s => document.querySelector(s).ariaValueText === 'OFF', sync)
    await page.click('#power')
  })

  await t.test('an old rack keeps its revisions until the user switches one', async () => {
    await page.evaluate(([k, v]) => localStorage.setItem(k, v), [key, saveRack(openPatch(JSON.stringify(voiceLesson.patch)).rack)])
    await page.goto(url)
    const before = await saved()
    assert.equal(await page.locator('[data-instance="source"] [data-ref="J2"]').getAttribute('data-state'), 'unsupported')
    await page.locator('[data-instance="source"] [data-ref="J2"]').focus()
    await page.keyboard.press('Enter')
    await act('Switch to OSC 3 · FM / PWM / SYNC…')
    await act('Switch revision')
    await page.locator('#world [data-port="source.fm"]').waitFor()
    const after = await saved()
    const source = after.sound.modules.find(m => m.id === 'source')
    assert.deepEqual([source.revision, source.params.pw, source.params['sync-mode']], [3, .5, 0])
    assert.equal(source.params.hz, before.sound.modules.find(m => m.id === 'source').params.hz)
    assert.deepEqual(after.sound.cables, before.sound.cables)
    assert.deepEqual(after.sound.modules.filter(m => m.id !== 'source'), before.sound.modules.filter(m => m.id !== 'source'))
    await page.reload()
    await page.locator('#world [data-port="source.sync"]').waitFor()
    assert.deepEqual(await saved(), after)
  })
  assert.deepEqual(errors, [])
})
