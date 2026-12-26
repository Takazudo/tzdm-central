// Private CSS projection of the PNGs verified by proof.py. Keep the layers
// separate until paint. The two integer device grids are measured in Python.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import { chromium } from 'playwright'
import { bindings, margin, model, panel } from '../rack/art.mjs'

const { elements, sizes } = JSON.parse(readFileSync(0, 'utf8'))
const images = {}
for (const key of Object.keys(sizes)) {
  images[key] = readFileSync(join(process.argv[2], key + '.png')).toString('base64')
}
const px = sizes.fold[1] / panel.height
const travel = sizes.track[1] - sizes.cap[1]
const poses = ['default', 'min', 'max']

function picture(pose, patched) {
  let html = `<section><img src="data:image/png;base64,${images.fold}">`
  for (const [id, el] of Object.entries(elements)) {
    const at = `left:${el.x * px}px;top:${el.y * px}px`
    let asset = el.kind
    let transform = ''
    if (el.group === 'params') {
      const value = { default: el.initial, min: 0, max: 1 }[pose]
      if (el.kind === 'slider') {
        html += `<img style="${at}" src="data:image/png;base64,${images.track}">`
        asset = 'cap'
        transform = `translateY(${(0.5 - value) * travel}px)`
      } else {
        asset = id
        transform = `rotate(${270 * value - 135}deg)`
      }
    }
    html += `<img data-id="${id}" style="${at};transform:translate(-50%,-50%) ${transform}"
      src="data:image/png;base64,${images[asset]}">`
    if (patched && el.group !== 'params') html += `<i data-id="${id}" style="${at}"></i>`
  }
  return html + '</section>'
}

const browser = await chromium.launch()
try {
  const page = await browser.newPage({ deviceScaleFactor: 1 })
  const sheets = [false, true].flatMap(patched => poses.map(pose => picture(pose, patched)))
  await page.setContent(`<style>
    body{margin:0}main{display:flex;gap:4px;transform-origin:0 0;width:max-content}
    section{position:relative}img{display:block}
    img:not(:first-child),i{position:absolute;transform:translate(-50%,-50%)}
    i{width:6px;height:6px;border-radius:50%;background:#57dcec;border:1px solid #101010}
    </style><main>${sheets.join('')}</main>`)
  await page.evaluate(() => Promise.all([...document.images].map(img => img.decode())))
  const main = page.locator('main')
  let worst = 0
  async function measure(zoom) {
    const columns = await main.evaluate(node => [...node.children].map(col => {
      const face = col.firstElementChild.getBoundingClientRect()
      return [...col.querySelectorAll('[data-id]')].map(part => {
        const box = part.getBoundingClientRect()
        return [part.dataset.id, box.x - face.x + box.width / 2, box.y - face.y + box.height / 2]
      })
    }))
    assert.equal(columns.length, 6)
    for (const [i, points] of columns.entries()) {
      assert.equal(points.length, i < 3 ? 8 : 12)
      for (const [id, x, y] of points) {
        const part = bindings[id]
        const { axis, min, max } = part.motion
        const expectedY = axis === 'y'
          ? min[1] + model.params[id][poses[i % 3]] * (max[1] - min[1]) : part.y
        worst = Math.max(worst, Math.abs(x - (part.x + margin) * px * zoom),
          Math.abs(y - expectedY * px * zoom))
        assert(worst <= 1, `${id} at ${zoom}×: ${worst} CSS px`)
      }
    }
  }
  for (const zoom of [0.75, 1, 360 / sizes.fold[1], 2]) {
    await page.setViewportSize({ width: 800, height: Math.round(sizes.fold[1] * zoom) })
    await page.emulateMedia({ colorScheme: 'light' })
    await main.evaluate((node, z) => { node.style.transform = `scale(${z})` }, zoom)
    await measure(zoom)
    await main.evaluate((node, z) => { node.style.transform = `translate(23.5px,14px) scale(${z})` }, zoom)
    await measure(zoom)
    await page.setViewportSize({ width: 200, height: 140 })
    await page.emulateMedia({ colorScheme: 'dark' })
    await page.evaluate(() => window.scrollTo(document.body.scrollWidth, document.body.scrollHeight))
    assert(await page.evaluate(() => scrollX > 0 && scrollY > 0))
    await measure(zoom)
  }
  console.log('Chromium', browser.version(), 'PNG layers at 75%, 100%, fit (150%), 200% · max CSS px', worst)
} finally {
  await browser.close()
}
