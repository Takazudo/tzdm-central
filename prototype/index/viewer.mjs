// Serve only built files, including in CI. Optional captures stay outside the site.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve, sep } from "node:path";
import { chromium } from "playwright";

const dist = resolve("doc/dist");
const origin = "http://prototype.test";
const url = origin + "/docs/prototype/panels/";
const captures = process.env.FRONT_CAPTURES;
const unpack = ({ profiles, proposals }) => proposals.map(row => ({ ...row, controls: Object.fromEntries(
  Object.entries(row.controls).map(([ref, [profile, ...rest]]) => [ref, [structuredClone(profiles[profile]), ...rest]])) }));
function pack(proposals) {
  const profiles = [];
  return { proposals: proposals.map(row => ({ ...row, controls: Object.fromEntries(
    Object.entries(row.controls).map(([ref, [profile, ...rest]]) => {
      const wire = JSON.stringify(profile);
      if (!profiles.includes(wire)) profiles.push(wire);
      return [ref, [profiles.indexOf(wire), ...rest]];
    })) })), profiles: profiles.map(p => JSON.parse(p)) };
}
const wire = JSON.parse(await readFile(dist + "/prototype-data/fronts.json"));
assert.equal(wire.v, 2);
const rows = wire.proposals.map(([key,name,family,selected,ids,pair]) => {
  const refs = ids.map(id => wire.labels[id]);
  const controls = Object.fromEntries(refs.map(([ref,profile,label,centre]) =>
    [ref,[wire.profiles[profile],label,centre]]));
  const layouts = pair.map(([layout,size,points]) => {
    const [hp,w,h,screws] = wire.sizes[size];
    return {layout,hp,w,h,screws,points:points.map(([i,p]) => [refs[i][0],...wire.positions[p]])};
  });
  return {key,name,family,selected,controls,layouts};
});
assert.deepEqual(unpack(pack(rows)), rows);
const catalog = JSON.parse(await readFile(dist + "/prototype-data/index.json"));
assert.deepEqual(rows.map(r => r.key), catalog.versions.map(r => r.key));
const cards = rows.flatMap(row => row.layouts.map(f => ({ ...f, row, id: row.key + "-" + f.layout })));
const defaults = cards.filter(c => c.row.key.endsWith("-Core") && c.row.selected === c.layout);
const studies = defaults.length;
assert.equal(studies, 260);
assert.equal(rows.length, 780);
assert.equal(new Set(rows.map(r => r.family)).size, 45);
assert.equal(cards.filter(c => c.row.family === "drum-circuits").length, 48);
assert.equal(cards.filter(c => c.row.family === "kick-rumble").length, 12);
for (const [family, count] of [["scale-quantizers", 60], ["chord-quantizers", 30], ["quantized-melody", 30],
  ["time-quantizers", 30], ["quantized-control", 30]])
  assert.equal(cards.filter(c => c.row.family === family).length, count);
assert.deepEqual(cards.map(c => c.id), Array.from({ length: studies }, (_, i) =>
  ["Core", "A", "B"].flatMap(v => ["Compact", "Play"].map(l =>
    "P" + String(i + 1).padStart(3, "0") + "-" + v + "-" + l))).flat());
assert.equal(new Set(cards.map(f => f.id)).size, studies * 6);
const label = n => `${Math.min(n, 20)} of ${n} layouts loaded${n <= 20 ? " · End of results" : ""}`;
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
const settle = () => page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve()))));
const ready = async () => { await settle(); return pv.locator("img").evaluateAll(images => Promise.all(images.map(i => i.decode()))); };
async function capture(name) {
  await ready();
  await page.evaluate(() => document.fonts.ready);
  if (captures) await page.screenshot({ path: captures + "/" + name + ".png" });
  return pv.evaluate(node => {
    if (document.documentElement.scrollWidth > innerWidth) throw Error("page overflow");
    const style = getComputedStyle(node);
    return ["--zd-fg", "--zd-bg", "--zd-muted", "--zd-accent", "--pv-control", "font-size", "line-height"]
      .map(k => style.getPropertyValue(k)).concat([".pv-tools", ".pv-stage", ".pv-panels"].map(s => {
        const css = getComputedStyle(node.querySelector(s));
        return [css.padding, css.gap, css.backgroundColor];
      }));
  });
}
async function compareStates(prefix, build) {
  const geometry = [];
  for (const [name, query] of [["populated", "?q=P001"], ["focused", "?q=P001&front=P001-Core-Compact&zoom=6.0"],
    ["empty", "?q=no-match"], ["error", ""]]) {
    if (name === "error") await page.route("**/fronts.json", r => r.fulfill({ status: 503 }), { times: 1 });
    await page.goto(url + query);
    if (name === "error") await byName("Retry").waitFor();
    else if (name === "empty") await status.filter({ hasText: "No layouts" }).waitFor();
    else {
      await figures.first().waitFor();
      await figures.first().evaluate(f => f.scrollIntoView({ block: "center" }));
      await ready();
      if (name === "focused") assert(await figures.locator("button:focus").count());
      geometry.push(await figures.first().evaluate(f => {
        const stage = f.closest(".pv-stage");
        const scale = getComputedStyle(stage).getPropertyValue("--pv-mm");
        const sizes = [stage, f, f.querySelector(".pv-drawing"), f.querySelector("button"), f.querySelector("figcaption")]
          .map(e => [e.clientWidth, e.scrollWidth, getComputedStyle(e).lineHeight]);
        return { scale, sizes, caption: f.querySelector("figcaption").clientHeight };
      }));
      assert.equal(geometry.at(-1).scale, name === "focused" ? "6px" : "3.1px");
    }
    if (name === "empty") await status.scrollIntoViewIfNeeded();
    const styles = await capture(prefix + "-" + build + "-" + name);
    geometry.push(styles, await pv.evaluate(root => {
      const parent = root.parentElement;
      return [parent.clientWidth, getComputedStyle(parent).padding, getComputedStyle(root).margin];
    }));
    if (name === "error") {
      await byName("Retry").press("Enter");
      await figures.first().waitFor();
    }
  }
  return geometry;
}

