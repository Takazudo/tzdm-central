import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { adjust, parameter } from '@tzdm/editor/commands'
import { geometry } from './geometry.mjs'
import { initial, voice } from './audio.mjs'

const tune = '[data-param="source.hz"]'
const fold = '[data-param="tone.fold"]'
const hz = p => p.getAttribute(tune, 'aria-valuenow').then(Number)
const centre = async locator => {
  const box = await locator.boundingBox()
  return { x: box.x + box.width / 2, y: box.y + box.height / 2 }
}
const btn = (p, name) => p.getByRole('button', { name, exact: true })

export async function matrix(p, url, colorScheme, capture) {
  const errors = []
  const cdp = await p.context().newCDPSession(p)
  const send = (type, ...touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints })
  const width = p.viewportSize().width
  const sizes = width === 390 ? [[390, 844], [320, 640], [844, 390]] :
    [[1440, 990], [1024, 768], [980, 770], [981, 770], [681, 760], [680, 760]]
  for (const rack of [initial, voice]) {
    if (rack === voice) {
      await p.click('#lessons')
      await p.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
      await p.locator('[data-instance=mix]').waitFor()
    }
    for (const [w, h] of sizes) {
      await p.setViewportSize({ width: w, height: h })
      await p.click('#fit')
      const label = w + '-' + colorScheme + '-' + (rack === voice ? 2 : 1)
      await capture(p, label)
      assert(await p.evaluate(() => {
        const rect = document.querySelector('#panic').getBoundingClientRect()
        const root = document.documentElement
        return root.scrollWidth <= innerWidth && root.scrollHeight <= innerHeight &&
          rect.x >= 0 && rect.right <= innerWidth && rect.y >= 0 && rect.bottom <= innerHeight &&
          document.elementFromPoint(rect.x + 12, rect.y + 12).id === 'panic'
      }), label)
      errors.push(await geometry(p, rack))
      await p.click('#scale')
      await p.focus('#stage')
      await p.keyboard.press('ArrowRight')
      errors.push(await geometry(p, rack))
      // Start on a rotary. The second contact before the threshold owns
      // navigation. Zoom about the moving centroid, without editing TUNE.
      await p.click('#fit')
      const a = await centre(p.locator(tune))
      const b = { x: a.x + 45, y: a.y }
      await send('touchStart', a)
      await send('touchStart', a, b)
      await send('touchMove', { x: a.x - 15, y: a.y + 5 }, { x: b.x + 30, y: a.y + 5 })
      await send('touchEnd')
      errors.push(await geometry(p, rack))
      await p.click('#scale')
      const x = w / 2, y = h / 2
      await send('touchStart', { x, y }, { x: x + 40, y })
      await send('touchMove', { x, y }, { x: x + 80, y })
      await send('touchEnd')
      assert.equal(await p.textContent('#scale'), '200%')
      errors.push(await geometry(p, rack))
      await p.mouse.move(x, y)
      await p.mouse.wheel(0, 6000)
      await p.waitForFunction(() => document.querySelector('#scale').textContent === '13%')
      errors.push(await geometry(p, rack))
      assert.equal(await p.evaluate(() => writes), 0)
      await p.click('#fit')
    }
    await p.setViewportSize({ width, height: sizes[0][1] })
    await p.click('#fit')
    await p.emulateMedia({ colorScheme: colorScheme === 'dark' ? 'light' : 'dark' })
    errors.push(await geometry(p, rack))
    await p.emulateMedia({ colorScheme })
    await p.focus(tune)
    await p.keyboard.press('Shift+F10')
    assert(await p.locator('#sheet input').isVisible())
    await capture(p, width + '-' + colorScheme + '-focus-' + (rack === voice ? 2 : 1))
    await p.click('#close')
    assert(await p.locator(tune).evaluate(n => n === document.activeElement))
    // At 390px the newly opened sheet can put a second button directly
    // under the lifting finger. One real tap must open only the editor.
    await p.tap(tune)
    assert(await p.isVisible('#sheet input'))
    assert.equal(await p.evaluate(() => writes), 0)
    await p.tap('#close')
    const a = await centre(p.locator(tune))
    await send('touchStart', a)
    await p.locator('#sheet input').waitFor()
    await send('touchEnd')
    await p.click('#close')
    const sw = p.locator('[data-instance="motion"] [data-ref="SW1"]')
    await sw.click({ button: 'right' })
    assert.match(await p.innerText('#items'), /Fixed (LOOP|ASR)/)
    await p.click('#close')
    const trig = p.locator('[data-instance="motion"] [data-ref="SW4"]')
    const pt = await centre(trig)
    await p.mouse.move(pt.x, pt.y)
    await p.mouse.down()
    await p.mouse.move(pt.x, pt.y + 22)
    await p.mouse.up()
    assert.equal(await p.evaluate(() => writes), 0)
    assert.equal(await p.isVisible('#sheet'), false)
  }
  console.log(width, colorScheme, errors.length, 'geometry sweeps, max CSS px', Math.max(...errors))
  await p.goto(url + '?lesson=01')
}

