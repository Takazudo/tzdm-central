import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { observe, replay, initial, voice } from './audio.mjs'
import { geometry } from './geometry.mjs'

const storageKey = 'tzdm.playground.v3'
const saved = page => page.evaluate(key => JSON.parse(localStorage.getItem(key)), storageKey)
const action = (page, name) => page.locator('#items').getByRole('button', { name, exact: typeof name === 'string' })
const port = (page, id) => page.locator('#world [data-port="' + id + '"]')
const centre = async item => {
  const box = await item.boundingBox()
  return { x: box.x + box.width / 2, y: box.y + box.height / 2 }
}
async function readFileFromMenu(page, click) {
  const file = page.waitForEvent('download')
  await click('#menu')
  await click(action(page, 'Download JSON'))
  const bytes = await readFile(await (await file).path(), 'utf8')
  await click('#close')
  return bytes
}

export async function instrument(page, url, wasm, capture, mode) {
  const keyboard = mode === 'keyboard', touch = mode === 'touch'
  const cdp = await page.context().newCDPSession(page)
  const send = (type, point) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: point ? [point] : [] })
  let steps = 0
  const click = async target => {
    const loc = typeof target === 'string' ? page.locator(target) : target
    steps++
    if (touch) await loc.tap()
    else if (keyboard) await loc.press('Enter')
    else await loc.click()
  }
  const menu = async name => { await click('#menu'); await click(action(page, name)) }
  const writes = n => page.waitForFunction(count => window.writes === count, n)
  async function place(name) {
    const search = page.getByRole('searchbox')
    assert(await search.evaluate(n => n === document.activeElement))
    steps++
    await page.keyboard.type(name)
    const choice = action(page, new RegExp('tzdm-' + name + ' · revision 1'))
    const hp = Number((await choice.textContent()).match(/row-1 · (\d+) HP/)[1])
    await click(choice)
    await page.locator('#sheet').waitFor({ state: 'hidden' })
    assert.equal((await saved(page)).layout.rack.placements.at(-1).left, hp)
    return hp
  }
  async function plug(from, to) {
    const start = port(page, from), end = port(page, to)
    if (keyboard) {
      await click(start)
      await click(action(page, 'Choose jack'))
      await click(action(page, new RegExp(to + '$')))
    } else if (touch) {
      await click(start)
      await click(end)
    } else {
      const a = await centre(start), b = await centre(end)
      steps++
      await page.mouse.move(a.x, a.y)
      await page.mouse.down()
      await page.mouse.move(b.x, b.y, { steps: 6 })
      await page.mouse.up()
    }
  }
  const requests = []
  page.on('request', r => requests.push(r.url()))
  await page.addInitScript(observe)
  await page.addInitScript(() => {
    window.midiRequests = 0
    navigator.requestMIDIAccess = () => { ++window.midiRequests }
  })
  await page.goto(url)
  assert.equal(page.url(), url)
  assert.equal(await page.locator('.face,[data-cable],.rail').count(), 0)
  assert.equal(await page.locator('.row-guide[data-units="3"]').count(), 1)
  assert.deepEqual(await page.evaluate(() => [writes, localStorage.length, midiRequests, !!window.trace]), [0, 0, 0, false])
  assert(!requests.some(r => r.includes('playground-audio')))
  await capture(page, 'PLAY-' + mode + '-empty')
  await click('#begin')
  const osc = await place('osc')
  await writes(1)
  const target = await page.locator('#world').evaluate((world, left) => {
    const r = world.getBoundingClientRect()
    const scale = new DOMMatrix(getComputedStyle(world).transform).a * 10
    return { x: r.x + (left + .1) * scale * 5.08, y: r.y + 70 * scale }
  }, osc + 10)
  steps++
  if (keyboard) await page.press('#stage', 'Shift+F10')
  else if (touch) {
    await send('touchStart', target)
    await page.getByRole('searchbox').waitFor()
    await send('touchEnd')
  } else await page.mouse.click(target.x, target.y, { button: 'right' })
  await capture(page, 'PLAY-' + mode + '-picker')
  const fold = await place('fold')
  if (!keyboard) assert.equal(fold, osc + 10)
  await writes(2)
  assert.equal(await page.getAttribute('#undo', 'title'), '2 to undo · 0 to redo')
  await capture(page, 'PLAY-' + mode + '-placed')
  await plug('module-1.tri', 'module-2.in')
  await writes(3)
  if (keyboard || touch) {
    await click('#monitor')
    await click(action(page, 'module-2.out'))
  } else {
    steps++
    await port(page, 'module-2.out').click({ button: 'right' })
    await click(action(page, 'Monitor this output'))
  }
  await writes(4)
  const rack = await saved(page)
  assert.deepEqual(rack.sound.cables, [{ id: 'cable-1', from: 'module-1.tri', to: 'module-2.in' }])
  assert.equal(rack.sound.monitor, 'module-2.out')
  await click('#power')
  await page.waitForFunction(() => window.trace?.peak > 0)
  const firstSound = steps
  const slider = page.locator('#world [data-param="module-2.fold"]')
  const start = await page.evaluate(() => trace.events.length)
  steps++
  if (keyboard) await slider.press('ArrowUp')
  else {
    const a = await centre(slider.locator('.cap'))
    if (touch) await send('touchStart', a)
    else { await page.mouse.move(a.x, a.y); await page.mouse.down() }
    for (let i = 1; i <= 5; i++) {
      if (touch) await send('touchMove', { x: a.x, y: a.y - i * 5 })
      else await page.mouse.move(a.x, a.y - i * 5)
      await page.waitForTimeout(100)
    }
    await capture(page, 'PLAY-' + mode + '-drag')
    const trace = await page.evaluate(() => window.trace)
    assert.deepEqual(await saved(page), rack)
    console.log('PLAY before up', mode, replay(wasm, trace, [rack], start))
    if (touch) await send('touchEnd')
    else await page.mouse.up()
  }
  await writes(5)
  const value = Number(await slider.getAttribute('aria-valuenow'))
  assert(value > .28)
  await click('#add')
  await place('ar')
  await writes(6)
  await plug('module-3.env', 'module-2.fold-cv')
  await writes(7)
  await plug('module-2.fold-cv', 'module-2.bias-cv')
  await writes(8)
  await plug('module-1.tri', 'module-1.saw')
  await writes(9)
  const changed = await saved(page)
  assert.deepEqual(changed.sound.cables, [
    { id: 'cable-1', from: 'module-1.saw', to: 'module-2.in' },
    { id: 'cable-2', from: 'module-3.env', to: 'module-2.bias-cv' },
  ])
  await click('#undo')
  await writes(10)
  assert.equal((await saved(page)).sound.cables[0].from, 'module-1.tri')
  await menu('Redo')
  await writes(11)
  const plans = await page.evaluate(() => trace.edits)
  await click('#diagram')
  await click('#fit')
  assert.equal(Number(await slider.getAttribute('aria-valuenow')), value)
  assert.match(await port(page, 'module-2.in').getAttribute('aria-label'), /module-1.saw/)
  await page.waitForSelector('#world .volts.live')
  await capture(page, 'PLAY-' + mode + '-diagram')
  await click('#rack')
  assert.equal(await page.evaluate(() => trace.edits), plans)
  assert.equal(await page.innerText('#monitor'), 'module-2.out')
  assert.deepEqual((await saved(page)).sound, changed.sound)
  await menu('Save locally')
  await writes(12)
  const stored = await saved(page)
  const error = await geometry(page, stored)
  const text = await readFileFromMenu(page, click)
  assert.deepEqual(JSON.parse(text), stored)
  await page.reload()
  assert.equal(await page.innerText('#power'), 'Start')
  assert.equal(await readFileFromMenu(page, click), text)
  await menu('New rack')
  await click(action(page, 'Keep editing'))
  assert.equal(await page.locator('.face').count(), 3)
  await menu('New rack')
  await click(action(page, 'Replace patch'))
  assert.equal(await page.locator('.face').count(), 0)
  assert.deepEqual(await saved(page), stored)
  await click('#undo')
  assert.deepEqual((await saved(page)).sound, changed.sound)
  console.log('PLAY', mode, { firstSoundActivations: firstSound, steps, osc, fold, value,
    error, plans, ids: stored.sound.modules.map(m => m.id), cables: stored.sound.cables })
}

