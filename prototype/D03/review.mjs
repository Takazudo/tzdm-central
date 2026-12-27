// After review.py --design-dir prototype/D03 and --serve, pass a fresh
// private capture directory outside the repository and the loopback port.
import assert from "node:assert/strict";
import { mkdir, readFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import { chromium } from "playwright";

const [destination, port = "3199"] = process.argv.slice(2);
assert(destination && /^\d+$/.test(port));
await mkdir(destination);
const base = "http://127.0.0.1:" + port;
const designs = JSON.parse(await readFile(new URL("records.json", import.meta.url)));
const views = ["visual_evidence", "cut", "plugged", "print"];
const browser = await chromium.launch({executablePath: process.env.CHROMIUM || "/usr/bin/chromium"});
try {
  for (const {layouts, key} of designs) {
    for (const layout of layouts) {
      for (const view of views) {
        const path = layout[view];
        const local = await readFile(new URL(path, import.meta.url));
        const served = await fetch(base + "/compare/" + key + "-" + path.split("/")[1]);
        assert(served.ok && local.equals(Buffer.from(await served.arrayBuffer())), path);
      }
    }
  }
  console.log(browser.version(), createHash("sha256").update(JSON.stringify(designs)).digest("hex"));
  for (const colorScheme of ["light", "dark"]) {
    for (const [width, height] of [[1440, 900], [390, 844]]) {
      const page = await browser.newPage({ viewport: {width, height}, colorScheme });
      const errors = [];
      page.on("pageerror", e => errors.push(e.message));
      const capture = name => page.screenshot({ path: destination + "/" + width + "-" + colorScheme + "-" + name + ".png" });
      const stage = page.locator("#panels");
      const pick = page.locator("#instrument");
      const mode = page.locator("#view");
      await page.goto(base + "/compare/#key=P013-A&view=plugged");
      await page.reload();
      assert.equal(await pick.inputValue(), "P013-A");
      assert.equal(await mode.inputValue(), "plugged");
      await page.keyboard.press("Tab");
      assert(await page.locator("a:focus-visible").count());
      // Let keyboard motion finish before a view change resets the rail.
      await stage.focus();
      assert(await stage.evaluate(el => el.matches(":focus-visible")));
      await stage.evaluate(el => {
        window.railMoved = new Promise(resolve =>
          el.addEventListener("scrollend", () => resolve(el.scrollLeft), {once: true}));
      });
      await page.keyboard.press("ArrowRight");
      await page.waitForFunction(() => document.querySelector("#panels").scrollLeft > 0);
      assert(await page.evaluate(() => window.railMoved) > 0);
      const colors = await page.evaluate(() => {
        const style = getComputedStyle(document.body);
        return ["--zd-fg", "--zd-bg", "--zd-accent", "--zd-muted"].map(t => style.getPropertyValue(t));
      });
      assert(colors.every(Boolean));
      assert.deepEqual(await pick.locator("option").allTextContents(), designs.map(d => d.key));
      for (const {key, layouts} of designs) {
        await pick.selectOption(key);
        for (const view of views) {
          await mode.selectOption(view);
          await page.waitForFunction(end => document.querySelector(".candidate img").src.endsWith(end),
            key + "-Compact-" + view + ".svg");
          const sizes = await page.locator("figure img").evaluateAll(async images => {
            await Promise.all(images.map(img => img.decode()));
            return images.map(i => [i.getBoundingClientRect().width, i.getBoundingClientRect().height]);
          });
          assert.equal(sizes.length, 17);
          sizes.forEach(([w, h], i) => {
            const paper = view === "print" && i < 2;
            assert.equal(h, paper ? 600 : 514);
            if (i < 2) {
              const mm = layouts[i].width_mm;
              assert(Math.abs(w - 4 * (paper ? Math.max(60, mm + 10) : mm)) < 0.1);
            }
          });
          assert(await page.locator("#cables").isHidden());
          assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
          assert(await stage.evaluate(el => el.scrollWidth > el.clientWidth));
          if (view === "plugged" || width === 1440 && colorScheme === "light") await capture(key + "-" + view);
          await stage.evaluate(el => { el.scrollLeft = el.scrollWidth; });
          assert(await stage.evaluate(el => el.scrollLeft + el.clientWidth >= el.scrollWidth - 1));
          if (view === "print") {
            const witnesses = await page.locator(".candidate img").evaluateAll(imgs => Promise.all(imgs.map(async img => {
              const svg = await (await fetch(img.src)).text();
              const root = new DOMParser().parseFromString(svg, "image/svg+xml").documentElement;
              document.body.append(root);
              const h = root.querySelector("#metal").getBoundingClientRect().height;
              const w = root.querySelector("#reference").getBoundingClientRect().width;
              root.remove();
              return [h, w];
            })));
            for (const [h, w] of witnesses) {
              assert(Math.abs(h - 128.5*96/25.4) < .1 && Math.abs(w - 50*96/25.4) < .1);
            }
          }
        }
      }
      await page.emulateMedia({media: "print"});
      assert(await page.locator(".reference").first().isHidden());
      assert(Math.abs((await page.locator(".candidate img").first().boundingBox()).height - 150*96/25.4) < .1);
      await page.emulateMedia({media: "screen"});
      for (const route of ["panels", "project"]) {
        await page.locator('a[href="/docs/' + route + '/"]').click();
        await page.waitForURL(base + "/docs/" + route + "/");
        await page.locator("h1").first().waitFor();
        await capture(route);
        await page.goBack();
        await stage.waitFor();
        assert.equal(await pick.inputValue(), "P015-B");
      }
      assert.deepEqual(errors, []);
      console.log(width, height, colorScheme, colors.slice(0, 2), "PASS");
      await page.close();
    }
  }
} finally {
  await browser.close();
}
