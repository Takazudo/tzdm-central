// Chromium acceptance against a built site. Captures, when requested, stay outside Git.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFile, mkdir } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, resolve, sep } from "node:path";
import { parseArgs } from "node:util";
import { regressions } from "../prototype/site/regressions.mjs";
import { chromium } from "playwright";

const { values: { pilots, dist, regressionsOnly, searchOnly } } = parseArgs({ options: {
  searchOnly: { type: "boolean" }, pilots: { type: "boolean" }, dist: { type: "string" }, regressionsOnly: { type: "boolean" }
} });
if (regressionsOnly) assert(dist, "Supply the built --dist for a focused rerun");
if (pilots && !dist) {
  execFileSync("python3", ["prototype/site/preview.py", "--pilots"], { stdio: "inherit" });
  process.exit(0);
}
const directory = resolve(dist || "doc/dist");
const captures = process.env.PROTOTYPE_CAPTURES;
if (captures) {
  assert(!resolve(captures).startsWith(process.cwd() + sep));
  await mkdir(captures);
}
const index = JSON.parse(await readFile(directory + "/prototype-data/index.json"));
assert.equal(index.versions.length, pilots ? 30 : 780);
const saved = "P001-Core-Compact,P260-B-Play";
const partial = { ...index, versions: index.versions.slice(0, -1) };

const first = index.versions[0];
const changeFirst = fields => ({ ...index, versions: index.versions.with(0, { ...first, ...fields }) });
const nullControl = changeFirst({ delta: { ...first.delta, add: [null] } });
const emptyKey = changeFirst({ burden: { "": first.fitted } });

async function checkSearch() {
  const { searchIndex, readSet, code } = await import("../doc/src/components/prototype/data.ts");
  const decoded = searchIndex(index, !!pilots);
  const stale = { terms: decoded.terms, versions: decoded.versions.slice(0, 510) };
  const value = pilots ? "P001-Core-Compact,P110-B-Play" : saved;
  assert.equal([...readSet(decoded, value).values()].map(code).join(","), value);
  assert.throws(() => searchIndex(index, !pilots));
  for (const bad of [
    partial, { ...index, v: 1 }, { ...index, versions: index.versions.toReversed() },
    { ...index, versions: index.versions.with(-1, index.versions[0]) },
    { ...index, versions: index.versions.with(-1, { ...index.versions.at(-1), parts: [] }) },
    { ...index, versions: index.versions.with(-1, { ...index.versions.at(-1), family: undefined }) },
    { ...index, terms: [] }
  ]) assert.throws(() => searchIndex(bad, !!pilots));
  const reject = fields => assert.throws(() => searchIndex(changeFirst(fields), !!pilots));
  for (const field of ["add", "remove"]) {
    for (const entry of [null, 3, {}, "", "i", "XUNKNOWN", "o A"])
      reject({ delta: { ...first.delta, [field]: [entry] } });
  }
  for (const key of ["", " ", "unknown", "constructor"]) reject({ burden: { [key]: first.fitted } });
  for (const qty of [null, "1", false, -1, 0.5, NaN, Infinity, Number.MAX_SAFE_INTEGER + 1]) {
    reject({ burden: { unresolved: qty } });
    reject({ fitted: qty, burden: { unresolved: qty } });
    reject({ open_lines: qty });
  }
  reject({ burden: {} });
  reject({ burden: { standard: 0, unresolved: first.fitted } });
  reject({ burden: { standard: 1, unresolved: first.fitted } });
  reject({ open_lines: first.fitted + 1 });
  reject({ fitted: 151927, burden: { unresolved: 151927 } });
  for (const layout of ["Compact", "Play"]) {
    for (const field of ["hp", "width_mm", "height_mm"]) {
      for (const n of [null, "10", 0, -1, 10.1, NaN, Infinity, 999])
        reject({ panels: { ...first.panels, [layout]: { ...first.panels[layout], [field]: n } } });
    }
  }
  if (!pilots) {
    assert.throws(() => searchIndex(stale));
    assert.throws(() => searchIndex(decoded));
    assert.throws(() => searchIndex({ ...index, versions: index.versions.slice(0, 510) }));
  }
  console.log("Search format, order, completeness and selection passed", decoded.versions.length);
  return stale;
}
const stale = await checkSearch();
if (searchOnly) process.exit(0);
const refs = JSON.parse(await readFile("doc/src/components/panels.json")).filter(p => p.units === 3);
assert.equal(refs.length, 15);
const mime = { ".html":"text/html", ".js":"text/javascript", ".mjs":"text/javascript", ".css":"text/css",
  ".json":"application/json", ".svg":"image/svg+xml", ".wasm":"application/wasm", ".csv":"text/csv" };