async function deepLinkReturn(id, list, query) {
  // The list grows in steps of 20 until it holds the linked front.
  const total = Math.min(list.length, Math.ceil((list.findIndex(c => c.id === id) + 1) / 20) * 20);
  const link = url + "?page=7&" + query + "front=" + id + "&zoom=6.0";
  const button = pv.locator(`[data-front="${id}"] button:focus`);
  for (const width of [390, 1440]) {
    const height = width === 390 ? 844 : 900;
    await page.setViewportSize({ width, height });
    for (const mode of ["direct", "reload"]) {
      await page.goto(link);
      await button.waitFor();
      await ready();
      if (mode === "reload") {
        await page.reload();
        await button.waitFor();
        await ready();
      }
      await capture(`${width}-${id}-${mode}-focused`);
      assert.equal(await button.getAttribute("aria-label"), "Return to results");
      // Locator.press would move focus and could scroll an offscreen target into view.
      await page.keyboard.press("Enter");
      await pv.locator(`[data-front="${id}"] button:focus[aria-label="Enlarge ${id}"]`).waitFor();
      await capture(`${width}-${id}-${mode}-returned`);
      assert.equal(new URL(page.url()).searchParams.get("page"), "7");
      // An old last card can now land within the 600 px append window.
      // Reconstruct the original batch edge independently from the flex rows.
      const edge = await figures.evaluateAll((figures, n) => {
        const stage = figures[0].closest(".pv-stage");
        const bottom = Math.max(...figures.slice(0, n).map(f => f.getBoundingClientRect().bottom));
        return bottom + parseFloat(getComputedStyle(stage).paddingBottom);
      }, total);
      const expected = edge <= height + 600 ? Math.min(total + 20, list.length) : total;
      await page.waitForFunction(n => document.querySelectorAll(".pv [data-front]").length === n, expected);
      assert.deepEqual(await figures.evaluateAll(fs => fs.map(f => f.dataset.front)),
        list.slice(0, expected).map(c => c.id));
      const { y, height: h } = await button.boundingBox();
      console.log(width, mode, id, "focused list button", y, y + h);
      assert(y >= 0 && y + h <= height, "Returned panel outside viewport");
      assert(await button.evaluate(b => {
        const r = b.getBoundingClientRect();
        return b.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2));
      }), "Focused panel must be uncovered");
    }
  }
}

async function mobileDrawing() {
  await page.setViewportSize({ width: 390, height: 844 });
  const session = await page.context().newCDPSession(page);
  const send = (type, ...touchPoints) => session.send("Input.dispatchTouchEvent", { type, touchPoints });
  const card = id => pv.locator(`[data-front="${id}"]`);
  const wide = card("P002-Core-Play"), narrow = card("P004-Core-Compact");
  const pan = wide.locator(".pv-drawing");
  await page.goto(url + "?layouts=Both&size=8");
  await wide.waitFor();
  await ready();
  await wide.evaluate(e => window.scrollBy(0, e.getBoundingClientRect().top - 65));
  for (let i = 0; i < 3; i++) {
    await send("touchStart", { x: 325, y: 340 });
    for (const x of [260, 200, 130, 65]) await send("touchMove", { x, y: 340 });
    await send("touchEnd");
  }
  await page.waitForFunction(() => {
    const d = document.querySelector('[data-front="P002-Core-Play"] .pv-drawing');
    return d.scrollLeft > 400 && d.scrollLeft + d.clientWidth >= d.scrollWidth - 1;
  });
  await capture("touch-wide");
  const offset = await pan.evaluate(d => d.scrollLeft);
  const top = await page.evaluate(() => scrollY);
  await send("touchStart", { x: 190, y: 620 });
  for (const y of [530, 450, 340, 210]) await send("touchMove", { x: 190, y });
  await page.waitForFunction(start => scrollY > start + 150, top);
  await send("touchCancel");
  // Finish the long vertical trip without changing any horizontal position.
  await narrow.evaluate(e => window.scrollBy(0, e.getBoundingClientRect().top - 65));
  await capture("touch-narrow");
  assert.equal(await pan.evaluate(d => d.scrollLeft), offset);
  assert.equal(await pv.locator(".pv-stage").evaluate(s => s.scrollLeft), 0);
  const box = await narrow.locator("img").boundingBox();
  assert(box.x >= 0 && box.x < 60 && box.y < 844 && box.y + box.height > 0);
  assert.equal(await narrow.locator(".pv-drawing").evaluate(d => d.scrollLeft), 0);
  console.log("Wide pan", offset, "narrow image", box);
  await session.detach();

  for (const zoom of ["", "&zoom=2"]) {
    await page.goto(url + "?q=P001&size=8" + zoom);
    const button = figures.first().locator("button");
    await button.waitFor();
    await ready();
    await button.evaluate(b => window.scrollBy(0, b.getBoundingClientRect().top - 65));
    const list = await button.boundingBox();
    assert.equal(list.width, 404);
    const viewport = figures.first().locator(".pv-drawing");
    await viewport.evaluate(d => { d.scrollLeft = 80; });
    await capture("max-list");
    await button.evaluate(b => b.focus({ preventScroll: true }));
    await page.keyboard.press("Enter");
    await byName("Return to results").first().waitFor();
    await ready();
    const focused = await button.boundingBox();
    assert(focused.width > list.width && focused.height > list.height);
    await capture("max-focus");
    await byName("Return to results").first().tap();
    await byName("Enlarge P001-Core-Compact").waitFor();
    await page.waitForFunction(y => Math.abs(document.querySelector("[data-front] button").getBoundingClientRect().top - y) < 1, list.y);
    assert.equal((await button.boundingBox()).width, list.width);
    assert.equal(await viewport.evaluate(d => d.scrollLeft), 80);
    console.log("List, focus, return", zoom || "default", list.width, focused.width, list.width);
    assert.equal(await pv.locator('input[type="range"]').inputValue(), "8");
  }
}