export async function backToGuest(browser, url, invalid) {
  const entries = { [storageKey]: invalid, 'tzdm.playground.v1': JSON.stringify(lesson.patch) }
  const localStorage = Object.entries(entries).map(([name, value]) => ({ name, value }))
  const p = await browser.newPage({
    storageState: { cookies: [], origins: [{ origin: new URL(url).origin, localStorage }] },
  })
  try {
    p.setDefaultTimeout(6000)
    await p.addInitScript(observe)
    await p.goto(url)
    const guest = await p.textContent('#print')
    assert.match(guest, /^Custom rack/)
    assert.equal(await p.locator('.face').count(), initial.sound.modules.length)
    await p.click('#lessons')
    await p.click('a[href="?lesson=02"]')
    await p.waitForURL(url + '?lesson=02')
    assert.match(await p.title(), /^02/)
    await p.press('[data-param="tone.fold"]', 'ArrowUp')
    const edited = await p.textContent('#print')
    assert.match(edited, /^Custom rack/)
    await p.goBack()
    await action(p, 'Keep editing').waitFor()
    assert.equal(await p.textContent('#print'), edited)
    await action(p, 'Replace patch').click()
    assert.equal(p.url(), url)
    assert.deepEqual(await p.evaluate(() => [writes, { ...localStorage }]), [0, entries])
    assert.equal(await p.textContent('#problem'), '')
    assert.equal(await p.textContent('#print'), guest)
    assert.match(await p.title(), /^Custom rack/)
    assert.match(await p.innerText('#message'), /Local copy protected/)
    assert.equal(await p.innerText('#power'), 'Start')
  } finally { await p.close() }
}