let guideTail;
const server = createServer(async (request, response) => {
  try {
    const path = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    const file = resolve(directory, "." + path + (path.endsWith("/") ? "index.html" : ""));
    assert(file.startsWith(directory + sep));
    const contents = await readFile(file);
    if (pilots && path === "/prototype-data/index.json") response.setHeader("X-Prototype-Pilot", "01,22");
    response.writeHead(200, { "Content-Type": mime[extname(file)] || "application/octet-stream" });
    // Commit the real guide before its links arrive, without a timer or fixture HTML.
    if (guideTail && path === base + "p106/") {
      response.write(contents.subarray(0, 1024));
      await guideTail.promise;
      response.end(contents.subarray(1024));
    } else response.end(contents);
  } catch {
    response.writeHead(404).end();
  }
});
await new Promise(done => server.listen(0, "127.0.0.1", done));
const origin = "http://127.0.0.1:" + server.address().port;
const base = "/docs/prototype/";
const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || "/usr/bin/chromium" });
const revision = execFileSync("git", ["rev-parse", "HEAD"], { encoding: "utf8" }).trim();
console.log(revision, "Chromium", browser.version());
async function inspect(page, name) {
  await page.evaluate(() => document.fonts.ready);
  const facts = await page.evaluate(() => {
    const css = getComputedStyle(document.body);
    const viewer = document.querySelector(".proto-view");
    const surface = viewer && getComputedStyle(viewer);
    return { overflow: document.documentElement.scrollWidth - innerWidth, color: css.color,
      bg: (surface || css).backgroundColor, fg: surface?.color,
      tokens: ["--zd-fg","--zd-bg","--zd-muted","--zd-accent"].map(t => css.getPropertyValue(t)) };
  });
  console.log(name, page.url().slice(origin.length), facts.overflow, facts.color, facts.bg);
  if (facts.fg) {
    assert.equal(facts.fg, facts.color);
    const luminance = rgb => rgb.match(/\d+/g).slice(0,3).reduce((sum,c,i) => {
      const v = Number(c)/255;
      return sum + [0.2126,0.7152,0.0722][i] * (v <= .04045 ? v/12.92 : ((v+.055)/1.055)**2.4);
    }, 0);
    const a = luminance(facts.color), b = luminance(facts.bg);
    assert((Math.max(a,b)+.05)/(Math.min(a,b)+.05) >= 4.5);
  }
  assert(facts.tokens.every(Boolean));
  assert(facts.overflow <= 0);
  if (captures) await page.screenshot({ path: captures + "/" + name + ".png" });
  return facts.tokens;
}
async function run(width, height, colorScheme) {
  const page = await browser.newPage({ viewport:{width,height}, colorScheme });
  page.setDefaultTimeout(12000);
  const errors = [], downloads = [];
  page.on("pageerror", e => errors.push(e.message));
  page.on("request", r => { if (r.url().includes("/prototype-data/")) downloads.push(r.url().split("/").pop()); });
  const shot = name => inspect(page, [width,colorScheme,name].join("-"));
  const pt = page.locator(".proto-view");
  const check = async (selector, text) => {
    await pt.locator(selector).filter({hasText:text}).first().waitFor();
  };
  const navigate = async route => {
    const response = await page.goto(origin + route);
    assert(response.ok());
    await page.locator("h1").first().waitFor();
    if (route.startsWith(base)) await pt.locator(".pt-count").waitFor();
  };
  await navigate("/docs/panels/");
  await page.locator(".pv").waitFor();
  const tokens = await shot("panels");
  await navigate("/docs/project/");
  assert.deepEqual(await shot("project"), tokens);
  await navigate(base);
  assert.deepEqual(await shot("index"), tokens);
  assert.deepEqual(downloads, ["index.json"]);
  assert.equal(await pt.locator(".pt-study").count(), pilots ? 10 : 260);
  const field = text => pt.getByRole(text.includes(" or ") ? "searchbox" : "combobox", {name:text, exact:true});
  const click = text => pt.getByRole("button", {name:text, exact:true}).click();
  const pick = id => pt.locator('[data-pick="' + id + '"]').click();
  const reset = () => click("Reset filters");
  await field("Sort").selectOption("hp");
  if (pilots) assert.match(await pt.locator(".pt-study").first().innerText(), /Interval Stair/);
  await field("Name, ID or gesture").fill("unfindable");
  await check(".pt-count", "No matches");
  await reset();
  await page.keyboard.press("Tab");
  assert(await pt.locator("input:focus-visible").count());
  await field("Name, ID or gesture").fill("Pin LV2");
  await check(".pt-study", "Dwell Steps");
  await reset();
  await field("Family").selectOption("signal routing");
  assert.equal(await pt.locator(".pt-study").count(), 5);
  await field("Hold").selectOption("NEXT timing");
  await check(".pt-study", "Hem");
  assert.equal(await pt.locator(".pt-study").count(), 1);
  await reset();
  await field("HP").selectOption("16");
  await field("Assembly").selectOption("unresolved");
  await field("Component or code").fill("C7501626");
  await pick("P001-Core-Play");
  await check(".pt-basket", "1 · 16 HP · 172 fitted");
  await pick("P001-A-Play");
  await check(".pt-basket", "1 · 16 HP · 188 fitted");
  await reset();
  await pick("P106-Core-Compact");
  await check(".pt-basket", "2 · 30 HP · 412 fitted");
  await page.reload();
  await check(".pt-basket", "Unresolved 412");
  await pt.locator(".pt-basket").evaluate(e => e.scrollIntoView({block:"center"}));
  await shot("selected");
  for (const kind of ["CSV","JSON"]) {
    const [file] = await Promise.all([page.waitForEvent("download"), click("Set " + kind)]);
    const body = await readFile(await file.path(), "utf8");
    if (kind === "JSON") assert.deepEqual(JSON.parse(body).map(i => i.fitted), [188,224]);
    else assert(body.includes('"P106-Core","Compact","14","224"'));
  }
  await click("Compare set");
  assert.equal(await pt.locator(".pt-stage img").count(), 2);
  await click("Remove P106");
  await check(".pt-basket", "1 · 16 HP · 188 fitted");
  await click("Clear set");
  await check(".pt-basket", "0 · 0 HP · 0 fitted");
  await field("Name, ID or gesture").fill("Dwell");
  await pt.getByRole("link", { name:"Dwell Steps" }).click();
  await check(".pt-report", "P001-Core");
  await page.goBack();
  await check(".pt-study", "Dwell Steps");
  assert.equal(await field("Name, ID or gesture").inputValue(), "Dwell");
  await navigate(base + "p001/?variant=A&layout=Play&scale=4");
  await check("summary", "Playing guide");
  const rail = pt.locator(".pt-stage").first();
  const pictures = rail.locator("img");
  await pictures.first().scrollIntoViewIfNeeded();
  await pictures.first().evaluate(i => i.decode());
  assert.deepEqual(await shot("dwell"), tokens);
  assert.equal(await pictures.count(), 2);
  assert(!downloads.includes("P106-Core.json"));
  const change = (name, value) => field(name).selectOption(value);
  await change("Compare", "variants");
  await change("Drawing", "plugged");
  await change("Version", "B");
  await change("Front", "Compact");
  assert.equal(await pictures.count(), 3);
  assert(await field("Front").evaluate(x => x === document.activeElement));
  await page.reload();
  await check(".pt-report", "P001-B");
  assert.equal(await field("Drawing").inputValue(), "plugged");
  assert.equal(await field("Compare").inputValue(), "variants");
  await change("px / mm", "6");
  await rail.focus();
  const start = await rail.evaluate(s => s.scrollLeft);
  await page.keyboard.press("ArrowLeft");
  await page.waitForFunction(x => document.querySelector(".pt-stage").scrollLeft < x, start);
  await change("Drawing", "cut");
  assert((await pictures.first().getAttribute("src")).endsWith("-cut.svg"));
  console.log("Checking links between versions and parts");
  await navigate(base + "p106/?variant=A&layout=Compact&view=plugged&scale=4");
  await check("summary", "Playing guide");
  await pt.locator("summary").filter({hasText:"Playing guide"}).click();
  await check(".pt-report", "32 codes");
  await pt.locator("summary").filter({hasText:"Playing guide"}).evaluate(e => e.scrollIntoView({block:"center"}));
  await shot("rank");
  await pt.locator("summary").filter({hasText:"Architecture and behavior"}).click();
  await check("h3", "Signal paths");
  await pt.locator("summary").filter({hasText:"Parts and evidence"}).click();
  await pt.getByRole("searchbox").fill("C7501626");
  const part = pt.locator("summary").filter({hasText:"shrouded power"});
  await part.click();
  await check("p", "Open assembly");
  await part.evaluate(e => e.scrollIntoView({block:"center"}));
  await shot("evidence");
  await pt.locator("a").filter({hasText:"Find versions using"}).first().click();
  await check(".pt-study", "Rank");
  assert(await field("Component or code").inputValue());
  await pt.getByRole("link", {name:"Rank", exact:true}).click();
  await check("summary", "shrouded power");
  await navigate(base + "p109/?variant=B");
  await check("summary", "Playing guide");
  await pt.locator("summary").filter({hasText:"Playing guide"}).click();
  await check(".pt-report", "before the third HIT");
  await navigate(base + "p110/?variant=B");
  await check(".pt-hold", "NEXT");
  await pt.locator(".pt-hold").evaluate(e => e.scrollIntoView({block:"center"}));
  await shot("hem");
  console.log("Checking panel geometry");
  await navigate(base + "p107/?variant=A&layout=Play&compare=variants&scale=4&view=plugged");
  await check("summary", "Playing guide");
  await rail.evaluate(x => x.scrollIntoView({block:"center"}));
  const geometry = await rail.evaluate(async (stage, refs) => {
    const images = [...stage.querySelectorAll("img")];
    const examples = refs.map(panel => {
      const i = document.createElement("img");
      i.src = "/panels/" + panel.id + ".svg";
      i.alt = panel.id;
      i.style.cssText = "height:514px;width:auto;max-width:none;flex:none;align-self:flex-end";
      stage.append(i);
      return i;
    });
    // Bring each lazy drawing into the visible part of the rail before decoding.
    for (const image of images) {
      image.scrollIntoView({ block: "center", inline: "center" });
      await image.decode();
    }
    await Promise.all(examples.map(i => i.decode()));
    stage.scrollLeft = 0;
    return [...images, ...examples].map(i => [i.getBoundingClientRect().width, i.getBoundingClientRect().height, i.getBoundingClientRect().top]);
  }, refs);
  assert.equal(geometry.length, 18);
  const expected = index.versions.filter(r => r.key.startsWith("P107-")).map(r => r.panels.Play.width_mm);
  [...expected, ...refs.map(r => r.w)].forEach((mm,i) => {
    assert(Math.abs(geometry[i][0] - mm * 4) < .15, JSON.stringify(geometry[i]));
    assert.equal(geometry[i][1],514);
    assert(Math.abs(geometry[i][2] - geometry[0][2]) < .2);
  });
  await shot("routing");
  await rail.evaluate(s => { s.scrollLeft = s.querySelectorAll("img")[3].offsetLeft - s.offsetLeft - s.clientWidth * .5; });
  await shot("scale");
  const print = pt.getByRole("link",{name:/Print at 100%/});
  const href = await print.getAttribute("href");
  await page.goto(origin + href);
  await page.emulateMedia({media:"print"});
  const [heightPx, bar] = await page.evaluate(() => [
    document.querySelector("#metal").getBoundingClientRect().height,
    document.querySelector("#reference").getBoundingClientRect().width
  ]);
  assert(Math.abs(heightPx - 128.5 * 96 / 25.4) < .1);
  assert(Math.abs(bar - 50 * 96 / 25.4) < .1);
  console.log("4 px/mm · 18 panels",geometry.map(g=>g[1])[0],"print",heightPx,bar);
  assert.deepEqual(errors, []);
  await page.close();
}
async function studies(first, last, section, examples, sources) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  page.setDefaultTimeout(10000);
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  const report = page.locator(".pt-report");
  const drawings = page.locator(".pt-drawings .pt-stage");
  const field = name => page.getByRole("combobox", { name, exact: true });
  const button = name => page.getByRole("button", { name, exact: true });
  await page.goto(origin + base);
  const rehearsal = page.locator(section);
  await rehearsal.waitFor();
  for (const id of examples) {
    assert(await page.locator('p a[href="' + base + 'p' + id + '/"]').count());
  }
  const selected = [];
  for (let n = first; n <= last; n++) {
    const path = base + "p" + n + "/";
    // A fresh direct visit starts its own set. Follow the real collection
    // link to carry the previous choices through the next study.
    await button("Reset filters").click();
    await page.locator('.pt-study h2 a[href^="' + path + '?"]').click();
    await page.waitForURL(u => u.pathname === path);
    if (sources) {
      await page.locator("#source-and-proposed-controls").waitFor();
      assert.match(await page.locator("h1").first().innerText(), /study/i);
    }
    await field("Drawing").selectOption("plugged");
    for (const version of ["Core", "A", "B"]) {
      const key = "P" + n + "-" + version;
      const row = index.versions.find(r => r.key === key);
      await field("Version").selectOption(version);
      for (const layout of ["Compact", "Play"]) {
        await field("Front").selectOption(layout);
        await report.locator("summary").first().waitFor();
        assert((await report.locator("h2").innerText()).startsWith(key + " · " + layout));
        const prose = await report.textContent();
        assert.equal(prose.split(row.patch).length, 2, key + " patch");
        assert.equal(prose.split(row.recommendation).length, 2, key + " advice");
        const id = key + "-" + layout;
        const img = drawings.locator('img[src="/prototype-data/' + id + '-plugged.svg"]');
        await img.scrollIntoViewIfNeeded();
        await drawings.locator("img").evaluateAll(images => Promise.all(images.map(i => i.decode())));
        assert.equal(await drawings.locator("img").count(), 2);
        const box = await img.boundingBox();
        assert(Math.abs(box.width - 3.1 * row.panels[layout].width_mm) < .02);
        assert(Math.abs(box.height - 3.1 * row.panels[layout].height_mm) < .02);
        if (layout === "Compact") {
          await drawings.evaluate(e => e.scrollIntoView({ block: "center" }));
          await inspect(page, key + "-pair");
        }
        await page.locator('[data-pick="' + id + '"]').click();
        assert.equal(new URL(page.url()).searchParams.get("set").split(",").length, selected.length + 1);
      }
      if (version === "B") selected.push(row);
    }
    await report.locator("summary").filter({ hasText: "Parts and evidence" }).click();
    const part = report.locator("details details").first();
    await part.locator("summary").click();
    const link = part.locator('a[href*="?component="]');
    const term = new URL(await link.evaluate(a => a.href)).searchParams.get("component");
    await link.click();
    await page.locator(".pt-study").first().waitFor();
    assert.equal(await page.getByRole("searchbox", {name:"Component or code"}).inputValue(), term);
  }
  for (const kind of ["CSV", "JSON"]) {
    const [file] = await Promise.all([page.waitForEvent("download"), button("Set " + kind).click()]);
    const body = await readFile(await file.path(), "utf8");
    if (kind === "JSON") {
      assert.deepEqual(JSON.parse(body).map(r => [r.key, r.layout, r.hp, r.fitted, r.hold]),
        selected.map(r => [r.key, "Play", r.panels.Play.hp, r.fitted, true]));
    } else {
      assert.equal(body.trim().split(/\r?\n/).length, selected.length + 1);
      for (const r of selected) assert(body.includes('"' + r.key + '","Play","' + r.panels.Play.hp + '","' + r.fitted + '"'));
    }
  }
  assert.deepEqual(errors, []);
  await page.close();
  console.log(`P${first}–P${last}, ${selected.length * 6} plugged layouts, parts, replacement and both exports passed`);
}