async function artworkRecovery() {
  const failed = "P001-Core-Compact";
  const image = "**/" + failed + "-visual_evidence.svg";
  const first = figures.first();
  for (const method of ["keyboard", "touch"]) {
    const pending = Promise.withResolvers();
    await page.route(image, async r => {
      await pending.promise;
      await r.fulfill({ status: 503, body: "" });
    }, { times: 1 });
    await page.goto(url + "?q=P001", { waitUntil: "domcontentloaded" });
    await byName("Loading artwork for " + failed).waitFor();
    assert.equal(await first.locator("svg:visible").count(), 0);
    const height = (await first.boundingBox()).height;
    pending.resolve();
    const retry = byName("Retry artwork for " + failed);
    await retry.waitFor();
    assert.equal((await first.boundingBox()).height, height);
    assert.equal(await first.locator("[data-part]:visible").count(), 0);
    assert.equal(await first.locator("img:visible").count(), 0);
    await pv.locator('input[name="jack"]').uncheck();
    assert.equal(await first.locator("svg:visible").count(), 0);
    await retry.scrollIntoViewIfNeeded();
    if (captures) await page.screenshot({ path: captures + "/unavailable.png" });
    if (method === "keyboard") await retry.press("Enter");
    else await retry.tap();
    await byName("Enlarge " + failed).waitFor();
    await ready();
    assert.equal(await first.locator("[data-layer=jack] [data-part]:visible").count(), 0);
    assert(await first.locator("[data-layer=slider] [data-part]:visible").count() > 0);
    await byName("Show all").click();
    assert.equal(await first.locator("[data-part]:visible").count(), 13);
    await first.evaluate(e => window.scrollBy(0, e.getBoundingClientRect().top - 65));
    await capture("recovered");
  }
}

async function clippedRetry() {
  await page.setViewportSize({ width: 390, height: 844 });
  for (const colorScheme of ["light", "dark"]) {
    await page.emulateMedia({ colorScheme });
    for (const [id, query] of [
      ["P002-Core-Play", "?q=P002&layouts=Play&size=8"],
      ["P130-Core-Compact", "?front=P130-Core-Compact&zoom=14"],
    ]) {
      await page.route("**/" + id + "-visual_evidence.svg", r => r.fulfill({ status: 503 }), { times: 1 });
      await page.goto(url + query);
      const retry = byName("Retry artwork for " + id);
      await retry.waitFor();
      const drawing = figures.first().locator(".pv-drawing");
      const bounds = await retry.boundingBox();
      let hit;
      for (const fraction of [0, .5, 1]) {
        await drawing.evaluate((d, fraction) => {
          window.scrollBy(0, d.getBoundingClientRect().top - 80 + fraction * (d.clientHeight - 740));
          d.scrollLeft = fraction * (d.scrollWidth - d.clientWidth);
        }, fraction);
        await settle();
        if (captures) await page.screenshot({ path: captures + "/" + id + "-" + colorScheme + "-" + fraction + ".png" });
        hit = await retry.evaluate(b => {
          const d = b.parentElement.getBoundingClientRect();
          const range = document.createRange();
          const walker = document.createTreeWalker(b, NodeFilter.SHOW_TEXT);
          while (walker.nextNode()) {
            if (!walker.currentNode.textContent.includes("Retry")) continue;
            if (!walker.currentNode.parentElement.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return null;
            range.selectNodeContents(walker.currentNode);
            const lines = [...range.getClientRects()];
            if (!lines.length || lines.some(r => r.left < d.left || r.right > d.right || r.top < 0 ||
              r.bottom > innerHeight || !b.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2)))) return null;
            const r = lines.at(-1);
            return [r.x + r.width / 2, r.y + r.height / 2];
          }
        });
        assert(hit, id + " retry text clipped at pan " + fraction);
      }
      const x = await drawing.evaluate(d => d.scrollLeft);
      assert(x > 0);
      await page.touchscreen.tap(...hit);
      await figures.first().locator('[data-art="ready"]').waitFor();
      const restored = await figures.first().locator("button").boundingBox();
      assert.equal(restored.width, bounds.width);
      assert.equal(restored.height, bounds.height);
      assert.equal(await drawing.evaluate(d => d.scrollLeft), x);
    }
  }
}