function fileActions(p) {
  const menu = async name => {
    await p.click('#menu')
    await btn(p.locator('#items'), name).click()
    if (name === 'Save locally' && await btn(p, 'Replace local rack').isVisible())
      await btn(p, 'Replace local rack').click()
  }
  async function upload(buffer, dirty = false) {
    await menu('Open JSON')
    await p.setInputFiles('#file', { name: 'rack.json', mimeType: 'application/json', buffer })
    if (dirty) await btn(p, 'Replace patch').click()
    await p.locator('#sheet').waitFor({ state: 'hidden' })
  }
  const transform = () => p.locator('#world').evaluate(n => n.style.transform)
  return { menu, upload, transform }
}

export async function cameras(p, url, label, capture) {
  const originalSize = p.viewportSize()
  const { menu, upload, transform } = fileActions(p)
  const saved = () => p.evaluate(() => JSON.parse(localStorage.getItem('tzdm.playground.v3')).layout.cameras)
  const resize = async size => {
    await p.setViewportSize(size)
    await p.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))))
  }
  const small = originalSize.width === 390 ? { width: 320, height: 640 } : { width: 1024, height: 768 }
  const actual = { panX: 0, panY: 0, zoom: 1 }
  for (const [rack, old] of [[initial, lesson.patch], [voice, voiceLesson.patch]]) {
    const name = label + (rack === voice ? '-2' : '-1')
    if (rack === voice) {
      await p.click('#lessons')
      await p.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
      await p.locator('[data-instance=mix]').waitFor()
    }
    const fit = await transform()
    const fitLabel = await p.textContent('#scale')
    assert.notEqual(fitLabel, '100%')
    await p.click('#scale')
    const centred = await transform()
    assert.equal(await p.locator('#world').evaluate(n => new DOMMatrix(getComputedStyle(n).transform).a), .45)
    assert.equal(await p.evaluate(() => writes), 0)
    await menu('Save locally')
    assert.deepEqual((await saved()).rack, actual)
    assert.equal(await p.evaluate(() => writes), 1)
    await p.goto(url)
    assert.equal(await transform(), centred)
    assert.equal(await p.textContent('#scale'), '100%')
    await capture(p, name + '-actual-reload')
    await resize(small)
    const smallCentred = await transform()
    assert.notEqual(smallCentred, centred)
    assert.equal(await p.textContent('#scale'), '100%')
    await menu('Fit all')
    const smallFit = await transform()
    assert.notEqual(smallFit, smallCentred)
    await resize(originalSize)
    assert.equal(await transform(), fit)

    // Import an exact 1× camera on the same panels. The previous document
    // remains in Fit through Undo even after a viewport change.
    assert.deepEqual(rack.layout.cameras.rack, actual)
    await upload(Buffer.from(JSON.stringify(rack)))
    assert.equal(await transform(), centred)
    assert.equal(await p.evaluate(() => writes), 0)
    await menu('Undo')
    assert.equal(await transform(), fit)
    await resize(small)
    assert.equal(await transform(), smallFit)
    await menu('Redo')
    assert.equal(await transform(), smallCentred)
    await menu('Save locally')
    await resize(originalSize)
    assert.equal(await transform(), centred)
    assert.deepEqual((await saved()).rack, actual)
    await capture(p, name + '-actual-redo')
    await p.focus('#stage')
    await p.keyboard.press('ArrowLeft')
    const panned = await transform()
    assert.notEqual(panned, centred)
    await p.click('#in')
    await menu('Actual size')
    assert.equal(await transform(), panned)
    await menu('Save locally')
    assert.deepEqual((await saved()).rack, { ...actual, panX: 10 })
    await p.goto(url)
    assert.equal(await transform(), panned)

    // A missing v3 camera is invalid. Only an older format can omit it.
    const invalid = structuredClone(rack)
    delete invalid.layout.cameras.rack
    await menu('Open JSON')
    await p.setInputFiles('#file', { name: 'invalid.json', mimeType: 'application/json',
      buffer: Buffer.from(JSON.stringify(invalid)) })
    await p.locator('#problem').waitFor()
    assert.match(await p.textContent('#problem'), /Expected exact data fields/)
    assert.equal(await transform(), panned)
    assert.equal(await p.evaluate(() => writes), 0)
    await p.click('#close')

    // The original lesson has no rack camera. Manual 1× on its upgraded
    // copy must survive a trip through another document, too.
    await upload(Buffer.from(JSON.stringify(old)))
    assert.equal(await transform(), fit)
    await p.click('#scale')
    await upload(Buffer.from(JSON.stringify(old)), true)
    assert.equal(await transform(), fit)
    await menu('Undo')
    assert.equal(await transform(), centred)
    await menu('Redo')
    assert.equal(await transform(), fit)
    await p.click('#fit')
    await resize(small)
    assert.equal(await transform(), smallFit)
    await menu('Save locally')
    assert.notEqual((await saved()).rack.zoom, 1)
    await p.goto(url)
    assert.equal(await transform(), smallFit)
    await resize(originalSize)
    await p.evaluate(() => {
      localStorage.removeItem('tzdm.playground.v3')
      localStorage.removeItem('tzdm.playground.project.v1')
    })
    await p.goto(url + '?lesson=01')
    console.log(name, 'camera save/reload, open, history, resize and pan passed, Fit', fitLabel, 'Actual 100%')
  }
}