async function plainDownloads(page) {
  // Click can return at commit. isVisible() samples once, even during parsing.
  await page.waitForURL(origin + base + "p106/", { waitUntil: "load" });
  for (const key of ["P106-Core","P106-A","P106-B"]) {
    for (const suffix of [".csv",".json","-Compact-visual_evidence.svg","-Play-print.svg"]) {
      const url = "/prototype-data/" + key + suffix;
      assert(await page.locator('a[href="' + url + '"]').first().isVisible(), url);
      assert((await page.request.get(origin + url)).ok());
    }
  }
}

async function plainGuide(delayed) {
  const page = await browser.newPage({javaScriptEnabled:false, viewport:{width:390,height:844}});
  await page.goto(origin + base);
  await page.getByRole("heading", {name:"Plain guide and downloads"}).first().waitFor();
  if (delayed) guideTail = Promise.withResolvers();
  try {
    await page.locator('a[href="/docs/prototype/p106/"]').last().click();
    if (delayed) {
      const csv = "/prototype-data/P106-Core.csv";
      const link = page.locator('a[href="' + csv + '"]').first();
      await Promise.all([
        plainDownloads(page),
        link.isVisible().then(visible => assert.equal(visible, false)).finally(() => guideTail.resolve())
      ]);
      await link.evaluate(a => a.remove());
      await assert.rejects(plainDownloads(page), { name: "AssertionError", message: csv });
      console.log("Delayed P106 guide passed all 12 downloads and rejected the missing Core CSV link");
    } else {
      await plainDownloads(page);
      await inspect(page, "plain-guide");
    }
  } finally {
    guideTail?.resolve();
    guideTail = undefined;
    await page.close();
  }
}