export async function pickerFocus(browser, url) {
  const p = await browser.newPage({ viewport: { width: 390, height: 844 } })
  try {
    p.setDefaultTimeout(6000)
    await p.goto(url)
    for (const width of [390, 320]) {
      await p.press('#add', 'Enter')
      assert(await p.getByRole('searchbox').evaluate(el => el === document.activeElement))
      await p.setViewportSize({ width, height: width === 390 ? 844 : 640 })
      await p.keyboard.press('Escape')
      await p.locator('#sheet').waitFor({ state: 'hidden' })
      // Chromium clears a hidden input's focus at the next rendering opportunity.
      await p.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))))
      assert.equal(await p.evaluate(() => document.activeElement.id || document.activeElement.tagName),
        width === 390 ? 'add' : 'stage')
    }
    await p.keyboard.press('Shift+F10')
    assert(await p.getByRole('searchbox').isVisible())
    await p.keyboard.press('Escape')
    assert(await p.locator('#stage:focus').count())
  } finally { await p.close() }
}

export async function compactFeedback(browser, url, capture) {
  for (const colorScheme of ['light', 'dark']) {
    const p = await browser.newPage({ viewport: { width: 320, height: 320 }, hasTouch: true, deviceScaleFactor: 2, colorScheme })
    const errors = []
    p.on('pageerror', error => errors.push(error.message))
    p.setDefaultTimeout(6000)
    try {
      const cdp = await p.context().newCDPSession(p)
      const sizes = [[320, 320], [320, 390], [510, 320], [320, 510], [680, 390], [640, 320], [390, 844]]
      async function check(state, expected, cases = sizes) {
        for (const [width, height] of cases) {
          await p.setViewportSize({ width, height })
          await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 2 })
          await p.waitForFunction(() => visualViewport.scale === 2 &&
            document.body.clientWidth === innerWidth / 2 && document.body.clientHeight === innerHeight / 2)
          const name = 'PLAY-feedback-' + [width, height, colorScheme, state].join('-')
          const status = p.locator('#message[role=status]')
          assert.match(await status.innerText(), expected)
          await capture(p, name)
          const visible = await status.evaluate(el => {
            const range = document.createRange()
            range.selectNodeContents(el)
            const lines = [...range.getClientRects()]
            const tools = document.querySelector('#tools').getBoundingClientRect()
            return lines.length > 0 && lines.every(r => r.left >= 0 && r.right <= visualViewport.width &&
              r.top >= 0 && r.bottom <= visualViewport.height &&
              (r.bottom <= tools.top || r.right <= tools.left) &&
              [r.left + 1, r.right - 1, r.x + r.width / 2].every(x =>
                el.contains(document.elementFromPoint(x, r.top + r.height / 2))))
          })
          assert(visible, name + ' status clipped or obscured')
          const targets = await p.locator('#panic, #begin:visible, #try:visible, #fine, #inspect:visible').evaluateAll(
            buttons => buttons.every(button => {
              const r = button.getBoundingClientRect()
              return r.width >= 44 && r.height >= 44 && [r.left + 4, r.right - 4].every(x =>
                [r.top + 4, r.bottom - 4].every(y => button.contains(document.elementFromPoint(x, y))))
            }))
          assert(targets, name + ' control clipped or obscured')
          if (state === 'invalid') {
            const { x, y } = await centre(p.locator('#begin'))
            await p.touchscreen.tap(x, y)
            assert(await p.getByRole('searchbox').evaluate(el => el === document.activeElement))
            await p.keyboard.press('Escape')
            assert(await p.locator('#begin:focus').count())
            if ((width === 320 && height === 320) || width === 510 || width === 620) {
              const buttons = await p.locator('#try, #monitor:visible, #tools button:visible').all()
              for (const button of buttons) {
                await p.keyboard.press('Tab')
                assert(await button.evaluate(el => {
                  const r = el.getBoundingClientRect()
                  return el === document.activeElement && r.width >= 44 && [r.left + 1, r.right - 1].every(
                    x => el.contains(document.elementFromPoint(x, r.top + r.height / 2)))
                }), name + ' clipped on Tab to ' + await button.getAttribute('id'))
              }
              for (let i = 0; i < buttons.length; i++) await p.keyboard.press('Shift+Tab')
              assert(await p.locator('#begin:focus').count())
            }
          }
          assert.deepEqual(await p.evaluate(() => [scrollX, scrollY]), [0, 0])
        }
      }
      await p.goto(url + '?lesson=03')
      await check('invalid', /Invalid lesson link.*01 or 02/, [...sizes, [620, 724]])
      assert.equal(await saved(p), null)
      await p.goto(url + '?lesson=01')
      const save = async () => {
        await p.tap('#menu')
        await action(p, 'Save locally').press('Enter')
        await p.locator('#sheet').waitFor({ state: 'hidden' })
      }
      await save()
      await check('saved', /^Saved$/)
      const original = await saved(p)
      assert.deepEqual(original.sound, initial.sound)
      await p.evaluate(key => {
        const write = Storage.prototype.setItem
        Storage.prototype.setItem = function (k, value) {
          if (k === key) throw new DOMException('Full', 'QuotaExceededError')
          return write.call(this, k, value)
        }
      }, storageKey)
      await save()
      await check('failed', /Unsaved.*Save failed.*Download JSON/)
      await p.press('[data-param="tone.fold"]', 'ArrowUp')
      await check('unsaved', /Unsaved.*Download JSON.*Fold/i, [[320, 390], [510, 320]])
      assert.deepEqual(await saved(p), original)
      assert.equal(await p.innerText('#power'), 'Start')
      assert.deepEqual(errors, [])
    } finally { await p.close() }
  }
}