export async function imports(p, url, label, capture) {
  const originalSize = p.viewportSize()
  const { menu, upload, transform } = fileActions(p)
  const legacy = structuredClone(voiceLesson.patch)
  legacy.sound.cables.find(c => c.to === 'filter.freq-cv').from = 'motion.env'
  const original = Buffer.from(' \r\n' + JSON.stringify(legacy, null, 2) + '\r\n')
  for (const rack of [initial, voice]) {
    if (rack === voice) {
      await p.click('#lessons')
      await p.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
      await p.locator('[data-instance=mix]').waitFor()
    }
    const name = label + (rack === voice ? '-2' : '-1')
    const same = structuredClone(rack)
    same.layout.cameras.rack = { zoom: 1.25, panX: 2, panY: -4 }
    const fit = await transform()
    await upload(Buffer.from(JSON.stringify(same)), rack === voice)
    assert.equal(await p.textContent('#scale'), '125%')
    const imported = await transform()
    assert.notEqual(imported, fit)
    assert.equal(await p.evaluate(() => writes), 0)
    await menu('Undo')
    assert.equal(await transform(), fit)
    await menu('Redo')
    assert.equal(await transform(), imported)
    await menu('Save locally')
    await p.goto(url)
    assert.equal(await transform(), imported)
    assert.equal(await p.textContent('#power'), 'Start')

    await upload(original)
    const message = await p.textContent('#message')
    assert.match(message, /read only.*Download JSON.*Undo/)
    assert.doesNotMatch(message, /Save locally/)
    assert.equal(await p.locator('[data-param]').count(), 0)
    assert.equal(await p.evaluate(() => writes), 0)
    const legacyFit = await transform()
    assert.notEqual(await p.textContent('#scale'), '100%')
    await capture(p, name + '-legacy')
    await p.click('#menu')
    assert.match(await p.innerText('#items'), /Undo restores the previous patch/)
    assert(await btn(p, 'Save locally').isDisabled())
    const file = p.waitForEvent('download')
    await btn(p, 'Download JSON').click()
    assert.deepEqual(readFileSync(await (await file).path()), original)
    await btn(p.locator('#items'), 'Undo').click()
    assert.equal(await transform(), imported)
    assert.equal(await hz(p), rack.sound.modules.find(m => m.id === 'source').params.hz)
    await menu('Redo')
    assert.equal(await transform(), legacyFit)
    await p.click('#scale')
    const legacyActual = await transform()
    assert.notEqual(legacyActual, legacyFit)
    await menu('Undo')
    await menu('Redo')
    assert.equal(await transform(), legacyActual)
    await menu('Undo')
    assert.equal(await transform(), imported)

    await p.setViewportSize({ width: 844, height: 390 })
    await p.focus(tune)
    await p.keyboard.press('Enter')
    const field = p.locator('#sheet input')
    await field.fill('441 Hz')
    await btn(p, 'Apply').click()
    assert.equal(await hz(p), rack.sound.modules.find(m => m.id === 'source').params.hz)
    assert.match(await p.innerText('#problem'), /55 to 440/)
    assert.equal(await field.getAttribute('aria-invalid'), 'true')
    assert.equal(await field.getAttribute('aria-describedby'), 'problem')
    assert(await field.evaluate(input => {
      const sheet = input.closest('#sheet').getBoundingClientRect()
      const top = document.querySelector('#sheet .top').getBoundingClientRect().bottom
      return document.activeElement === input && [input, document.querySelector('#problem')].every(el => {
        const r = el.getBoundingClientRect()
        return r.top >= top && r.bottom <= sheet.bottom && r.left >= sheet.left && r.right <= sheet.right &&
          el.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2))
      })
    }), 'invalid field and error visible together')
    await capture(p, name + '-landscape-error')
    await field.fill('205 Hz')
    await p.keyboard.press('Enter')
    assert.equal(await hz(p), 205)
    await p.setViewportSize(originalSize)
    // Restore this browser context to a first visit for the next case.
    await p.evaluate(() => {
      localStorage.removeItem('tzdm.playground.v3')
      localStorage.removeItem('tzdm.playground.project.v1')
    })
    await p.goto(url + '?lesson=01')
  }
}

