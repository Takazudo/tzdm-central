// Exercise the built reports. No network or additional server required.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve, sep } from "node:path";
import { chromium } from "playwright";

const directory = resolve("doc/dist");
const origin = "http://prototype.test";
const base = origin + "/docs/prototype/";
const research = origin + "/docs/research/prototype-parts/";
const variants = ["Core", "A", "B"];

async function selection(page) {
  const choice = "P061-B-Play";
  const url = base + "p061/?variant=B&layout=Play";
  const check = async (value) => {
    const summary = await page.locator(".pt-basket strong").innerText();
    assert.equal(summary, value ? "Selected · 1 · 14 HP · 185 fitted" : "Selected · 0 · 0 HP · 0 fitted");
    assert.equal(new URL(page.url()).searchParams.get("set"), value);
  };
  for (const [name, path] of [
    ["P062 · Two-finger Spread", "p062/"],
    ["All proposals", ""],
    ["Compare P061-B with the other versions", "p061/?variant=B&compare=variants&view=plugged"]
  ]) {
    const ready = async (target) => {
      await page.waitForURL(u => {
        u.searchParams.delete("set");
        return u.href === target;
      });
      await page.locator(target === base ? ".pt-study" : target === url ? '.pt-tools [data-pick="P061-B-Play"]'
        : ".pt-report summary").first().waitFor();
    };
    await page.goto(url);
    await page.locator('.pt-tools [data-pick="P061-B-Play"]').click();
    await check(choice);
    await page.locator("p").getByRole("link", { name, exact: true }).click();
    await ready(base + path);
    await check(choice);
    await page.goBack();
    await ready(url);
    await check(choice);
    await page.goForward();
    await ready(base + path);
    await check(choice);
    await page.getByRole("button", { name: "Clear set" }).click();
    await check(null);
    await page.goBack();
    await ready(url);
    await check(null);
    await page.reload();
    await check(null);
  }
  // Fresh links override previous tab state, even when sharing an empty basket.
  await page.goto(base + "?set=P001-Core-Compact");
  assert.match(await page.locator(".pt-basket strong").innerText(), /10 HP · 172 fitted/);
  await page.goto(url + "&set=" + choice);
  await check(choice);
  await page.goto(base + "?set=");
  await check(null);
  const shared = await page.context().newPage();
  await shared.goto(url + "&set=" + choice);
  assert.match(await shared.locator(".pt-basket strong").innerText(), /1 · 14 HP · 185 fitted/);
  await shared.close();
  await check(null);
  console.log("Three plain links, history, clear, reload and explicit shared sets passed");
}

async function settledReport(page) {
  // The heading is already in the HTML before either the index or report arrives.
  await page.locator(".pt-report summary").first().waitFor();
  await page.evaluate(async () => {
    await document.fonts.ready;
    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
  });
}

async function procedures(page, desktop = false) {
  let checked = 0;
  for (const study of ["p021", "p023", "p024", "p111", "p112", "p114"]) {
    const anchor = study.startsWith("p0") ? "#command-deadline" : "#conversion-and-recovery";
    for (const version of variants) {
      if (desktop && !["p021-Core", "p111-A"].includes(study + "-" + version)) continue;
      const url = base + study + "/?variant=" + version + "&layout=Play";
      await page.goto(url);
      await page.locator(".pt-report").getByText("Architecture and behavior", { exact: true }).click();
      const facts = page.locator(".pt-report dl").first();
      assert.doesNotMatch(await facts.innerText(), /(?:engineering|evidence)\.md/);
      await facts.locator("a").click();
      assert.equal(page.url(), url + anchor);
      const heading = page.locator("h2" + anchor);
      await page.waitForFunction(id => {
        const rect = document.getElementById(id)?.getBoundingClientRect();
        return rect && rect.top >= 0 && rect.bottom <= innerHeight;
      }, anchor.slice(1));
      assert.match(await heading.innerText(), /Command deadline|Conversion and recovery/);
      const text = await heading.evaluate(h => h.parentElement.innerText.split(h.innerText).at(-1));
      assert.match(text, anchor === "#command-deadline" ? /140 µs.*10 µs/ : /watchdog[\s\S]*SWD readback/);
      await page.reload();
      await settledReport(page);
      assert.equal(page.url(), url + anchor);
      const position = await heading.evaluate(h => {
        const rect = h.getBoundingClientRect();
        const hit = document.elementFromPoint(rect.left + 10, rect.top + rect.height / 2);
        return { top: rect.top, visible: rect.top >= 0 && rect.bottom <= innerHeight && h.contains(hit),
          focused: document.activeElement === h };
      });
      assert(position.visible && !position.focused, url + " after reload " + JSON.stringify(position));
      checked++;
    }
  }
  assert.equal(checked, desktop ? 2 : 18);
  console.log(page.viewportSize().width, checked, "procedure links and settled reloads passed");
}