export async function pageZoom(browser, url, capture) {
  // Page scale halves the visible CSS dimensions, independently of DPR.
  // Tab through each compact header layout before opening the picker and starter.
  for (const width of [320, 428, 510]) {
    const page = await browser.newPage({ viewport: { width, height: 320 }, deviceScaleFactor: 2, colorScheme: 'dark' })
    try {
      page.setDefaultTimeout(6000)
      await page.addInitScript(observe)
      await page.goto(url)
      const cdp = await page.context().newCDPSession(page)
      await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 2 })
      await page.waitForFunction(() => visualViewport.scale === 2 && document.body.clientHeight === 160)
      const press = key => page.keyboard.press(key)
      for (const id of ['power', 'panic', 'rack', 'diagram', 'menu', 'stage', 'begin']) {
        await press('Tab')
        assert(await page.locator('#' + id + ':focus').count())
        if (id !== 'stage') {
          const button = page.locator('#' + id)
          assert(await button.evaluate(el => {
            const r = el.getBoundingClientRect()
            return [r.left + 1, r.right - 1].every(x => el.contains(document.elementFromPoint(x, r.top + r.height / 2)))
          }), id + ' obscured on keyboard focus at ' + width)
        }
      }
      await press('Enter')
      assert(await page.getByRole('searchbox').evaluate(el => el === document.activeElement))
      await press('Escape')
      assert(await page.locator('#begin:focus').count())
      await press('Tab')
      assert(await page.locator('#try:focus').count())
      await press('Enter')
      await page.locator('#empty').waitFor({ state: 'hidden' })
      assert.match(await page.title(), /^01/)
      assert.deepEqual(await page.evaluate(() => [writes, scrollX, scrollY]), [0, 0, 0])
    } finally { await page.close() }
  }
  const sizes = [[510, 320], [510, 388], [510, 390], [618, 320], [620, 320], [320, 320],
    [426, 320], [428, 320], [502, 320], [504, 320],
    [320, 510], [680, 390], [640, 320], [720, 495], [390, 844], [320, 640], [844, 390],
    [618, 510], [620, 510], [710, 390], [712, 390], [320, 620], [320, 622],
    [640, 400], [640, 402], [320, 480], [320, 482]]
  for (const [width, height] of sizes) {
    const p = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2, hasTouch: true })
    try {
      p.setDefaultTimeout(6000)
      await p.addInitScript(observe)
      await p.goto(url)
      const cdp = await p.context().newCDPSession(p)
      const visible = async selector => {
        const targets = p.locator(selector)
        assert.equal(await targets.count(), selector.split(',').length)
        const blocked = await targets.evaluateAll(elements => {
          const { offsetLeft: x, offsetTop: y, width, height } = visualViewport
          return elements.filter(el => {
            const r = el.getBoundingClientRect()
            return r.width < 44 || r.height < 44 || r.left < x || r.top < y ||
              r.right > x + width || r.bottom > y + height ||
              !el.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2))
          }).map(el => el.id || el.tagName)
        })
        assert.deepEqual(blocked, [], width + '×' + height + ' at 200% · clipped or obstructed controls')
      }
      await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 2 })
      await p.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))))
      assert.equal(await p.evaluate(() => visualViewport.scale), 2)
      await capture(p, 'PLAY-zoom-' + width + 'x' + height)
      await visible('#begin, #try, #panic, #menu')
      const tools = await p.locator('#tools').boundingBox()
      for (const id of ['#begin', '#try']) {
        const rect = await p.locator(id).boundingBox()
        assert(rect.y + rect.height <= tools.y || rect.x + rect.width <= tools.x, id + ' overlaps camera tools')
      }
      await p.click('#menu')
      await visible('#panic, #close, #items :focus')
      await p.keyboard.press('Escape')
      await p.tap('#begin')
      assert(await p.getByRole('searchbox').evaluate(el => document.activeElement === el))
      await visible('#panic, #close, #items input')
      await p.keyboard.press('Escape')
      assert(await p.locator('#begin:focus').count())
      // Tap the actual center without a locator scrolling the target into view.
      const { x, y } = await centre(p.locator('#try'))
      await p.touchscreen.tap(x, y)
      await p.locator('#empty').waitFor({ state: 'hidden' })
      assert.match(await p.title(), /^01/)
      assert.deepEqual(await p.locator('.face').evaluateAll(nodes => nodes.map(n => n.dataset.instance)),
        initial.sound.modules.map(m => m.id))
      assert.equal(await p.locator('[data-cable]').count(), initial.sound.cables.length)
      assert.equal(await p.textContent('#monitor'), initial.sound.monitor)
      assert.equal(await p.innerText('#power'), 'Start')
      await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 })
      await p.waitForFunction(() => document.querySelector('#stage').clientWidth === innerWidth)
      assert.deepEqual(await p.evaluate(() => [writes, scrollX, scrollY]), [0, 0, 0])
    } finally { await p.close() }
  }
}