async function failedActivation(query) {
  const page = await browser.newPage();
  try {
    await page.addInitScript(value => {
      sessionStorage.setItem("prototype.selected", value);
      window.selectionWrites = [];
      const save = Storage.prototype.setItem;
      Storage.prototype.setItem = function(key, value) {
        if (key === "prototype.selected") window.selectionWrites.push("storage");
        return save.call(this, key, value);
      };
      const replace = history.replaceState;
      history.replaceState = function(...args) {
        if (args[0]?.prototypeVisited) window.selectionWrites.push("history");
        return replace.apply(this, args);
      };
      // Fail once at the very end of the first valid collection draw.
      const children = Element.prototype.replaceChildren;
      Element.prototype.replaceChildren = function(...nodes) {
        if (nodes[0]?.classList?.contains("pt-grid")) {
          Element.prototype.replaceChildren = children;
          throw Error("Synthetic initial draw failure");
        }
        return children.apply(this, nodes);
      };
    }, saved);
    let requests = 0;
    await page.route("**/prototype-data/index.json", route => {
      requests++;
      if (requests <= 2) return route.fulfill({ json: requests === 1 ? nullControl : emptyKey });
      return route.continue();
    });
    const url = origin + base + query;
    await page.goto(url);
    for (let i = 1; i <= 3; i++) {
      const retry = page.getByRole("button", { name: "Retry loading proposals" });
      await retry.waitFor();
      assert.equal(requests, i);
      assert.equal(page.url(), url);
      assert.deepEqual(await page.evaluate(() => [window.selectionWrites,
        sessionStorage.getItem("prototype.selected"), !!history.state?.prototypeVisited]), [[], saved, false]);
      await retry.click();
    }
    await page.locator(".pt-grid").waitFor();
    const expected = query ? "P001-Core-Compact" : saved;
    assert.equal(requests, 4);
    assert.equal(new URL(page.url()).searchParams.get("set"), expected);
    assert.deepEqual(await page.evaluate(() => [window.selectionWrites,
      sessionStorage.getItem("prototype.selected")]), [["history", "storage"], expected]);
  } finally {
    await page.close();
  }
}