async function fragmentHistory(page) {
  const url = base + "p021/?variant=Core&layout=Play";
  await page.goto(url);
  await page.locator(".pt-report").getByText("Architecture and behavior", { exact: true }).click();
  await page.locator(".pt-report dl a").click();
  await page.reload();
  await settledReport(page);
  await page.goBack();
  assert.equal(page.url(), url);
  await page.goForward();
  assert.equal(page.url(), url + "#command-deadline");
  // A later redraw with the same fragment must leave the player at the control.
  const front = page.locator(".pt-tools select").nth(1);
  await front.focus();
  await front.selectOption("Compact");
  await settledReport(page);
  assert(await front.evaluate(e => e === document.activeElement && e.getBoundingClientRect().top >= 0));
  assert.equal(new URL(page.url()).hash, "#command-deadline");
  for (const fragment of ["#plain-guide-and-downloads", "#conversion-and-recovery", "#missing"]) {
    await page.goto(url + fragment);
    await settledReport(page);
    assert.equal(page.url(), url + fragment);
    assert(await page.locator("#command-deadline").evaluate(h => h.getBoundingClientRect().top > innerHeight));
  }
  console.log("Procedure history, control focus and unrelated or absent fragments passed");
}

async function examples(page) {
  await page.goto(research);
  const rows = await page.locator("table tbody tr").evaluateAll(rows => rows.map(row => ({
    url: row.cells[3].querySelector("a").href, mpn: row.cells[0].querySelector("a").textContent
  })));
  const routes = await readFile(resolve(directory, "prototype-data/candidates.csv"), "utf8");
  const count = routes.trimEnd().split(/\r?\n/).length - 1;
  assert.equal(count, 150);
  assert.equal(rows.length, count);
  for (const [code, key, line] of [
    ["C2861168", "P117-Core", "L0106"], ["296-DAC80502DRXTTR-ND", "P069-Core", "L0089"],
    ["CD4046BPWR", "P012-Core", "L0051"]
  ]) {
    const link = page.getByRole("link", { name: code + " in " + key + " · " + line, exact: true });
    const url = await link.evaluate(a => a.href);
    assert.equal(url, base + key.slice(0, 4).toLowerCase() + "/?variant=Core&part=" + line);
    assert(rows.some(row => row.url === url && row.mpn === (code === "CD4046BPWR" ? code : "DAC80502DRXT")));
  }
  const report = page.locator(".pt-report");
  const input = report.locator('input[type="search"]');
  // A named component still has the same meaning across options.
  await page.goto(base + "p011/?variant=B&part=AD734ANZ");
  await input.waitFor();
  await page.locator(".pt-tools select").first().selectOption("Core");
  assert.equal(await input.inputValue(), "AD734ANZ");
  await report.getByText("No matching parts", { exact: true }).waitFor();
  let changes = 0;
  for (const { url, mpn } of rows) {
    const { pathname, searchParams } = new URL(url);
    const study = pathname.split("/").at(-2).toUpperCase();
    const line = searchParams.get("part");
    const original = searchParams.get("variant");
    const alternatives = variants.filter(v => v !== original);
    for (const variant of alternatives) {
      await page.goto(url);
      assert.equal(await input.inputValue(), line);
      const matches = report.locator("details details summary");
      assert.equal(await matches.count(), 1, url);
      assert((await matches.innerText()).includes(" · " + mpn + " · "), url);
      await page.locator(".pt-tools select").first().selectOption(variant);
      assert.equal(await input.inputValue(), "", url);
      const target = study + "-" + variant;
      assert.equal(new URL(page.url()).searchParams.has("part"), false, target);
      assert((await report.locator("h2").innerText()).startsWith(target + " · "));
      const record = JSON.parse(await readFile(resolve(directory, "prototype-data", target + ".json")));
      assert.equal(await matches.count(), record.circuit.population.lines.length, target);
      changes++;
      if (changes % 100 === 0) console.log(changes, "version changes checked");
    }
  }
  assert.equal(changes, rows.length * (variants.length - 1));
  console.log("DAC and PLL references,", rows.length, "candidate examples and", changes, "version changes passed");
}

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || process.env.CHROME });
try {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  page.setDefaultTimeout(10000);
  await page.context().route("**/*", route => {
    const url = new URL(route.request().url());
    if (url.origin !== origin) return route.abort();
    const path = decodeURIComponent(url.pathname);
    const file = resolve(directory, "." + path + (path.endsWith("/") ? "index.html" : ""));
    assert(file.startsWith(directory + sep));
    return route.fulfill({ path: file });
  });
  await selection(page);
  await procedures(page);
  await fragmentHistory(page);
  await page.setViewportSize({ width: 1440, height: 900 });
  await procedures(page, true);
  await page.setViewportSize({ width: 390, height: 844 });
  await examples(page);
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}
