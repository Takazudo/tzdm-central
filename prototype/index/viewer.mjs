// Serve only built files, including in CI. Optional captures stay outside the site.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve, sep } from "node:path";
import { chromium } from "playwright";

const dist = resolve("doc/dist");
const origin = "http://prototype.test";
const url = origin + "/docs/prototype/panels/";
const captures = process.env.FRONT_CAPTURES;
const rows = JSON.parse(await readFile(dist + "/prototype-data/fronts.json"));
const catalog = JSON.parse(await readFile(dist + "/prototype-data/index.json"));
assert.deepEqual(rows.map(r => r.key), catalog.versions.map(r => r.key));
const cards = rows.flatMap(row => row.layouts.map(f => ({ ...f, row, id: row.key + "-" + f.layout })));
assert.equal(new Set(cards.map(f => f.id)).size, 780);
const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || process.env.CHROME });
const errors = [], requests = [];
const page = await browser.newPage({ hasTouch: true });
page.setDefaultTimeout(10000);
page.on("pageerror", e => errors.push(e.message));
page.on("console", m => { if (m.type() === "error" && !m.text().includes("503")) errors.push(m.text()); });
let directory = dist;
await page.route("**/*", route => {
  const u = new URL(route.request().url());
  if (u.origin !== origin) return route.abort();
  const path = decodeURIComponent(u.pathname);
  if (path.startsWith("/prototype-data/")) requests.push(path);
  const file = resolve(directory, "." + path + (path.endsWith("/") ? "index.html" : ""));
  assert(file.startsWith(directory + sep));
  return route.fulfill({ path: file });
});
const pv = page.locator(".pv");
const byName = name => pv.getByRole("button", { name, exact: true });
const status = pv.locator('[role="status"]');
const figures = pv.locator("[data-front]");
const search = pv.getByRole("searchbox");
const ready = () => pv.locator("img").evaluateAll(images => Promise.all(images.map(i => i.decode())));
async function capture(name) {
  await ready();
  await page.evaluate(() => document.fonts.ready);
  if (captures) await page.screenshot({ path: captures + "/" + name + ".png" });
  return pv.evaluate(node => {
    if (document.documentElement.scrollWidth > innerWidth) throw Error("page overflow");
    const style = getComputedStyle(node);
    return ["--zd-fg", "--zd-bg", "--zd-muted", "--zd-accent", "font-size", "line-height"]
      .map(k => style.getPropertyValue(k)).concat([".pv-tools", ".pv-stage", ".pv-panels"].map(s => {
        const css = getComputedStyle(node.querySelector(s));
        return [css.padding, css.gap, css.backgroundColor];
      }));
  });
}
try {
  for (const colorScheme of ["light", "dark"]) for (const width of [390, 800, 801, 1440]) {
    await page.setViewportSize({ width, height: width === 390 ? 844 : 900 });
    await page.emulateMedia({ colorScheme });
    const prefix = width + "-" + colorScheme;
    if (process.env.FRONT_BASELINE) {
      directory = resolve(process.env.FRONT_BASELINE);
      await page.goto(origin + "/docs/panels/");
      await capture(prefix + "-before");
      directory = dist;
    }
    await page.goto(origin + "/docs/panels/");
    assert.equal(await pv.locator("figure").count(), 20);
    const styles = await capture(prefix + "-reference");
    requests.length = 0;
    await page.goto(url);
    await figures.first().waitFor();
    assert.equal(await status.textContent(), "1–20 of 130 layouts");
    assert.deepEqual(await capture(prefix + "-viewer"), styles);
    assert.equal(requests.length, 21);
    assert.equal(requests[0], "/prototype-data/fronts.json");
    assert.deepEqual(await figures.evaluateAll(fs => fs.map(f => f.dataset.front)),
      catalog.versions.filter(r => r.key.endsWith("-Core")).slice(0, 20).map(r => r.key + "-" + r.selected));
    if (width === 390) {
      await figures.first().locator("button").tap();
      await byName("Return to results").first().tap();
      assert.equal(await figures.count(), 20);
    }
  }
  const menus = pv.locator("select");
  for (const [version, count] of [["A",130], ["B",130], ["All",390]]) {
    await menus.nth(0).selectOption(version);
    assert.equal(await status.textContent(), `1–20 of ${count} layouts`);
  }
  for (const layout of ["Compact", "Play", "Both"]) {
    await menus.nth(1).selectOption(layout);
    assert.equal(await status.textContent(), `1–20 of ${layout === "Both" ? 780 : 390} layouts`);
  }
  for (const family of new Set(rows.map(row => row.family))) {
    await menus.nth(2).selectOption(family);
    const n = cards.filter(c => c.row.family === family).length;
    assert.equal(await status.textContent(), `1–${Math.min(n,20)} of ${n} layouts`);
  }
  const start = performance.now();
  await byName("All 780 layouts").click();
  const counts = {};
  const groups = { in: "jack", out: "jack", knob: "knob", slider: "slider", toggle: "switch", lamp: "lamp" };
  for (let offset = 0; offset < cards.length; offset += 20) {
    if (offset) await byName("Next").click();
    if (!(offset % 200)) console.log("Checking from", offset + 1);
    await ready();
    const found = await figures.evaluateAll(fs => fs.map(f => {
      const img = f.querySelector("img"), svg = f.querySelector("svg");
      const a = img.getBoundingClientRect(), b = svg.getBoundingClientRect();
      return { id: f.dataset.front, image: img.getAttribute("src"), width: a.width, height: a.height,
        aligned: a.x === b.x && a.y === b.y && a.width === b.width && a.height === b.height,
        links: [...f.querySelectorAll("a")].map(a => a.getAttribute("href")),
        screws: [...svg.querySelectorAll('[data-layer="screw"] > g')].map(g => g.getAttribute("transform")),
        parts: [...svg.querySelectorAll("[data-part]")].map(g =>
          [g.dataset.part, g.parentElement.dataset.layer, g.getAttribute("transform")]).sort() };
    }));
    assert.equal(found.length, 20);
    for (const [i, item] of found.entries()) {
      const { id, w, h, row, layout, points, screws } = cards[offset + i];
      assert.equal(item.id, id);
      assert(item.aligned && Math.abs(item.width - w * 3.1) < .02 && Math.abs(item.height - h * 3.1) < .02);
      assert.equal(item.image, "/prototype-data/" + id + "-visual_evidence.svg");
      assert.deepEqual(item.links, ["/docs/prototype/" + id.slice(0,4).toLowerCase() + "/?variant=" +
        row.key.slice(5) + "&layout=" + layout, item.image]);
      assert.deepEqual(item.screws, screws.map(([x,y]) => `translate(${x} ${y})`));
      assert.deepEqual(item.parts, points.map(([ref,x,y,r]) => {
        const group = groups[row.controls[ref][0][0]];
        counts[group] = (counts[group] || 0) + 1;
        return [ref, group, `translate(${x} ${y})` + (r ? ` rotate(${r})` : "")];
      }).sort());
    }
  }
  console.log(browser.version(), "780 fronts", counts, Math.round(performance.now() - start), "ms");
  console.log("resources", await page.evaluate(() => ({
    nodes: document.querySelectorAll("*").length, heap: performance.memory?.usedJSHeapSize,
  })));
  for (const id of ["P001", "P061", "P106", "P130"]) {
    await search.fill(id);
    assert.equal(await figures.count(), 6);
    await page.locator(".pv-stage").evaluate(s => s.scrollIntoView({block:"start"}));
    await capture(id);
  }
  await search.fill("no such study");
  assert.match(await status.textContent(), /No layouts/);
  await byName("Reset").click();
  assert.equal(await status.textContent(), "1–20 of 130 layouts");
  // Start the navigation scenario on a fresh document. The exhaustive filter
  // and pagination traversal above can fill Chromium's session history.
  await page.goto(url);
  await figures.first().waitFor();
  for (const layer of [...Object.keys(counts), "screw"]) {
    const choice = pv.locator('input[name="' + layer + '"]');
    await choice.uncheck();
    assert(await pv.locator("[data-layer]").evaluateAll((gs, layer) =>
      gs.every(g => (getComputedStyle(g).display === "none") === (g.dataset.layer === layer)), layer));
    await choice.check();
  }
  await byName("Bare panels").click();
  assert.equal(await pv.locator("[data-layer]:visible").count(), 0);
  await page.locator(".pv-stage").evaluate(s => s.scrollIntoView({block:"start"}));
  await capture("bare");
  await byName("Show all").click();
  await search.fill("Fader Velocity");
  assert.equal(await figures.count(), 1);
  await search.fill("P061");
  await pv.locator('input[name="slider"]').uncheck();
  await pv.locator('input[type="range"]').press("ArrowRight");
  const panel = figures.first().locator("button");
  const listUrl = page.url();
  await panel.press("Enter");
  await byName("Return to results").first().waitFor();
  const focusedUrl = page.url();
  assert.equal(new URL(focusedUrl).searchParams.get("front"), "P061-Core-Compact");
  await page.reload();
  await figures.first().waitFor();
  assert.equal(await search.inputValue(), "P061");
  assert.equal(await pv.locator('input[name="slider"]').isChecked(), false);
  assert.equal(new URL(page.url()).searchParams.get("size"), "3.2");
  await page.goBack();
  await page.waitForURL(listUrl);
  await byName("Enlarge P061-Core-Compact").waitFor();
  assert.equal(new URL(page.url()).searchParams.has("front"), false);
  await page.goForward();
  await page.waitForURL(focusedUrl);
  await byName("Return to results").first().click();
  await page.route("**/fronts.json", route => route.fulfill({status:503,body:""}), {times:1});
  await page.reload();
  await byName("Retry").click();
  await figures.first().waitFor();
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}