async function exactLinkFocus() {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(url + "?layouts=Play&size=8");
  await figures.nth(19).evaluate(f => f.scrollIntoView());
  await figures.nth(39).waitFor();
  const target = figures.nth(15);
  assert.equal(await target.getAttribute("data-front"), "P016-Core-Play");
  await target.evaluate(f => f.scrollIntoView({ block: "end" }));
  await ready();
  await target.locator("button").focus();
  await page.keyboard.press("Tab");
  const links = target.locator("a");
  const pans = () => figures.evaluateAll(fs => [1, 15].map(i => fs[i].firstElementChild.scrollLeft));
  await figures.evaluateAll(fs => {
    fs[1].firstElementChild.scrollLeft = 110;
    fs[15].firstElementChild.scrollLeft = 60;
  });
  const expected = await pans();
  assert.deepEqual(expected, [110, 60]);
  const y = (await links.first().boundingBox()).y;
  async function check(index) {
    await links.nth(index).waitFor();
    await settle();
    assert.equal(await figures.count(), 40);
    assert.equal(await links.nth(index).evaluate(a => a === document.activeElement), true, "Restore " + index);
    assert.deepEqual(await pans(), expected);
    assert(Math.abs((await links.first().boundingBox()).y - y) < 1);
  }
  await check(0);
  await page.keyboard.press("Enter");
  await page.waitForURL(/p016\//);
  await page.goBack();
  await check(0);
  await page.reload();
  await check(0);
  await page.keyboard.press("Tab");
  await check(1);
  await page.reload();
  await check(1);
}

// A view transition can cover a link or replace the whole viewer between polls.
// Re-query the expected card each time without a locator action that might scroll.
function exposedLink({ id, index }) {
  const card = document.querySelector(`.pv-fronts [data-front="${CSS.escape(id)}"]`);
  const a = card?.querySelectorAll(".pv-links a")[index];
  if (!a?.isConnected || a.dataset.control !== (index ? "download" : "details") ||
      !a.checkVisibility({ visibilityProperty: true, opacityProperty: true })) return false;
  const r = a.getBoundingClientRect();
  return r.width > 0 && r.height > 0 &&
    document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2) === a;
}

async function linkProbeControls() {
  // Synthetic controls on the initial blank page, before any site navigation.
  await page.setContent(`<div class="pv-fronts"><div data-front="fixture"><span class="pv-links">
    <a data-control="details" href="#details">Details</a>
    <a data-control="download" href="#download">Bare SVG</a>
  </span></div></div>`);
  const probe = (id = "fixture", index = 0) => page.evaluate(exposedLink, { id, index });
  assert.equal(await probe("other"), false);
  assert.equal(await probe(), true);
  assert.equal(await probe("fixture", 1), true);
  const link = page.locator(".pv-links a").first();
  await link.evaluate(a => a.dataset.control = "download");
  assert.equal(await probe(), false);
  await link.evaluate(a => a.dataset.control = "details");
  for (const style of ["visibility:hidden", "opacity:0", "display:block;width:0;height:0"]) {
    await link.evaluate((a, style) => a.style.cssText = style, style);
    assert.equal(await probe(), false, style);
  }
  await link.evaluate(a => {
    a.removeAttribute("style");
    document.body.insertAdjacentHTML("beforeend", '<div id="cover" style="position:fixed;inset:0"></div>');
  });
  assert.equal(await probe(), false, "covered");
  await page.locator("#cover").evaluate(cover => cover.remove());
  assert.equal(await probe(), true, "uncovered");
  await link.evaluate(a => a.parentElement.remove());
  assert.equal(await probe(), false, "unmounted");
}