export async function controls(p, url) {
  const spec = parameter(initial, 'source', 'hz')
  await p.focus(tune)
  await p.keyboard.press('Shift+ArrowUp')
  assert.equal(await hz(p), adjust(spec, 110, .01, true))
  await p.keyboard.press('Home')
  assert.equal(await hz(p), 55)
  await p.keyboard.press('End')
  assert.equal(await hz(p), 440)
  await p.keyboard.press('Enter')
  await p.fill('#sheet input', '441 Hz')
  await p.keyboard.press('Enter')
  assert.match(await p.innerText('#problem'), /55 to 440/)
  assert.equal(await hz(p), 440)
  await p.fill('#sheet input', '205 Hz')
  await p.keyboard.press('Enter')
  assert.equal(await hz(p), 205)
  await p.locator(tune).dblclick()
  assert.equal(await hz(p), 110)
  await p.click('#fine')
  const point = await centre(p.locator(tune))
  await p.mouse.move(point.x, point.y)
  await p.mouse.down()
  await p.mouse.move(point.x, point.y - 14)
  await p.mouse.up()
  assert(Math.abs(await hz(p) - adjust(spec, 110, .1, true)) < .0001)
  await p.click('#fine')
  const slider = p.locator(fold)
  const start = await centre(slider.locator('.cap'))
  const stroke = (await slider.boundingBox()).height / 34.8 * 30
  await p.mouse.move(start.x, start.y + 2)
  await p.mouse.down()
  await p.mouse.move(start.x, start.y - stroke * .1 + 2)
  assert(Math.abs(Number(await slider.getAttribute('aria-valuenow')) - .38) < .001)
  await p.keyboard.press('Escape')
  await p.mouse.up()
  assert.equal(Number(await slider.getAttribute('aria-valuenow')), .28)
  await slider.click()
  assert(Math.abs(Number(await slider.getAttribute('aria-valuenow')) - .5) < .001)
  await p.goto(url)
  assert.equal(await p.textContent('#power'), 'Start')
  assert(Math.abs(Number(await slider.getAttribute('aria-valuenow')) - .5) < .001)
  await p.click('#menu')
  await btn(p, 'Help').click()
  assert(await p.isVisible('#items a[href="/docs/playground/#patch-book"]'))
  await p.click('#close')
  await p.click('#menu')
  await btn(p, 'Open JSON').click()
  await p.setInputFiles('#file', { name: 'voice.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(voice)) })
  await p.locator('[data-instance="mix"]').waitFor()
  assert.equal(await p.evaluate(() => writes), 0)
  await p.emulateMedia({ media: 'print' })
  assert(await p.isVisible('#print'))
  assert.match(await p.innerText('#print'), /motion.env → split.a-in/)
  await p.emulateMedia({ media: 'screen' })
  await p.route('**/wide.wasm', route => route.fulfill({ status: 404 }), { times: 1 })
  await p.click('#power')
  await btn(p, 'Retry').click()
  await btn(p, 'Resume').click()
  await p.waitForFunction(() => document.querySelector('#panic').textContent === 'Panic')
  const cdp = await p.context().newCDPSession(p)
  const send = (type, ...touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints })
  const a = { ...await centre(p.locator('[data-note="60"]')), id: 4 }
  const b = { ...await centre(p.locator('[data-note="72"]')), id: 5 }
  await send('touchStart', a)
  await send('touchStart', a, b)
  await p.waitForFunction(() => trace.events.filter(e => e.type === 'noteOn').length === 2)
  await send('touchEnd', a)
  await send('touchEnd')
  await p.waitForFunction(() => trace.events.filter(e => e.type === 'noteOff').length === 2 && trace.peak === 0)
  // The imported voice opens at 1×. Fit brings the leftmost output into
  // reach on narrow screens without changing the patch or the transport.
  assert.equal(await p.textContent('#scale'), '100%')
  await p.click('#fit')
  assert.equal(await p.evaluate(() => writes), 0)
  assert.equal(await p.textContent('#power'), 'Stop')
  await p.locator('[data-port="source.tri"]').click()
  await p.waitForFunction(() => document.querySelector('#items').textContent.includes(' ms'))
  await p.evaluate(() => { window.dropProbe = true })
  await p.waitForFunction(() => window.lostProbe && document.querySelector('#items').textContent.includes('unavailable'))
  assert.equal(await p.textContent('#power'), 'Stop')
  await p.click('#close')
  await p.goto('about:blank')
  await p.goBack()
  assert.equal(await p.textContent('#power'), 'Start')
  await p.addInitScript(() => {
    Object.defineProperty(window, 'localStorage', { get() { throw Error('denied') } })
  })
  await p.goto(url + '?lesson=01')
  await p.focus(tune)
  await p.keyboard.press('ArrowUp')
  assert.match(await p.textContent('#message'), /Unsaved/)
  await p.click('#menu')
  const file = p.waitForEvent('download')
  await btn(p, 'Download JSON').click()
  assert.equal((await file).suggestedFilename(), 'tzdm-rack.json')
}
