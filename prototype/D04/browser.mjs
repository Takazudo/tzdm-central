// Run against the local panel-tools review server with a fresh private capture directory.
import assert from "node:assert/strict";
import { mkdir, readFile } from "node:fs/promises";
import { chromium } from "playwright";

const [output, port = "3199"] = process.argv.slice(2);
assert(output && /^\d+$/.test(port));
await mkdir(output);
const rows = JSON.parse(await readFile(new URL("./records.json", import.meta.url)));
const origin = "http://127.0.0.1:" + port;
const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || "/usr/bin/chromium" });

async function review(width, height, colorScheme) {
  const page = await browser.newPage({ viewport: {width, height}, colorScheme });
  const errors = [];
  page.on("pageerror", err => errors.push(err.message));
  const prefix = output + "/" + width + "-" + colorScheme + "-";
  const key = page.locator("#instrument");
  const mode = page.locator("#view");
  const stage = page.locator("#panels");
  await page.goto(origin + "/compare/#key=P019-B&view=plugged");
  await page.reload();
  assert.equal(await key.inputValue(), "P019-B");
  assert.equal(await mode.inputValue(), "plugged");
  await page.keyboard.press("Tab");
  assert.equal(await page.locator("a:focus-visible").count(), 1);
  const colors = await page.evaluate(() => {
    const css = getComputedStyle(document.body);
    return [css.backgroundColor, css.color, ...["fg","bg","accent","muted"].map(t => css.getPropertyValue("--zd-"+t))];
  });
  assert(colors.every(Boolean));
  for (const row of rows) {
    await key.selectOption(row.key);
    for (const view of ["visual_evidence", "cut", "plugged", "print"]) {
      await mode.selectOption(view);
      await page.waitForFunction(([key, view]) =>
        document.querySelector(".candidate img").src.endsWith(key + "-Compact-" + view + ".svg"), [row.key, view]);
      const dimensions = await page.evaluate(async () => {
        const images = [...document.querySelectorAll("figure img")];
        await Promise.all(images.map(img => img.decode()));
        return images.map(img => [img.getBoundingClientRect().width, img.getBoundingClientRect().height]);
      });
      assert.equal(dimensions.length, 17);
      for (const [i, [w,h]] of dimensions.entries()) {
        assert.equal(h, view === "print" && i < 2 ? 600 : 514);
        if (i < 2 && view !== "print") assert(Math.abs(w - 4*row.layouts[i].width_mm) < .1);
      }
      assert.equal(await page.locator("#cables").isVisible(), false);
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      assert(await stage.evaluate(el => el.scrollWidth > el.clientWidth));
      const path = prefix + row.key + "-" + view;
      if ((width === 1440 && colorScheme === "light") || row.key === "P019-B")
        await page.screenshot({path: path + ".png"});
      if (view === "print") {
        const measurements = await page.evaluate(async () => Promise.all(
          [...document.querySelectorAll(".candidate img")].map(async img => {
            const text = await (await fetch(img.src)).text();
            const sheet = new DOMParser().parseFromString(text, "image/svg+xml").documentElement;
            document.body.append(sheet);
            const h = sheet.querySelector("#metal").getBoundingClientRect().height;
            const w = sheet.querySelector("#reference").getBoundingClientRect().width;
            sheet.remove();
            return [h,w];
          })));
        for (const [h,w] of measurements) {
          assert(Math.abs(h - 128.5*96/25.4) < .1);
          assert(Math.abs(w - 50*96/25.4) < .1);
        }
      }
      await stage.focus();
      await page.keyboard.press("End");
      await stage.evaluate(el => el.scrollLeft = el.scrollWidth);
      assert(await stage.evaluate(el => el.scrollLeft > 0));
    }
  }
  await page.emulateMedia({media:"print"});
  assert(!await page.locator(".reference").first().isVisible());
  for (const img of await page.locator(".candidate img").all())
    assert(Math.abs((await img.boundingBox()).height - 150*96/25.4) < .1);
  await page.emulateMedia({media:"screen"});
  for (const route of ["panels", "project"]) {
    await page.locator('a[href="/docs/'+route+'/"]').click();
    await page.waitForURL(origin+"/docs/"+route+"/");
    await page.locator("h1").first().waitFor();
    await page.screenshot({path:prefix+route+".png"});
    await page.goBack();
    await stage.waitFor();
    assert.equal(await key.inputValue(), "P020-B");
  }
  assert.deepEqual(errors, []);
  console.log(browser.version(), width, height, colorScheme, colors.slice(0,2), rows.length, "pairs PASS");
  await page.close();
}
try {
  for (const theme of ["light","dark"])
    for (const [width,height] of [[1440,900],[390,844]]) await review(width,height,theme);
} finally {
  await browser.close();
}
