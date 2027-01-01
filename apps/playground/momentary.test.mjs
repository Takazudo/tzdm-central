import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { chromium } from 'playwright'

const source = readFileSync(new URL('./src/notes.mjs', import.meta.url), 'base64')

async function fixture(browser, exercise) {
  const context = await browser.newContext()
  try {
    const page = await context.newPage()
    const errors = []
    page.on('pageerror', error => errors.push(error.message))
    await page.setContent('<button id="a">A</button><button id="b">B</button><iframe></iframe>')
    await page.evaluate(async url => {
      const { momentary } = await import(url)
      window.events = []
      window.reset = {}
      for (const button of document.querySelectorAll('button')) {
        const record = action => key => events.push([button.id, action, key])
        reset[button.id] = momentary(button, record('press'), record('release'))
        button.addEventListener('pointerdown', e => { window.pointer = e.pointerId })
        // Check pointerup before automatic capture loss can hide a missed release.
        button.addEventListener('pointerup', () => { window.atUp = events.slice() })
      }
    }, 'data:text/javascript;base64,' + source)
    const check = async (...expected) => {
      assert.deepEqual(await page.evaluate(() => events.splice(0)), expected)
    }
    await check()
    await exercise(page, check)
    assert.deepEqual(errors, [])
  } finally {
    await context.close()
  }
}

test('momentary keeps keyboard and pointer contacts independent across focus, reset and teardown', async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME })
  try {
    await fixture(browser, async (page, check) => {
      const { keyboard, mouse } = page
      const a = page.locator('#a')
      const b = page.locator('#b')
      await a.focus()
      await keyboard.down('Space')
      await keyboard.down('Space')
      await b.focus()
      await keyboard.down('Enter')
      await keyboard.down('Enter')
      await check(['a', 'press', ' '], ['b', 'press', 'Enter'])
      await keyboard.up('Space')
      await check(['a', 'release', ' '])
      await a.focus()
      await keyboard.up('Enter')
      await check(['b', 'release', 'Enter'])

      // Moving focus into a child frame blurs the parent window.
      await keyboard.down('Space')
      await b.focus()
      await keyboard.down('Enter')
      await page.locator('iframe').evaluate(frame => frame.contentWindow.focus())
      await check(['a', 'press', ' '], ['b', 'press', 'Enter'],
        ['a', 'release', ' '], ['b', 'release', 'Enter'])
      await a.focus()
      await keyboard.up('Space')
      await keyboard.up('Enter')
      await check()

      // Reset silently forgets a contact. A repeat cannot restart it.
      await keyboard.down('Space')
      await page.evaluate(() => reset.a())
      await keyboard.down('Space')
      await keyboard.up('Space')
      await check(['a', 'press', ' '])
      await keyboard.press('Space')
      await check(['a', 'press', ' '], ['a', 'release', ' '])

      await a.evaluate(button => { button.disabled = true })
      await a.hover()
      await mouse.down()
      await mouse.up()
      await check()
      await a.evaluate(button => { button.disabled = false })

      await b.focus()
      await keyboard.down('Enter')
      await check(['b', 'press', 'Enter'])
      for (const end of ['pointerup', 'pointercancel', 'lostpointercapture']) {
        await a.hover()
        await mouse.down()
        await mouse.move(400, 300)
        const id = await a.evaluate(button => button.hasPointerCapture(pointer) ? pointer : null)
        assert.ok(Number.isInteger(id))
        await check(['a', 'press', id])
        const release = ['a', 'release', id]
        if (end === 'pointerup') {
          await mouse.up()
          assert.deepEqual(await page.evaluate(() => atUp), [release])
        } else if (end === 'pointercancel') {
          // Only cancellation is synthetic. Use the captured mouse contact.
          await a.dispatchEvent(end, { pointerId: id })
        } else {
          await a.evaluate(button => button.releasePointerCapture(pointer))
          await mouse.move(401, 300)
        }
        await check(release)
        if (end !== 'pointerup') {
          await a.hover()
          await mouse.up()
          await check()
        }
      }
      await keyboard.up('Enter')
      await check(['b', 'release', 'Enter'])
    })

    // Closing the context disposes listeners. Reset above leaves them installed.
    await fixture(browser, async (page, check) => {
      await page.focus('#a')
      await page.keyboard.up('Space')
      await check()
      await page.keyboard.press('Space')
      await check(['a', 'press', ' '], ['a', 'release', ' '])
    })
  } finally {
    await browser.close()
  }
})