export async function playTests(browser, url, wasm, capture) {
  await backToGuest(browser, url, '{')
  await backToGuest(browser, url, JSON.stringify(voiceLesson.patch))
  await pickerFocus(browser, url)
  await pageZoom(browser, url, capture)
  await compactFeedback(browser, url, capture)
  await cancelAndRecover(browser, url, capture)
  const errors = []
  for (const mode of ['mouse', 'keyboard', 'touch']) {
    const page = await browser.newPage({ viewport: { width: 1440, height: 990 }, hasTouch: true })
    page.setDefaultTimeout(6000)
    page.on('pageerror', e => errors.push(e.message))
    try { await instrument(page, url, wasm, capture, mode) }
    finally { await page.close() }
    assert.deepEqual(errors, [])
  }
  const page = await browser.newPage()
  page.setDefaultTimeout(6000)
  page.on('pageerror', e => errors.push(e.message))
  await page.goto(url)
  await page.click('#try')
  assert.match(await page.title(), /^01/)
  await page.press('[data-param="tone.fold"]', 'ArrowUp')
  assert.match(await page.title(), /Custom rack/)
  await page.click('#undo')
  assert.match(await page.title(), /^01/)
  const original = await saved(page)
  for (const [id, rack] of [['01', initial], ['02', voice]]) {
    await page.goto(url + '?lesson=' + id)
    await page.reload()
    assert.deepEqual(JSON.parse(await readFileFromMenu(page, async loc =>
      typeof loc === 'string' ? page.click(loc) : loc.click())).sound, rack.sound)
    assert.deepEqual(await saved(page), original)
  }
  await page.press('[data-param="tone.fold"]', 'ArrowUp')
  assert.match(await page.innerText('#message'), /Unsaved/)
  assert.deepEqual(await saved(page), original)
  for (const query of ['03', '01&lesson=02', '', 'https://invalid.test/']) {
    await page.goto(url + '?lesson=' + query)
    assert.match(await page.innerText('#message'), /Invalid lesson link/)
    assert.deepEqual(await saved(page), original)
  }
  await page.close()
  assert.deepEqual(errors, [])
}