async function enlargedLinkFocus() {
  await page.setViewportSize({ width: 390, height: 844 });
  for (const colorScheme of ["light", "dark"]) {
    await page.emulateMedia({ colorScheme });
    for (const [study, zoom, start] of [["P130", 14, 7], ["P016", 10, 1]]) {
      const id = study + "-Core-Play";
      await page.goto(url + "?layouts=Play&size=8&page=" + start + "&zoom=" + zoom);
      const card = pv.locator(`[data-front="${id}"]`);
      const drawing = card.locator(".pv-drawing");
      const links = card.locator("a");
      await card.waitFor();
      await settle();
      await card.evaluate(f => f.scrollIntoView({ block: "center" }));
      await byName("Enlarge " + id).waitFor();
      await card.locator("button").focus();
      await drawing.evaluate(d => d.scrollLeft = 55);
      const listTop = (await drawing.boundingBox()).y;
      const extent = await figures.count();
      await page.keyboard.press("Enter");
      await card.locator("button:focus").waitFor();
      await ready();
      assert.equal(await figures.count(), 1);
      const pan = await drawing.evaluate(d => d.scrollLeft = d.scrollWidth - d.clientWidth);
      assert(pan > 55);
      await page.keyboard.press("Tab");
      await settle();
      const top = (await drawing.boundingBox()).y;
      assert(top < 0);
      async function check(index, step) {
        await links.nth(index).waitFor();
        await ready();
        await page.waitForFunction(exposedLink, { id, index });
        const actual = await drawing.evaluate((d, index) => ({
          focused: d.parentElement.querySelectorAll(".pv-links a")[index] === document.activeElement,
          control: document.activeElement.dataset.control, pan: d.scrollLeft, top: d.getBoundingClientRect().top,
        }), index);
        console.log(study, colorScheme, step, { pan, top }, actual);
        if (captures) await page.screenshot({ path: captures + "/" + study + "-" + colorScheme + "-" + step + ".png" });
        assert.equal(actual.focused, true);
        assert.equal(actual.control, index ? "download" : "details");
        assert.equal(actual.pan, pan);
        assert(Math.abs(actual.top - top) < 1);
      }
      const viewerURL = page.url();
      await check(0, "before");
      await page.keyboard.press("Enter");
      await page.waitForURL(u => u.pathname.endsWith("/" + study.toLowerCase() + "/"));
      // The router commits the URL before replacing the outgoing viewer.
      await page.locator(`.pt-tools [data-pick="${id}"]`).waitFor();
      assert.equal(await card.count(), 0);
      if ((study === "P130" && colorScheme === "light") || (study === "P016" && colorScheme === "dark")) {
        // Hold the real returning projection across the empty interval from #287.
        const release = Promise.withResolvers();
        await page.route("**/fronts.json", async route => {
          await release.promise;
          await route.fallback();
        }, { times: 1 });
        try {
          await Promise.all([page.waitForRequest("**/fronts.json"), page.goBack()]);
          await pv.getByText("Loading layouts…", { exact: true }).waitFor();
          assert.equal(await figures.count(), 0);
          assert.equal(await page.evaluate(exposedLink, { id, index: 0 }), false);
          console.log(study, colorScheme, "Back waiting for layouts, no mounted link");
        } finally {
          release.resolve();
        }
      } else {
        await page.goBack();
      }
      assert.equal(page.url(), viewerURL);
      await check(0, "back");
      await page.reload();
      await check(0, "details-reload");
      await page.keyboard.press("Tab");
      await check(1, "bare");
      await page.reload();
      await check(1, "bare-reload");
      await byName("Return to results").first().click();
      await byName("Enlarge " + id).waitFor();
      await settle();
      assert.equal(await figures.count(), extent);
      assert.equal(await card.locator("button:focus").count(), 1);
      assert.equal(await drawing.evaluate(d => d.scrollLeft), 55);
      assert(Math.abs((await drawing.boundingBox()).y - listTop) < 1);
    }
  }
}

async function resetAfterGrowth() {
  // Capture a real intersection so we can replay an old notification after Reset.
  await page.addInitScript(() => {
    const Observer = window.IntersectionObserver;
    if (!Observer) return;
    window.IntersectionObserver = class extends Observer {
      constructor(callback, options) {
        super(options?.rootMargin !== "600px" ? callback : (entries, observer) => {
          window.endObserved = true;
          if (entries.some(entry => entry.isIntersecting)) {
            window.lateEnd ??= () => callback(entries, observer);
            if (window.delayEnd) return;
          }
          callback(entries, observer);
        }, options);
      }
    };
  });
  for (const delayed of [false, true]) {
    await page.goto(url + "?versions=All&layouts=Both");
    await figures.first().waitFor();
    await page.waitForFunction(() => window.endObserved);
    await settle();
    await page.evaluate(value => { window.delayEnd = value; }, delayed);
    await page.keyboard.press("End");
    await page.waitForFunction(() => !!window.lateEnd);
    if (delayed) {
      await settle();
      assert.equal(await figures.count(), 20);
      await page.evaluate(() => { window.delayEnd = false; window.lateEnd(); });
    }
    // End follows the growing document. Return to the real tools in the same
    // frame as card 40, before a round trip can leave us several batches behind.
    await page.waitForFunction(() => {
      if (!document.querySelectorAll(".pv [data-front]")[39]) return false;
      document.querySelector(".pv .pv-tools").scrollIntoView({ block: "center", behavior: "instant" });
      return true;
    });
    await figures.nth(39).waitFor();
    assert.equal(await figures.nth(39).getAttribute("data-front"), cards[39].id);
    const reset = byName("Reset");
    await reset.click({ trial: true });
    const extent = await figures.count();
    assert(extent >= 40);
    await settle();
    assert.equal(await figures.count(), extent);
    assert(await reset.evaluate(b => {
      const r = b.getBoundingClientRect();
      return b.isConnected && document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2) === b;
    }));
    await reset.click();
    await page.evaluate(() => window.lateEnd());
    await settle();
    assert.equal(await figures.count(), 20);
    assert.deepEqual(await figures.evaluateAll(fs => fs.map(f => f.dataset.front)), defaults.slice(0, 20).map(c => c.id));
    assert.equal(page.url(), url);
    console.log("End, Reset and stale intersection", { delayed, extent });
  }
}

