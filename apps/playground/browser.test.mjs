import { jacks } from './test/jacks.mjs'
import { playTests } from './test/play.mjs'
import { diagramTests } from './test/diagram.mjs'
import { plugTests } from './test/plugs.mjs'
import { synthetic } from './test/synthetic.mjs'
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { once } from 'node:events'
import { createServer } from 'node:http'
import { mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, extname } from 'node:path'
import { chromium } from 'playwright'
import { matrix, cameras, controls, imports } from './test/navigation.mjs'
import { build } from './build.mjs'
import { geometry } from './test/geometry.mjs'
import { placementTests } from './test/placement.mjs'
import { placementReview } from './test/placement-review.mjs'
import { observe, initial, voice, replay } from './test/audio.mjs'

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
  await p.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
  await p.locator('[data-instance="mix"]').waitFor()
}
async function capture(p, name) {
  if (!process.env.W_CAPTURES) return
  mkdirSync(process.env.W_CAPTURES, { recursive: true })
  await p.screenshot({ path: join(process.env.W_CAPTURES, name + '.png') })
}

async function play(page, wasm, touch, label, rack, slow) {
  const snapshots = [rack]
  const cdp = await page.context().newCDPSession(page)
  const send = (type, point) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: point ? [point] : [] })
  if (rack === voice) await lesson2(page)
  if (slow) {
    // The exact same contact, kept still, must open the editor before up.
    await send('touchStart', await centre(page.locator(fold + ' .cap')))
    await page.locator('#sheet input').waitFor()
    assert.match(await page.innerText('#heading'), /FOLD/)
    await send('touchEnd')
    await page.tap('#close')
    assert.equal(await page.evaluate(() => writes), 0)
  }
  await page.click('#power')
  if (rack === voice) {
    await page.waitForFunction(() => !document.querySelector('[data-note="60"]').disabled)
    await page.focus('[data-note="60"]')
    await page.keyboard.down('Space')
  }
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
    if (slow) {
      // Move 14 CSS px over one second. The first seven are below the
      // touch threshold even as the stationary 500 ms timer expires.
      const down = performance.now()
      for (let i = 1; i <= 14; i++) {
        await page.waitForTimeout(Math.max(1, down + i * 1000 / 14 - performance.now()))
        await send('touchMove', { x: a.x, y: a.y - i })
        if (i === 7) {
          assert(await page.isHidden('#sheet'))
          assert(await page.isHidden('#cancel'))
          assert.equal(await page.evaluate(() => trace.events.length), start)
        }
      }
      await page.waitForTimeout(100)
    } else {
      for (let i = 1; i <= 8; i++) {
        const y = a.y - delta * i / 8
        if (touch) await send('touchMove', { x: a.x, y })
        else await page.mouse.move(a.x, y)
        await page.waitForTimeout(125)
      }
    }
    assert(await page.isHidden('#sheet'))
    assert(await page.isVisible('#cancel'))
    const result = await page.evaluate(() => ({ trace, writes }))
    assert.equal(result.writes, snapshots.length - 1)
    assert.equal(result.trace.edits, snapshots.length)
    const stats = replay(wasm, result.trace, snapshots, start)
    console.log(label, target, result.trace.rate, 'Hz before release', stats)
    await capture(page, label + (target === tune ? '-tune' : '-fold'))
    if (touch) await send('touchEnd')
    else await page.mouse.up()
    await writeCount(page, snapshots.length)
    const next = await saved(page)
    snapshots.push(next)
    const id = target === tune ? 'source' : 'tone'
    assert.equal(next.sound.modules.find(m => m.id === id).params[id === 'source' ? 'hz' : 'fold'],
      Number(await page.locator(target).getAttribute('aria-valuenow')))
    assert.equal(await page.evaluate(() => trace.edits), snapshots.length)
    await geometry(page, next)
  }
  if (slow) {
    // An interrupted touch must also restore the audition while a note is held.
    const a = await centre(page.locator(fold + ' .cap'))
    const start = await page.evaluate(() => trace.events.length)
    await send('touchStart', a)
    await send('touchMove', { x: a.x, y: a.y - 12 })
    await page.waitForFunction(i => trace.events.slice(i).some(e => e.type === 'preview' && !e.code), start)
    await send('touchCancel')
    await page.waitForFunction(i => trace.events.slice(i).some(e => e.type === 'cancelPreview' && !e.code), start)
    assert.deepEqual(await page.evaluate(() => [trace.edits, writes]), [3, 2])
    assert.deepEqual(await saved(page), snapshots[2])
    assert(await page.isHidden('#sheet'))
    await geometry(page, snapshots[2])
  }
  if (rack === voice) {
    assert.equal(await page.getAttribute('[data-note="60"]', 'aria-pressed'), 'true')
    await page.keyboard.up('Space')
    await page.waitForFunction(() => trace.peak === 0 && trace.events.some(e => e.type === 'noteOff'))
    assert.deepEqual(await page.evaluate(() => [
      trace.events.filter(e => e.type === 'noteOn').length,
      trace.events.filter(e => e.type === 'noteOff').length, trace.edits, writes,
    ]), [1, 1, 3, 2])
  }
  return snapshots
}

async function live(page, wasm, touch, label) {
  const snapshots = await play(page, wasm, touch, label, initial, false)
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
    const [pathname] = req.url.split('?')
    const path = pathname === '/playground/' ? 'playground/index.html' : pathname.slice(1)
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
  await playTests(browser, url, wasm, capture)
  await jacks(browser, url, wasm, capture)
  await placementReview(browser, url)
  await placementTests(browser, url)
  await plugTests(browser, url, wasm, capture)
  await diagramTests(browser, url, wasm, capture, t)
  for (const colorScheme of ['light', 'dark']) {
    for (const [width, height, deviceScaleFactor] of [[1440, 990, 1], [390, 844, 2]]) {
      const page = await browser.newPage({ viewport: { width, height }, colorScheme, deviceScaleFactor,
        hasTouch: true, locale: 'en-US' })
      page.setDefaultTimeout(6000)
      page.on('pageerror', e => errors.push(e.message))
      await page.addInitScript(observe)
      await page.goto(url + '?lesson=01')
      const label = width + '-' + colorScheme
      await matrix(page, url, colorScheme, capture)
      await cameras(page, url, label, capture)
      await imports(page, url, label, capture)
      await controls(page, url)
      await page.close()
      for (const rack of [initial, voice]) for (const slow of [false, true]) {
        const player = await browser.newPage({ viewport: { width, height }, colorScheme, deviceScaleFactor,
          hasTouch: true, locale: 'en-US' })
        player.setDefaultTimeout(6000)
        player.on('pageerror', e => errors.push(e.message))
        await player.addInitScript(observe)
        await player.goto(url + '?lesson=01')
        if (rack === initial && !slow) await live(player, wasm, width === 390, label)
        else {
          const name = label + (rack === voice ? '-voice' : '') + (slow ? '-slow-touch' : '')
          await play(player, wasm, slow || width === 390, name, rack, slow)
        }
        await player.close()
      }
      assert.deepEqual(errors, [])
    }
  }
})