async function cancelAndRecover(browser, url, capture) {
  const p = await browser.newPage({ viewport: { width: 390, height: 844 }, hasTouch: true, locale: 'ja-JP' })
  const errors = []
  p.on('pageerror', e => errors.push(e.message))
  p.setDefaultTimeout(6000)
  await p.addInitScript(observe)
  await p.goto(url)
  await p.tap('#begin')
  await p.getByRole('searchbox').fill('ＦＯＬＤ')
  assert.equal(await p.locator('#items button:visible').filter({ hasText: /tzdm-/ }).count(), 1)
  await capture(p, 'PLAY-search')
  await p.tap('#close')
  assert(await p.locator('#begin:focus').count())
  await p.press('#stage', 'Shift+F10')
  await action(p, 'Precise placement').press('Enter')
  await action(p, /tzdm-fold/).press('Enter')
  await p.getByLabel('Left HP').press('Escape')
  assert(await p.locator('#stage:focus').count())
  const cdp = await p.context().newCDPSession(p)
  const send = (type, ...touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints })
  const a = { x: 70, y: 250 }, b = { x: 190, y: 250 }
  await send('touchStart', a)
  await send('touchCancel')
  await send('touchStart', a)
  await send('touchStart', a, b)
  await send('touchMove', a, { ...b, x: 240 })
  await p.waitForTimeout(550)
  await send('touchEnd')
  assert(await p.isHidden('#sheet'))
  assert.equal(await p.evaluate(() => writes), 0)
  await p.tap('#try')
  await p.tap('#lessons')
  await p.locator('a[href="?lesson=02"]').tap()
  await action(p, 'Keep editing').tap()
  assert.equal(p.url(), url)
  await p.tap('#lessons')
  await p.locator('a[href="?lesson=02"]').tap()
  await action(p, 'Replace patch').tap()
  assert.equal(p.url(), url + '?lesson=02')
  await p.goBack()
  await action(p, 'Keep editing').tap()
  assert.match(await p.title(), /^02/)
  await p.tap('#power')
  await p.waitForFunction(() => window.trace?.windows.length)
  await p.focus('[data-note="60"]')
  await p.keyboard.down('Space')
  await p.waitForFunction(() => trace.peak > 0)
  await send('touchStart', await centre(p.locator('[data-note="72"]')))
  await p.waitForFunction(() => trace.events.at(-1)?.note === 72)
  await send('touchCancel')
  // Keep the trace identity in the page across both view changes.
  const cancelled = await p.waitForFunction(() => {
    const [applied, on60, on72, off72] = trace.events
    if (!off72) return false
    if (applied.type !== 'applied' || applied.generation !== 1 ||
        on60.type !== 'noteOn' || on60.note !== 60 || on72.type !== 'noteOn' || on72.note !== 72 ||
        off72.type !== 'noteOff' || off72.note !== 72 || off72.owner !== on72.owner)
      throw new Error('Unexpected touch cancellation sequence')
    let id = 0, frame = 0
    for (const e of [on60, on72, off72]) {
      if (e.code !== 0 || e.generation !== applied.generation ||
          !Number.isSafeInteger(e.owner) || e.owner < 0 || e.owner > 15 ||
          !Number.isSafeInteger(e.id) || e.id <= id || !Number.isSafeInteger(e.frame) || e.frame < frame)
        throw new Error('Invalid note receipt before releasing 60')
      id = e.id
      frame = e.frame
    }
    return { source: trace, on60: { ...on60 }, off72: { ...off72 } }
  })
  await p.keyboard.up('Space')
  await p.tap('#diagram')
  await p.tap('#rack')
  const sample = await p.waitForFunction(({ source, on60, off72 }) => {
    if (trace !== source) throw new Error('Audio trace changed during view switch')
    const off60 = trace.events[4]
    if (!off60) return false
    if (off60.type !== 'noteOff' || off60.note !== 60 || off60.code !== 0 ||
        off60.owner !== on60.owner || off60.generation !== on60.generation ||
        !Number.isSafeInteger(off60.id) || off60.id <= off72.id ||
        !Number.isSafeInteger(off60.frame) || off60.frame < off72.frame)
      throw new Error('Invalid Note 60 release receipt')
    const threshold = off60.frame + Math.ceil(trace.rate * .23)
    const first = trace.windows.find(w => w.frame >= threshold)
    if (!first) return false
    // Return the first eligible window even if it is loud. Never wait for a quieter one.
    return { off72, off60, threshold, windowFrame: first.frame,
      events: trace.events.map(e => [e.type, e.note ?? null]),
      peak: Math.max(...first.samples.map(Math.abs)), writes }
  }, cancelled)
  const { off72, off60, threshold, windowFrame, ...result } = await sample.jsonValue()
  console.log('PLAY release 60', { off72, off60, threshold, windowFrame, peak: result.peak })
  assert.deepEqual(result, { events: [['applied', null], ['noteOn', 60], ['noteOn', 72],
    ['noteOff', 72], ['noteOff', 60]], peak: 0, writes: 0 })
  await p.tap('#power')
  await p.close()
  assert.deepEqual(errors, [])
}
