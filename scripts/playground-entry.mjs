import { jackViews } from '../apps/playground/test/jacks.mjs'
// Exercise the same-origin cutover on the Worker started by verify.sh.
import assert from 'node:assert/strict'
import { hash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { extname, join } from 'node:path'
import { chromium } from 'playwright'
import { instrument } from '../apps/playground/test/play.mjs'
import { initial, voice, observe } from '../apps/playground/test/audio.mjs'
import { checkComposed } from './compose-playground.mjs'

const origin = 'http://127.0.0.1:8831'
const app = origin + '/playground/'
const docs = origin + '/docs/playground/'
const redirect = await fetch(origin + '/playground', { redirect: 'manual' })
assert.equal(redirect.status, 307)
assert.equal(new URL(redirect.headers.get('location'), origin).href, app)
const mime = {
  '.html': /^text\/html/, '.css': /^text\/css/, '.svg': /^image\/svg\+xml/,
  '.wasm': /^application\/wasm/, '.js': /^(text|application)\/javascript/,
}
const search = await fetch(origin + '/search-index.json')
assert.equal(search.status, 200)
assert((await search.json()).some(entry => entry.id === 'playground' &&
  entry.body.includes('Catch a voltage') && entry.body.includes('six-module browser rack')))
let wasm
for (const name of Object.keys(checkComposed('apps/playground/dist', 'doc/dist'))) {
  const path = name.replace(/index\.html$/, '')
  const response = await fetch(origin + '/' + path, { redirect: 'error' })
  assert.equal(response.status, 200, path)
  assert.match(response.headers.get('content-type'), mime[extname(name)], path)
  const bytes = Buffer.from(await response.arrayBuffer())
  assert(bytes.equals(readFileSync('doc/dist/' + name)), path)
  // The rack plays on wide.wasm. Its output must match the lesson engine here.
  if (name.endsWith('/engine.wasm')) wasm = await WebAssembly.compile(bytes)
}
for (const path of ['playground/unknown/', 'playground/app.js.map', 'playground/src/shell.mjs',
  'playground/panels/private.svg', 'playground/playground-audio/engine.wasm', 'api/auth/session',
  'apps/rack-private/', 'docs/claude/', '.claude/private-test.md']) {
  assert.equal((await fetch(origin + '/' + path)).status, 404, path)
}

const browser = await chromium.launch({ executablePath: process.env.CHROME })
const problems = []
async function open(options = {}) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 990 }, hasTouch: true, ...options })
  page.setDefaultTimeout(10000)
  page.on('pageerror', e => problems.push(e.message))
  page.on('console', m => { if (m.text().startsWith('CSP violation ')) problems.push(m.text()) })
  await page.addInitScript(() => {
    document.addEventListener('securitypolicyviolation', e => console.error('CSP violation ' + e.violatedDirective))
    window.contexts = []
    window.AudioContext = class extends AudioContext {
      constructor(options) {
        super(options)
        window.contexts.push(this)
      }
    }
  })
  return page
}

// site.yml already retains runner.temp/synthetic/*.png on pull requests.
async function capture(page, state) {
  if (process.env.GITHUB_EVENT_NAME !== 'pull_request') return
  const { width, height } = page.viewportSize()
  const name = `playground-${width}x${height}-${state}.png`
  await page.evaluate(() => Promise.all([...document.images].map(img => img.decode())))
  const png = await page.screenshot({ path: join(process.env.RUNNER_TEMP, 'synthetic', name) })
  console.log(hash('sha256', png), name)
}

const keys = page => page.evaluate(() => ['v1', 'v3'].map(v => localStorage.getItem('tzdm.playground.' + v)))
async function rack(page, expected) {
  await page.locator('#world .face').first().waitFor()
  assert.deepEqual(await page.locator('#world .face').evaluateAll(nodes => nodes.map(n => n.dataset.instance)),
    expected.sound.modules.map(m => m.id))
  assert.equal(await page.locator('[data-cable]').count(), expected.sound.cables.length)
  assert.equal(await page.textContent('#monitor'), expected.sound.monitor)
  assert.equal(await page.innerText('#power'), 'Start')
}