async function edgeCases() {
  function changedFirst(change) {
    const row = structuredClone(rows[0]);
    change(row);
    return [row, ...rows.slice(1)];
  }
  for (const bad of [rows, { ...wire, v: 3 }, { ...wire, positions: [] }, { ...wire, profiles: wire.profiles.slice(0, 1) }, ...[
    rows.slice(1), [...rows.slice(1), rows[1]],
    [{ ...rows[0], layouts: [rows[0].layouts[0], rows[0].layouts[0]] }, ...rows.slice(1)],
    [{ ...rows[0], controls: {} }, ...rows.slice(1)],
    rows.toReversed(),
    changedFirst(r => r.layouts.reverse()),
    changedFirst(r => r.layouts[0].points[0][1] = -150),
    changedFirst(r => r.layouts[0].points[0][2] = r.layouts[0].h),
    changedFirst(r => r.controls[r.layouts[0].points[0][0]][0][1] = -5),
    changedFirst(r => r.layouts[0].screws[0][0] = r.layouts[0].w),
    changedFirst(r => r.layouts[0].points[0][3] = 45),
    changedFirst(r => r.layouts[0].w *= 2)].map(pack)]) {
    await page.route("**/fronts.json", route => route.fulfill({ json: bad }), { times: 1 });
    await page.goto(url);
    await byName("Retry").waitFor();
    assert.equal(await figures.count(), 0);
  }
  await byName("Retry").click();
  await figures.first().waitFor();
  await page.setViewportSize({ width: 800, height: 400 });
  await page.goto(url + "?front=unknown&page=1e300");
  await figures.first().waitFor();
  await byName("Load more").evaluate(b => b.focus({ preventScroll: true }));
  await page.keyboard.press("Enter");
  assert.equal(await figures.count(), 40);
  await byName("Reset").click();
  await figures.first().waitFor();
  assert.equal(await figures.count(), 20);
  await pv.locator('input[type="range"]').focus();
  await page.keyboard.press("Tab");
  assert(await figures.first().locator("button:focus").count());
  await ready();
  await page.keyboard.press("Enter");
  await byName("Return to results").first().waitFor();
  requests.length = 0;
  await page.goto(url + "?front=P130-Core-Compact");
  await byName("Return to results").last().waitFor();
  await ready();
  await page.keyboard.press("Enter");
  await byName("Enlarge P130-Core-Compact").waitFor();
  assert(await pv.locator('[data-front="P130-Core-Compact"] button:focus').count());
  assert(requests.length < 21);
  await pv.locator('[data-front="P130-Core-Compact"] a').first().click();
  await page.waitForURL(/p130\//);
  await page.goBack();
  await figures.last().waitFor();
  assert.equal(await pv.count(), 1);
  const tail = Math.floor((studies - 1) / 20) * 20;
  await page.goto(url + "?page=99999");
  await figures.nth(tail).locator("button:focus").waitFor();
  await ready();
  const spot = figures.nth(tail).locator("button");
  const y = (await spot.boundingBox()).y;
  await page.keyboard.press("Enter");
  await byName("Return to results").first().waitFor();
  await page.goBack();
  await spot.evaluate(b => b.getBoundingClientRect());
  await ready();
  assert(Math.abs((await spot.boundingBox()).y - y) < 1);
  assert(await figures.nth(tail).locator("button:focus").count());
  await page.goForward();
  await byName("Return to results").first().waitFor();
  await page.goBack();
  await spot.waitFor();
  await ready();
  await page.reload();
  await spot.waitFor();
  await ready();
  assert(Math.abs((await spot.boundingBox()).y - y) < 1);
  await page.evaluate(() => window.dispatchEvent(new PageTransitionEvent("pageshow", { persisted: true })));
  await ready();
  assert.equal(await figures.count(), studies);
  await byName("Reset").click();
  assert.equal(await figures.count(), 20);
  assert.equal(new URL(page.url()).search, "");

  const pending = Promise.withResolvers();
  await page.route("**/P001-Core-Compact-visual_evidence.svg", async route => {
    await pending.promise;
    await route.fulfill({ status: 503 });
  }, { times: 1 });
  await page.goto(url, { waitUntil: "domcontentloaded" });
  await figures.first().evaluate(e => e.scrollIntoView());
  await byName("Loading artwork for P001-Core-Compact").waitFor();
  for (const value of ["P06", "P1", "P002"]) await search.fill(value);
  pending.resolve();
  await ready();
  assert.equal(await figures.count(), 1);
  assert.equal(await pv.locator('[data-art="failed"]').count(), 0);

  await resetAfterGrowth();

  // Last scenario uses a fresh document without IntersectionObserver.
  await page.addInitScript(() => { window.IntersectionObserver = undefined; });
  await page.goto(url);
  await figures.first().waitFor();
  await page.evaluate(() => scrollTo(0, 1e6));
  await figures.nth(39).waitFor();
  await page.evaluate(() => scrollTo(0, 0));
  await page.setViewportSize({ width: 1440, height: 2700 });
  await page.evaluate(() => scrollTo(0, 1e6));
  await figures.nth(59).waitFor();
  await page.evaluate(() => scrollTo(0, 0));
  await ready();
  await byName("Enlarge P001-Core-Compact").waitFor();
  const extent = await figures.count();
  assert(extent >= 60);
  await byName("Bare panels").click();
  assert.equal(await figures.count(), extent);
  await pv.locator('input[type="range"]').press("ArrowRight");
  assert.equal(await figures.count(), extent);
}

try {
  await linkProbeControls();
  await deepLinkReturn("P130-Core-Compact", defaults, "");
  await page.goto(url + "?front=P260-B-Play");
  await byName("Return to results").first().waitFor();
  await page.reload();
  await figures.locator("button:focus").waitFor();
  assert.equal(await figures.first().getAttribute("data-front"), "P260-B-Play");
  await page.keyboard.press("Enter");
  await byName("Enlarge P260-B-Play").waitFor();
  assert.equal(await figures.count(), studies);
  await page.goBack();
  await byName("Return to results").first().waitFor();
  await page.goForward();
  await byName("Enlarge P260-B-Play").waitFor();
  await deepLinkReturn("P260-Core-Compact", defaults, "");
  await deepLinkReturn("P260-B-Play", cards, "versions=All&layouts=Both&");
  await deepLinkReturn("P170-Core-Compact", defaults, "");
  await deepLinkReturn("P170-B-Play", cards, "versions=All&layouts=Both&");
  await mobileDrawing();
  await artworkRecovery();
  await clippedRetry();
  await exactLinkFocus();
  await enlargedLinkFocus();
  for (const colorScheme of ["light", "dark"]) for (const width of [390, 800, 801, 1440]) {
    await page.setViewportSize({ width, height: width === 390 ? 844 : 900 });
    await page.emulateMedia({ colorScheme });
    const prefix = width + "-" + colorScheme;
    if (process.env.FRONT_BASELINE) {
      directory = resolve(process.env.FRONT_BASELINE);
      await page.goto(origin + "/docs/panels/");
      const before = await capture(prefix + "-before");
      const expected = await compareStates(prefix, "main");
      directory = dist;
      assert.deepEqual(await compareStates(prefix, "candidate"), expected);
      console.log(prefix, "matched main", JSON.stringify(expected));
      await page.goto(origin + "/docs/panels/");
      assert.deepEqual(await capture(prefix + "-unchanged"), before);
    }
    await page.goto(origin + "/docs/panels/");
    assert.equal(await pv.locator("figure").count(), 20);
    const styles = await capture(prefix + "-reference");
    assert.equal(await pv.locator(".pv-panels").first().evaluate(e => {
      const rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
      return getComputedStyle(e).gap === `${1.5 * rem}px ${.875 * rem}px`;
    }), true);
    requests.length = 0;
    await page.goto(url);
    await figures.first().waitFor();
    assert.equal(await status.textContent(), label(studies));
    assert.deepEqual(await capture(prefix + "-viewer"), styles);
    console.log(prefix, "initial SVGs", requests.length - 1, "mounted", await pv.locator(".pv-hardware").count());
    assert(requests.length > 1 && requests.length <= 21);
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
  for (const [version, count] of [["A",studies], ["B",studies], ["All",rows.length]]) {
    await menus.nth(0).selectOption(version);
    assert.equal(await status.textContent(), label(count));
  }
  for (const layout of ["Compact", "Play", "Both"]) {
    await menus.nth(1).selectOption(layout);
    assert.equal(await status.textContent(), label(layout === "Both" ? cards.length : rows.length));
  }
  for (const family of new Set(rows.map(row => row.family))) {
    await menus.nth(2).selectOption(family);
    const n = cards.filter(c => c.row.family === family).length;
    assert.equal(await status.textContent(), label(n));
  }
  // Chromium can reuse decoded images from the family sweeps without
  // requesting them again. Start the request audit in an empty document.
  await page.goto(url + "?q=no-match");
  await status.filter({ hasText: "No layouts" }).waitFor();
  assert.equal(await figures.count(), 0);
  requests.length = 0;
  const start = performance.now();
  await byName(`All ${cards.length} layouts`).click();
  const counts = {};
  const groups = { in: "jack", out: "jack", knob: "knob", slider: "slider", toggle: "switch", lamp: "lamp" };
  async function traverse(collection) {
    const initial = await page.evaluate(() => history.length);
    let middle = false, loaded = 0;
    for (let offset = 0; offset < collection.length;) {
      const delta = Math.round((await figures.nth(offset).boundingBox()).y - 90);
      if (delta) {
        await page.mouse.wheel(0, delta);
        await settle();
      }
      // Appending a new flex row can expose more slots after the image decode
      // snapshot. Check readiness and read the same visible set in one frame.
      const snapshot = await page.waitForFunction(offset => {
        const batch = [...document.querySelectorAll(".pv [data-front]")].slice(offset)
          .filter(f => f.getBoundingClientRect().top < innerHeight - 50);
        if (!batch.length || !batch.every(f => f.getBoundingClientRect().bottom > 0 &&
          f.querySelector('[data-art="ready"] img')?.naturalWidth && f.querySelector(".pv-hardware"))) return false;
        return batch.map(f => {
          const img = f.querySelector("img"), svg = f.querySelector("svg");
          const a = img.getBoundingClientRect(), b = svg.getBoundingClientRect();
          return { id: f.dataset.front, image: img.getAttribute("src"), width: a.width, height: a.height,
            aligned: a.x === b.x && a.y === b.y && a.width === b.width && a.height === b.height,
            links: [...f.querySelectorAll("a")].map(a => a.getAttribute("href")),
            screws: [...svg.querySelectorAll('[data-layer="screw"] > g')].map(g => g.getAttribute("transform")),
            parts: [...svg.querySelectorAll("[data-part]")].map(g =>
              [g.dataset.part, g.parentElement.dataset.layer, g.getAttribute("transform")]).sort() };
        });
      }, offset);
      const found = await snapshot.jsonValue();
      await snapshot.dispose();
      assert(found.length > 0);
      const extent = await figures.count();
      if (extent !== loaded) {
        assert.equal(extent, Math.min(loaded + 20, collection.length));
        loaded = extent;
      }
      const mounted = await pv.locator(".pv-hardware").count();
      assert(mounted <= 61);
      if (!offset || (!middle && offset >= collection.length / 2) || offset + found.length === collection.length) {
        console.log({ total: collection.length, offset, mounted, requests: requests.length });
        middle = offset > 0;
      }
      for (const [i, item] of found.entries()) {
        const { id, w, h, row, layout, points, screws } = collection[offset + i];
        assert.equal(item.id, id);
        assert(item.aligned && Math.abs(item.width - w * 3.1) < .02 && Math.abs(item.height - h * 3.1) < .02);
        assert.equal(item.image, "/prototype-data/" + id + "-visual_evidence.svg");
        assert.deepEqual(item.links, ["/docs/prototype/" + id.slice(0,4).toLowerCase() + "/?variant=" +
          row.key.slice(5) + "&layout=" + layout, item.image]);
        assert.deepEqual(item.screws, screws.map(([x,y]) => `translate(${x} ${y})`));
        assert.deepEqual(item.parts, points.map(([ref,x,y,r]) => {
          const group = groups[row.controls[ref][0][0]];
          if (collection === cards) counts[group] = (counts[group] || 0) + 1;
          return [ref, group, `translate(${x} ${y})` + (r ? ` rotate(${r})` : "")];
        }).sort());
      }
      offset += found.length;
    }
    assert.deepEqual(await figures.evaluateAll(fs => fs.map(f => f.dataset.front)), collection.map(c => c.id));
    assert.equal(await page.evaluate(() => history.length), initial);
    assert.match(await status.textContent(), /End of results/);
    assert.equal(await byName("Load more").count(), 0);
    assert.equal(await figures.first().locator("img").count(), 0);
    if (collection === cards) {
      const art = new Set(requests.filter(path => path.endsWith(".svg")));
      console.log("All/Both unique artwork requests", art.size);
      assert.equal(art.size, collection.length);
      for (const card of collection) assert(art.has("/prototype-data/" + card.id + "-visual_evidence.svg"), card.id);
      const last = figures.last();
      await last.locator("button").focus();
      const y = (await last.boundingBox()).y;
      await page.keyboard.press("Enter");
      await byName("Return to results").last().waitFor();
      await ready();
      assert.equal(new URL(page.url()).searchParams.get("front"), "P260-B-Play");
      await figures.locator("a").first().click();
      await page.waitForURL(/p260\/\?variant=B&layout=Play/);
      await page.goBack();
      await figures.locator('a[data-control="details"]:focus').waitFor();
      await byName("Return to results").first().click();
      await byName("Enlarge P260-B-Play").waitFor();
      await ready();
      assert.equal(await figures.count(), collection.length);
      assert.equal(await last.locator("button:focus").count(), 1);
      assert(Math.abs((await last.boundingBox()).y - y) < 1);
    }
    await page.evaluate(() => scrollTo(0, 0));
    await ready();
    await byName("Enlarge " + collection[0].id).waitFor();
  }
  await traverse(cards);
  requests.length = 0;
  await byName("Reset").click();
  await traverse(defaults);
  await byName(`All ${cards.length} layouts`).click();
  await menus.nth(2).selectOption("sound-memory");
  const memory = cards.filter(card => card.row.family === "sound-memory");
  assert.equal(memory.length, 30);
  assert.equal(await figures.count(), 20);
  await traverse(memory);
  await byName(`All ${cards.length} layouts`).click();
  console.log(browser.version(), cards.length, "fronts", counts, Math.round(performance.now() - start), "ms");
  console.log("resources", await page.evaluate(() => ({
    nodes: document.querySelectorAll("*").length, heap: performance.memory?.usedJSHeapSize,
  })));
  for (const id of ["P001", "P061", "P106", "P130", ...Array.from({ length: 10 }, (_, i) => "P" + (131 + i)),
    "P141", "P146", "P151", "P156", "P161", "P166", "P170", "P171", "P200", "P201", "P230", "P231", "P260"]) {
    await search.fill(id);
    assert.equal(await figures.count(), 6);
    await page.locator(".pv-stage").evaluate(s => s.scrollIntoView({block:"start"}));
    await capture(id);
  }
  await search.fill("no such study");
  assert.match(await status.textContent(), /No layouts/);
  await byName("Reset").click();
  assert.equal(await status.textContent(), label(studies));
  // Start the navigation scenario on a fresh document. The exhaustive filter
  // and scroll traversal above can fill Chromium's session history.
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
  await ready();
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
  await edgeCases();
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}
