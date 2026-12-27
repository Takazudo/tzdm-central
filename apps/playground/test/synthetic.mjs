import assert from 'node:assert/strict'
import { buildSync } from 'esbuild'

// This DOM and the detents belong only to the synthetic harness. The approved
// AR switches stay fixed or unavailable, and its trigger has no event binding.
export async function synthetic(browser) {
  const page = await browser.newPage({ hasTouch: true })
  await page.setContent('<button id="switch">Mode</button><select aria-label="Detent"></select><button id="gate">Gate</button>')
  const script = buildSync({ write: false, bundle: true, stdin: {
    resolveDir: process.cwd(),
    contents: `
      import { detent } from '@tzdm/editor/commands'
      import { momentary } from './src/notes.mjs'
      const modes = ['Loop', 'Attack', 'Hold']
      const toggle = document.getElementById('switch'), list = document.querySelector('select')
      for (const name of modes) list.add(new Option(name, name))
      window.historyEntries = []
      window.events = []
      function choose(mode) {
        list.value = mode
        toggle.textContent = mode
        historyEntries.push(mode)
      }
      toggle.onclick = () => choose(detent(modes, list.value))
      toggle.onkeydown = e => {
        if (e.key === 'ArrowLeft' || e.key === 'ArrowRight')
          choose(detent(modes, list.value, e.key === 'ArrowLeft' ? -1 : 1))
      }
      list.onchange = () => choose(list.value)
      momentary(document.getElementById('gate'), () => events.push('down'), () => events.push('up'))
    `,
  } })
  await page.addScriptTag({ content: script.outputFiles[0].text })
  await page.tap('#switch')
  await page.press('#switch', 'Space')
  await page.press('#switch', 'ArrowLeft')
  await page.selectOption('select', 'Loop')
  const gate = page.locator('#gate')
  await gate.hover()
  await page.mouse.down()
  assert.deepEqual(await page.evaluate(() => events), ['down'])
  await page.mouse.move(500, 250)
  await page.mouse.up()
  await gate.focus()
  await page.keyboard.down('Enter')
  await page.keyboard.down('Enter')
  await page.keyboard.up('Enter')
  await gate.tap()
  assert.deepEqual(await page.evaluate(() => events), ['down', 'up', 'down', 'up', 'down', 'up'])
  assert.deepEqual(await page.evaluate(() => historyEntries), ['Attack', 'Hold', 'Attack', 'Loop'])
  await page.close()
}