async function navigation() {
  const page = await open()
  const requests = []
  page.on('request', r => { if (r.url().includes('/playground-audio/')) requests.push(r.url()) })
  await page.addInitScript(observe)
  await page.goto(origin)
  await page.locator('a[href="/playground/"]').first().click()
  await page.waitForURL(app)
  await page.getByText('Empty rack · 84 HP 3U', { exact: true }).waitFor()
  assert.deepEqual(await keys(page), [null, null])
  await capture(page, 'light-empty')
  await page.click('#try')
  await rack(page, initial)
  await capture(page, 'light-lesson-01')
  await page.click('a.brand')
  await page.waitForURL(docs + '#patch-book')
  const old = page.locator('#lesson')
  await old.getByRole('button', { name: '02 · One envelope, two jobs', exact: true }).click()
  await old.locator('[data-instance=mix]').waitFor()
  const [v1, empty] = await keys(page)
  assert.equal(JSON.parse(v1).sound.cables.length, 8)
  assert.equal(empty, null)
  await page.locator('a[href="/playground/"]').first().click()
  await page.waitForURL(app)
  await rack(page, voice)
  assert.deepEqual(await keys(page), [v1, null])
  assert.deepEqual(requests, [])
  assert.deepEqual(await page.evaluate(() => [contexts.length, writes]), [0, 0])
  const slider = page.locator('[data-param="tone.fold"]')
  const before = await slider.getAttribute('aria-valuenow')
  await slider.press('ArrowUp')
  await page.waitForFunction(() => writes === 1)
  const value = await slider.getAttribute('aria-valuenow')
  assert.notEqual(value, before)
  const stored = await keys(page)
  assert.equal(stored[0], v1)
  assert.equal(JSON.parse(stored[1]).version, 3)
  await page.click('#power')
  await page.waitForFunction(() => window.trace?.windows.length > 0)
  assert.equal(await page.evaluate(() => contexts.length), 1)
  await page.click('a.brand')
  await page.waitForURL(docs + '#patch-book')
  await old.locator('[data-instance=mix]').waitFor()
  assert.equal(await old.locator('.pg-wires g').count(), 8)
  assert.deepEqual(await keys(page), stored)
  const count = requests.length
  await page.goBack()
  await page.waitForURL(app)
  await rack(page, voice)
  assert.equal(await slider.getAttribute('aria-valuenow'), value)
  assert(await page.evaluate(() => contexts.every(c => c.state === 'closed')))
  await page.reload()
  await rack(page, voice)
  assert.equal(await slider.getAttribute('aria-valuenow'), value)
  assert.deepEqual(await keys(page), stored)
  for (const [id, expected] of [['01', initial], ['02', voice]]) {
    await page.goto(docs + '#patch-book')
    await page.locator('a[href="/playground/?lesson=' + id + '"]').first().click()
    await page.waitForURL(app + '?lesson=' + id)
    await rack(page, expected)
    assert((await page.title()).startsWith(id))
    assert.equal(Number(await slider.getAttribute('aria-valuenow')),
      expected.sound.modules.find(m => m.id === 'tone').params.fold)
    assert.deepEqual(await keys(page), stored)
  }
  await page.goto(app + '?lesson=03')
  await rack(page, voice)
  assert.match(await page.innerText('#message'), /Invalid lesson link/)
  assert.deepEqual(await keys(page), stored)
  assert.equal(requests.length, count)
  await page.emulateMedia({ media: 'print' })
  assert.match(await page.innerText('#print'), /tone\.out → filter\.in/)
  assert((await page.pdf()).length > 1000)
  await page.close()
  console.log('Home, Try, patch book, v1 → v3 → v1, Back, reload, lessons, invalid query and print passed')
}

async function compact(colorScheme) {
  const page = await open({ colorScheme, deviceScaleFactor: 2 })
  const cdp = await page.context().newCDPSession(page)
  for (const [width, height] of [[390, 844], [320, 640], [844, 390]]) {
    await page.setViewportSize({ width, height })
    await page.goto(app)
    if (width === 390 && colorScheme === 'dark') await capture(page, 'dark-empty')
    await page.tap('#begin')
    assert(await page.getByRole('searchbox').evaluate(el => el === document.activeElement))
    await page.keyboard.press('Escape')
    await page.locator('#sheet').waitFor({ state: 'hidden' })
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 2 })
    await page.waitForFunction(() => visualViewport.scale === 2 && document.body.clientWidth === innerWidth / 2)
    await page.press('#menu', 'Enter')
    for (const selector of ['#panic', '#items :focus']) {
      assert(await page.locator(selector).evaluate(el => {
        const r = el.getBoundingClientRect()
        return r.width >= 44 && r.height >= 44 && r.left >= 0 && r.top >= 0 &&
          r.right <= visualViewport.width && r.bottom <= visualViewport.height &&
          el.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2))
      }), width + ' ' + selector)
    }
    if (width === 320) await capture(page, colorScheme + '-focus-panic-200pct')
    await page.keyboard.press('Escape')
    await page.tap('#try')
    await rack(page, initial)
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 })
    if (width === 390 && process.env.GITHUB_EVENT_NAME === 'pull_request') {
      await page.waitForFunction(() => visualViewport.scale === 1 && document.body.clientWidth === innerWidth)
      await capture(page, colorScheme + '-lesson-01')
    }
    assert.deepEqual(await keys(page), [null, null])
    console.log(width, height, colorScheme, 'touch, keyboard focus and Panic at 200% passed')
  }
  await page.close()
}

try {
  const staticPage = await open({ javaScriptEnabled: false })
  await staticPage.goto(docs)
  for (const id of ['lesson', 'sheet', 'patch-book', 'modules', 'hardware', 'software']) {
    await staticPage.goto(docs + '#' + id)
    assert.equal(await staticPage.locator('#' + id).count(), 1)
  }
  assert.equal(await staticPage.locator('a[href^="/playground/?lesson="]').count(), 2)
  await staticPage.goto(app)
  assert.equal(await staticPage.locator('noscript a').getAttribute('href'), '/docs/playground/#patch-book')
  await staticPage.close()
  await navigation()
  for (const colorScheme of ['light', 'dark']) {
    const page = await open({ colorScheme, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })
    await jackViews(page, app, capture, colorScheme)
    await page.close()
  }
  for (const colorScheme of ['light', 'dark']) await compact(colorScheme)
  // Reuse PLAY's real gestures and frame comparison once on the composed Worker.
  const page = await open({ colorScheme: 'dark' })
  await instrument(page, app, wasm, async () => {}, 'mouse')
  await page.click('#power')
  await page.waitForFunction(() => window.trace?.peak > 0)
  await page.click('#panic')
  await page.waitForFunction(() => document.querySelector('#panic').textContent === 'Resume' && trace.peak === 0)
  await page.click('#power')
  await page.waitForFunction(() => contexts.length === 1 && contexts[0].state === 'closed')
  assert.equal(await page.innerText('#power'), 'Start')
  await capture(page, 'dark-edited-rack')
  await page.close()
  assert.deepEqual(problems, [])
  console.log('Composed Worker instrument, audio, Panic, Stop and CSP passed', browser.version())
} finally { await browser.close() }