async function retrySearch() {
  const page = await browser.newPage();
  try {
    await page.addInitScript(value => sessionStorage.setItem("prototype.selected", value), saved);
    let attempts = 0;
    await page.route("**/prototype-data/index.json", route => {
      switch (++attempts) {
        case 1: return route.fulfill({ json: stale });
        case 2: return route.fulfill({ status: 503, body: "" });
        case 3: return route.fulfill({ json: partial });
        default: return route.continue();
      }
    });
    const url = origin + base + "?set=" + encodeURIComponent(saved);
    await page.goto(url);
    const retry = page.getByRole("button", { name: "Retry loading proposals" });
    for (let i = 1; i <= 3; i++) {
      await retry.waitFor();
      assert.equal(attempts, i);
      assert.equal(page.url(), url);
      assert.equal(await page.evaluate(() => sessionStorage.getItem("prototype.selected")), saved);
      assert.equal(await page.evaluate(() => !!history.state?.prototypeVisited), false);
      if (i === 2) {
        await page.evaluate(() => window.dispatchEvent(new PageTransitionEvent("pageshow", { persisted: true })));
      } else await retry.click();
    }
    await page.getByRole("button", { name: "Remove P260", exact: true }).waitFor();
    await page.getByRole("button", { name: "Remove P001", exact: true }).waitFor();
    assert.equal(attempts, 4);
    assert.equal(new URL(page.url()).searchParams.get("set"), saved);
    assert.equal(await page.evaluate(() => sessionStorage.getItem("prototype.selected")), saved);
  } finally {
    await page.close();
  }
}

