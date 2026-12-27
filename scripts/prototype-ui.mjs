// Chromium acceptance against a built site. Captures, when requested, stay outside Git.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFile, mkdir } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, resolve, sep } from "node:path";
import { parseArgs } from "node:util";
import { chromium } from "playwright";

const { values: { pilots, dist } } = parseArgs({ options: { pilots: { type: "boolean" }, dist: { type: "string" } } });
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
assert.equal(index.versions.length, pilots ? 30 : 390);
const refs = JSON.parse(await readFile("doc/src/components/panels.json")).filter(p => p.units === 3);
assert.equal(refs.length, 15);
const mime = { ".html":"text/html", ".js":"text/javascript", ".mjs":"text/javascript", ".css":"text/css",
  ".json":"application/json", ".svg":"image/svg+xml", ".wasm":"application/wasm", ".csv":"text/csv" };
const server = createServer(async (request, response) => {
  try {
    const path = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    const file = resolve(directory, "." + path + (path.endsWith("/") ? "index.html" : ""));
    assert(file.startsWith(directory + sep));
    const contents = await readFile(file);
    response.writeHead(200, { "Content-Type": mime[extname(file)] || "application/octet-stream" }).end(contents);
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
    return { overflow: document.documentElement.scrollWidth - innerWidth, color: css.color,
      bg: getComputedStyle(document.documentElement).backgroundColor,
      tokens: ["--zd-fg","--zd-bg","--zd-muted","--zd-accent"].map(t => css.getPropertyValue(t)) };
  });
  console.log(name, page.url().slice(origin.length), facts.overflow, facts.color, facts.bg);
  assert(facts.tokens.every(Boolean));
  assert(facts.overflow <= 0);
  if (captures) await page.screenshot({ path: captures + "/" + name + ".png" });
  return facts.tokens;
}
async function run(width, height, colorScheme) {
  const page = await browser.newPage({ viewport:{width,height}, colorScheme });
  page.setDefaultTimeout(6000);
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
  assert.equal(await pt.locator(".pt-study").count(), pilots ? 10 : 130);
  const field = text => pt.getByRole(text.includes(" or ") ? "searchbox" : "combobox", {name:text, exact:true});
  const click = text => pt.getByRole("button", {name:text, exact:true}).click();
  const pick = id => pt.locator('[data-pick="' + id + '"]').click();
  const reset = () => click("Reset filters");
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
  await page.keyboard.press("ArrowRight");
  await page.waitForFunction(() => document.querySelector(".pt-stage").scrollLeft > 0);
  await change("Drawing", "cut");
  assert((await pictures.first().getAttribute("src")).endsWith("-cut.svg"));
  await navigate(base + "p106/?variant=A&layout=Compact&view=plugged&scale=4");
  await check("summary", "Playing guide");
  await pt.locator("summary").filter({hasText:"Playing guide"}).click();
  await check(".pt-report", "32 codes");
  await pt.locator("summary").filter({hasText:"Architecture and behavior"}).click();
  await check("h3", "Signal paths");
  await pt.locator("summary").filter({hasText:"Parts and evidence"}).click();
  await pt.getByRole("searchbox").fill("C7501626");
  const part = pt.locator("summary").filter({hasText:"shrouded power"});
  await part.click();
  await check("p", "Open assembly");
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
  await navigate(base + "p107/?variant=A&layout=Play&compare=variants&scale=4&view=plugged");
  await check("summary", "Playing guide");
  await rail.evaluate(x => x.scrollIntoView({block:"center"}));
  const geometry = await rail.evaluate(async (stage, refs) => {
    const images = [...stage.querySelectorAll("img")];
    const examples = refs.map(panel => {
      const i = document.createElement("img");
      i.src = "/panels/" + panel.id + ".svg";
      i.alt = panel.id;
      i.style.cssText = "height:514px;width:auto;max-width:none;flex:none";
      stage.append(i);
      return i;
    });
    await Promise.all([...images, ...examples].map(i => i.decode()));
    return [...images, ...examples].map(i => [i.getBoundingClientRect().width, i.getBoundingClientRect().height]);
  }, refs);
  assert.equal(geometry.length, 18);
  const expected = index.versions.filter(r => r.key.startsWith("P107-")).map(r => r.panels.Play.width_mm);
  [...expected, ...refs.map(r => r.w)].forEach((mm,i) => {
    assert(Math.abs(geometry[i][0] - mm * 4) < .15, JSON.stringify(geometry[i]));
    assert.equal(geometry[i][1],514);
  });
  await shot("routing");
  await rail.evaluate(s => { s.scrollLeft = s.querySelectorAll("img")[2].offsetLeft - s.offsetLeft; });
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
try {
  for (const theme of ["light", "dark"]) {
    for (const [w,h] of [[1440,900],[390,844]]) await run(w,h,theme);
  }
} finally {
  await browser.close();
  server.close();
}
