// After the site build, exercise the real panel viewer without contacting a server.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {resolve, sep} from 'node:path';
import {chromium} from 'playwright';

const {instruments} = JSON.parse(execFileSync('python3', ['-B', '-m', 'software.trials.source.catalogue'],
  {encoding: 'utf8', maxBuffer: 4 * 1024 * 1024}));
const dist = resolve('doc/dist');
const origin = 'http://prototype.test';
const browser = await chromium.launch();
try {
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route('**/*', route => {
    const url = new URL(route.request().url());
    const path = resolve(dist, '.' + decodeURIComponent(url.pathname) +
      (url.pathname.endsWith('/') ? 'index.html' : ''));
    if (url.origin !== origin || !path.startsWith(dist + sep)) return route.abort();
    return route.fulfill({path});
  });
  const panels = page.locator('.pv [data-front]');
  const status = page.locator('.pv [role="status"]');
  let direct = 0, history = 0;
  for (const row of instruments) {
    for (const {id, viewer} of row.fronts) {
      if (['P001', 'P028', 'P037', 'P061', 'P065', 'P106'].includes(row.study)) {
        await page.goto(new URL(viewer, origin).href);
        await panels.first().waitFor();
        direct++;
      } else {
        await page.evaluate(path => {
          window.history.replaceState(null, '', path);
          window.dispatchEvent(new PopStateEvent('popstate'));
        }, viewer);
        history++;
      }
      assert.equal(await status.textContent(), id, viewer);
      assert.equal(await panels.count(), 1, viewer);
      assert.equal(await panels.getAttribute('data-front'), id, viewer);
    }
  }
  assert.deepEqual(errors, []);
  assert.equal(direct + history, 780);
  console.log('Selected all 780 fronts in Chromium', {direct, history});
} finally {
  await browser.close();
}
