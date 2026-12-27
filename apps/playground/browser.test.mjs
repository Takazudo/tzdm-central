import { synthetic } from './test/synthetic.mjs'
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { once } from 'node:events'
import { createServer } from 'node:http'
import { mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, extname } from 'node:path'
import { chromium } from 'playwright'
import { matrix, controls } from './test/navigation.mjs'
import { build } from './build.mjs'
import { geometry } from './test/geometry.mjs'
import { observe, initial, replay } from './test/audio.mjs'

const tune = '[data-param="source.hz"]'
const fold = '[data-param="tone.fold"]'
const saved = p => p.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v3')))
const centre = async node => {
  const { x, y, width, height } = await node.boundingBox()
  return { x: x + width / 2, y: y + height / 2 }
}
const writeCount = (p, n) => p.waitForFunction(n => window.writes === n, n)
const act = (p, name) => p.getByRole('button', { name, exact: true }).click()
const lesson2 = async p => {
  await p.click('#lessons')
  await p.locator('#items button').last().click()
  await p.locator('[data-instance="mix"]').waitFor()
}
async function capture(p, name) {
  if (!process.env.W_CAPTURES) return
  mkdirSync(process.env.W_CAPTURES, { recursive: true })
  await p.screenshot({ path: join(process.env.W_CAPTURES, name + '.png') })
}

async function live(page, wasm, touch, label) {
  const snapshots = [initial]
  const cdp = await page.context().newCDPSession(page)
  const send = (type, point) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: point ? [point] : [] })
  await page.click('#power')
  await page.waitForFunction(() => window.trace?.peak > 0)
  for (const [target, delta] of [[tune, 32], [fold, 20]]) {
    const hit = page.locator(target + ' .cap')
    const a = await centre(hit)
    const start = await page.evaluate(() => trace.events.length)
    if (touch) await send('touchStart', a)
    else {
      await page.mouse.move(a.x, a.y)
      await page.mouse.down()
    }
    for (let i = 1; i <= 8; i++) {
      const y = a.y - delta * i / 8
      if (touch) await send('touchMove', { x: a.x, y })
      else await page.mouse.move(a.x, y)
      await page.waitForTimeout(125)
    }
    const result = await page.evaluate(() => ({ trace, writes }))
    assert.equal(result.writes, snapshots.length - 1)
    assert.equal(result.trace.edits, snapshots.length)
    const stats = replay(wasm, result.trace, snapshots, start)
    console.log(label, target, result.trace.rate, 'Hz before release', stats)
    await capture(page, label + (target === tune ? '-tune' : '-fold'))
    if (touch) await send('touchEnd')
    else await page.mouse.up()
    await writeCount(page, snapshots.length)
    const rack = await saved(page)
    snapshots.push(rack)
    const id = target === tune ? 'source' : 'tone'
    assert.equal(rack.sound.modules.find(m => m.id === id).params[id === 'source' ? 'hz' : 'fold'],
      Number(await page.locator(target).getAttribute('aria-valuenow')))
    assert.equal(await page.evaluate(() => trace.edits), snapshots.length)
    await geometry(page, rack)
  }
  const a = await centre(page.locator(tune))
  await page.mouse.move(a.x, a.y)
  await page.mouse.down()
  await page.mouse.move(a.x, a.y - 24)
  await page.locator('#cancel').waitFor()
  await page.evaluate(() => document.querySelector('#stage').releasePointerCapture(1))
  await page.mouse.move(a.x + 8, a.y)
  await page.mouse.up()
  await page.waitForFunction(() => trace.events.some(e => e.type === 'cancelPreview' && e.code === 0))
  assert.equal(await page.evaluate(() => writes), 2)
  await geometry(page, snapshots[2])
  if (touch) await page.tap('#menu')
  await act(page, 'Undo')
  await writeCount(page, 3)
  assert.deepEqual((await saved(page)).sound, snapshots[1].sound)
  if (touch) await page.tap('#menu')
  await act(page, 'Undo')
  await writeCount(page, 4)
  assert.deepEqual((await saved(page)).sound, initial.sound)
  assert(await page.isDisabled('#undo'))
  await lesson2(page)
  await page.focus('[data-note="60"]')
  await page.keyboard.down('Space')
  await page.waitForFunction(() => trace.peak > 0)
  await page.click('#menu')
  await page.click('#panic')
  await page.waitForFunction(() => document.querySelector('#panic').textContent === 'Resume' && trace.peak === 0)
  await page.keyboard.up('Space')
  assert.equal(await page.getAttribute('[data-note="60"]', 'aria-pressed'), 'false')
  await page.click('#panic')
  await page.waitForTimeout(180)
  assert.equal(await page.evaluate(() => trace.peak), 0)
  await page.keyboard.press('Escape')
  assert.equal(await page.textContent('#power'), 'Start')
}

test('private /playground/ · panels, input, live audio, recovery and navigation', {
  skip: process.env.ZIG ? false : 'Set verified Zig 0.14.1 for browser checks',
}, async t => {
  const temp = mkdtempSync(join(tmpdir(), 'tzdm-browser-'))
  const dir = join(temp, 'dist')
  t.after(() => rmSync(temp, { recursive: true }))
  const hashes = build(dir)
  const mime = { '.js': 'text/javascript', '.svg': 'image/svg+xml', '.wasm': 'application/wasm',
    '.html': 'text/html', '.css': 'text/css' }
  const server = createServer((req, res) => {
    const path = req.url === '/playground/' ? 'playground/index.html' : req.url.slice(1)
    if (!Object.hasOwn(hashes, path)) return res.writeHead(404).end()
    res.writeHead(200, { 'Content-Type': mime[extname(path)],
      'Content-Security-Policy': "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; img-src 'self' data:" })
    res.end(readFileSync(join(dir, path)))
  })
  server.listen(0, '127.0.0.1')
  await once(server, 'listening')
  t.after(() => server.close())
  const url = 'http://127.0.0.1:' + server.address().port + '/playground/'
  const wasm = await WebAssembly.compile(readFileSync(join(dir, 'playground-audio/engine.wasm')))
  const browser = await chromium.launch({ executablePath: process.env.CHROME })
  t.after(() => browser.close())
  const errors = []
  console.log('Chromium', browser.version())
  await synthetic(browser)
  for (const colorScheme of ['light', 'dark']) {
    for (const [width, height, deviceScaleFactor] of [[1440, 990, 1], [390, 844, 2]]) {
      const page = await browser.newPage({ viewport: { width, height }, colorScheme, deviceScaleFactor,
        hasTouch: true, locale: 'en-US' })
      page.setDefaultTimeout(6000)
      page.on('pageerror', e => errors.push(e.message))
      await page.addInitScript(observe)
      await page.goto(url)
      const label = width + '-' + colorScheme
      await matrix(page, url, colorScheme, capture)
      await controls(page, url)
      await page.close()
      const performance = await browser.newPage({ viewport: { width, height }, colorScheme, deviceScaleFactor,
        hasTouch: true, locale: 'en-US' })
      performance.setDefaultTimeout(6000)
      performance.on('pageerror', e => errors.push(e.message))
      await performance.addInitScript(observe)
      await performance.goto(url)
      await live(performance, wasm, width === 390, label)
      await performance.close()
      assert.deepEqual(errors, [])
    }
  }
})