async function fallbacks() {
  await plainGuide(false);
  const mobile = await browser.newPage({ viewport:{width:390,height:844} });
  mobile.setDefaultTimeout(8000);
  await mobile.goto(origin + base);
  await mobile.locator(".pt-tools").waitFor();
  await mobile.getByRole("button", {name:"Open sidebar"}).click();
  await mobile.locator('a[href="/docs/prototype/p001/"]:visible').first().click();
  await mobile.locator(".pt-report").waitFor();
  assert.equal(new URL(mobile.url()).pathname, base + "p001/");
  await mobile.route("**/prototype-data/P106-Core.json", r => r.fulfill({status:503,body:""}));
  await mobile.goto(origin + base + "p106/");
  await mobile.getByText(/Detail unavailable/).waitFor();
  await mobile.route("**/prototype-data/index.json", r => r.fulfill({status:503,body:""}));
  await mobile.goto(origin + base);
  await mobile.getByText(/Viewer unavailable/).waitFor();
  await mobile.close();
  for (const colorScheme of ["light","dark"]) {
    const edge = await browser.newPage({colorScheme});
    await edge.goto(origin + base + "p004/?variant=B");
    await edge.locator(".pt-report summary").first().waitFor();
    for (const width of [800,801]) {
      await edge.setViewportSize({width,height:900});
      const columns = await edge.locator(".pt-split").evaluate(e => getComputedStyle(e).gridTemplateColumns.split(" ").length);
      assert.equal(columns,width === 800 ? 1 : 2);
      await inspect(edge,width+"-"+colorScheme+"-stair");
    }
    await edge.close();
  }
}
try {
  if (!regressionsOnly && !pilots) {
    await studies(131, 140, "#from-a-dry-hit-to-a-delayed-swell", [131, 132, 139, 140], true);
    await studies(171, 200, "#three-listening-questions-on-paper", [200], false);
    await studies(201, 230, "#three-listening-questions-on-paper", [201, 230], false);
    await studies(231, 260, "#three-listening-questions-on-paper", [231, 260], false);
    await studies(141, 170, "#from-a-loose-voltage-to-a-chosen-note", [141, 151, 156, 161, 169], false);
  }
  if (!pilots) {
    await retrySearch();
    await failedActivation("?set=P001-Core-Compact");
    await failedActivation("");
  }
  await plainGuide(true);
  await regressions(browser, origin, base, inspect);
  if (!regressionsOnly) {
    await fallbacks();
    for (const theme of ["light", "dark"]) {
      for (const [w,h] of [[1440,900],[390,844]]) await run(w,h,theme);
    }
  }
} finally {
  await browser.close();
  server.close();
}
