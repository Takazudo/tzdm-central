// Exercise the built files with an isolated, local, secure browser origin.
import assert from "node:assert/strict";
import { readFileSync, existsSync, mkdirSync, readdirSync } from "node:fs";
import { resolve, sep } from "node:path";
import { createHash } from "node:crypto";
import { chromium, webkit } from "playwright";

const [flag, dist] = process.argv.slice(2);
assert(flag === "--dist" && dist);
const origin = "https://prototype.test";
const base = origin + "/docs/prototype/";
const prefix = "/prototype-pcb/v1/";
const captures = process.env.PCB_CAPTURES, baseline = process.env.PCB_BASELINE;
const read = path => readFileSync(resolve(dist, "." + path));
const index = read(prefix + "index.json");
const {options, pack} = JSON.parse(index);
const versions = JSON.parse(read("/prototype-data/index.json")).versions;
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const packed = JSON.parse(readFileSync(new URL("viewer/assets.json", import.meta.url))).assets;
const expected = ["index.json"];
for (const name of ["viewer.css","mount.js","LICENSE.zfb.txt"]) {
  expected.push(pack + "/" + name);
  assert.equal(hash(read(prefix + pack + "/" + name)), packed[name].sha256);
}
assert.equal(options.length, 510);
const first = options.filter(o=>o.artifact && !o.tiles), tiled = options.filter(o=>o.tiles);
assert.deepEqual([first.length, tiled.length], [3, 90]);
assert.deepEqual(options.map(o=>o.key), versions.slice(0,510).map(o=>o.key));
for (const entry of options.filter(r=>r.artifact)) {
  const {frame,snapshot,sha256,revision} = entry.artifact;
  assert.equal(frame, prefix + hash(read(frame+"index.html")) + "/");
  assert.equal(snapshot, frame + "view.json");
  assert.equal(hash(read(snapshot)), sha256);
  assert.deepEqual(JSON.parse(read(snapshot)).revision, revision);
  expected.push(frame.slice(prefix.length)+"index.html", snapshot.slice(prefix.length));
}
assert.deepEqual(readdirSync(dist+prefix, {recursive:true, withFileTypes:true}).filter(f=>f.isFile())
  .map(f=>resolve(f.parentPath,f.name).slice(resolve(dist+prefix).length+1)).sort(), expected.sort());
if (captures) {
  assert(!resolve(captures).startsWith(process.cwd()+sep));
  mkdirSync(captures);
}
const engines = [[chromium, process.env.CHROMIUM || process.env.CHROME]];
if (existsSync(process.env.WEBKIT_BIN || webkit.executablePath())) engines.push([webkit, process.env.WEBKIT_BIN]);
else console.log("NOT RUN WebKit (no executable)");

async function open(browser, directory=dist, width=1440, colorScheme="light", hasTouch=false) {
  const page = await browser.newPage({viewport:{width,height:width<768?844:900}, colorScheme, hasTouch});
  page.setDefaultTimeout(12000);
  const requests = [];
  await page.route("**/*", async route => {
    const url = new URL(route.request().url());
    if (url.origin !== origin) return route.abort();
    const path = url.pathname;
    if (path.startsWith(prefix)) requests.push(path);
    const file = resolve(directory, "." + path + (path.endsWith("/") ? "index.html" : ""));
    if (!file.startsWith(resolve(directory)+sep) || !existsSync(file)) return route.fulfill({status:404});
    await route.fulfill({path:file});
  });
  return {page, requests};
}

const route = (key, layout="Play") => base + key.slice(0,4).toLowerCase() +
  "/?variant=" + key.slice(5) + "&layout=" + layout;
const inspect = page => page.locator(".pt-pcb button").first();
async function ready(page, row) {
  await page.locator(".pt-pcb a").waitFor();
  const inspector = page.frameLocator(".pt-pcb iframe");
  const viewer = inspector.locator(".zpg-viewer");
  assert.equal(await viewer.getAttribute("data-revision"),row.artifact.revision.manifest);
  assert.equal(await viewer.getAttribute("data-scope"),row.artifact.board);
  assert.equal(await viewer.getAttribute("data-selected"),row.artifact.selected);
  assert.equal(await page.locator(".pt-pcb a").getAttribute("href"),row.artifact.frame);
  assert.deepEqual(await viewer.locator("nav [data-view]").evaluateAll(nodes =>
    nodes.map(n=>n.dataset.view).sort()), [...row.modes].sort());
  assert.equal(await viewer.locator("[data-kind=pad]").count(),
    row.tiles ? row.tiles[0][1]*2+row.tiles[0][2] : row.modeled*2);
  return viewer;
}

async function mixedAssets(browser) {
  const {page,requests} = await open(browser,dist,390,"dark",true);
  const row = options.find(o=>o.key==="P001-B");
  const {frame,snapshot} = row.artifact;
  const html = read(frame+"index.html").toString();
  const css = prefix+pack+"/viewer.css", js = prefix+pack+"/mount.js";
  await page.goto(route(row.key));
  await inspect(page).waitFor();
  for (const [path,response] of [
    [frame,{body:html.replace("send:ocv-limit","send:owrap-fast")}],
    [frame,{body:html.replace(',"parts","checks"','')}],
    [css,{status:404}],
    [css,{body:read(css)+"\n/* stale */"}],
    [js,{body:read(js)+"\n// stale"}],
  ]) {
    const start = requests.length;
    await page.route(origin+path,r=>r.fulfill(response),{times:1});
    await inspect(page).focus();
    await page.keyboard.press("Enter");
    await page.getByRole("button",{name:"Retry PCB"}).waitFor();
    assert.equal(await page.locator(".pt-pcb :is(iframe,a)").count(),0);
    assert(await inspect(page).evaluate(n=>n===document.activeElement));
    if (path===frame) assert.equal(requests.length,start,"executed a stale frame");
  }
  await inspect(page).click();
  await ready(page,row);
  await page.goto(origin+frame);
  await page.locator(".zpg-viewer").waitFor();
  // Give a changed mount call its own valid frame address. The actual mounted
  // selection, scope, revision and tabs still have to match the declared ones.
  for (const change of [
    'host.dataset.selected = "send:owrap-fast"',
    'host.dataset.scope = "board:other"',
    'host.dataset.revision = "stale"',
    'host.querySelector("nav [data-view=parts]").remove()',
  ]) {
    const body = html.replace("  checkMount();",
      '  const host = root.querySelector(".zpg-viewer"); '+change+'; checkMount();');
    assert.notEqual(body,html);
    const address = origin+prefix+hash(body)+"/";
    await page.route(address,r=>r.fulfill({contentType:"text/html",body}),{times:2});
    await page.route(address+"view.json",r=>r.fulfill({body:read(snapshot)}),{times:1});
    await page.goto(address);
    await page.getByText("Candidate unavailable. Reload to retry.").waitFor();
    assert.equal(await page.locator(".zpg-viewer").count(),0);
  }
  await page.close();
  console.log("Rejected changed frames, missing/mixed CSS, changed JS and four mounted-state mismatches");
}

async function suite(browser) {
  const {page, requests} = await open(browser);
  await page.goto(base);
  await page.locator('[data-pcb="P001-A"]').filter({hasText:"Partial PCB"}).waitFor();
  const cards = await page.locator(".pt-option [data-pcb]").evaluateAll(nodes =>
    nodes.map(n=>[n.dataset.pcb,n.textContent, n.closest(".pt-option").querySelector("a").href]));
  assert.equal(cards.length,780);
  for (const [i,[key,text,href]] of cards.entries()) {
    if (i >= 510) {
      assert.equal(key,versions[i].key);
      assert.equal(text,"PCB · No evidence");
      assert.equal(new URL(href).pathname,versions[i].path);
      continue;
    }
    const row=options[i];
    assert.equal(key,row.key);
    assert.equal(text,row.artifact ? "Partial PCB · "+row.modeled+" of "+row.fitted+" parts" : "PCB · Awaiting review");
    assert.equal(new URL(href).searchParams.get("variant"),row.variant);
    assert.equal(new URL(href).pathname,versions[i].path);
  }
  assert.deepEqual(requests,[prefix+"index.json"]);
  for (const key of ["P171-A","P201-Core","P231-B","P260-B"]) {
    await page.goto(route(key));
    await page.locator(".pt-pcb").filter({hasText:"PCB · No evidence"}).waitFor();
    assert.equal(await page.locator(".pt-pcb :is(iframe,a,button)").count(),0);
  }
  console.log("510 covered options, 270 without evidence, initial PCB transfer",index.length,"uncompressed bytes");
  for (const key of ["P121-A","P130-B","P131-Core","P139-A","P140-B"]) {
    await page.goto(route(key));
    await page.locator(".pt-pcb strong").filter({hasText:key+" · PCB · Awaiting review"}).waitFor();
    assert.equal(await page.locator(".pt-pcb :is(iframe,a,button)").count(),0);
  }
  assert(requests.every(p=>p===prefix+"index.json"));
  for (const row of first) {
    await page.goto(route(row.key));
    await inspect(page).waitFor();
    assert.equal(await page.locator(".pt-pcb iframe").count(),0);
    await page.keyboard.press("Tab");
    await inspect(page).focus();
    assert.equal(await inspect(page).evaluate(b=>getComputedStyle(b).outlineWidth),"2px");
    await page.keyboard.press("Enter");
    const viewer=await ready(page,row);
    await viewer.locator('[title="Zoom in"]').click();
    assert(await viewer.locator(".zpg-stage svg").evaluate(n=>!new DOMMatrix(getComputedStyle(n).transform).isIdentity));
    await viewer.locator('nav [data-view="parts"]').click();
    await viewer.locator('section [data-object="send:owrap-fast"]').click();
    assert.equal(await viewer.getAttribute("data-selected"),"send:owrap-fast");
    await viewer.locator('nav [data-view="schematic"]').click();
    await viewer.locator(".zpg-stage svg").waitFor();
    await viewer.locator('nav [data-view="checks"]').click();
    assert.match(await viewer.locator(".zpg-stage").innerText(),/disconnected/);
    await inspect(page).click();
    assert(await inspect(page).evaluate(n=>n===document.activeElement));
    await page.locator(".pt-tools select").nth(1).selectOption("Compact");
    await inspect(page).click();
    await ready(page,row);
    assert.equal(new URL(page.url()).searchParams.get("layout"),"Compact");
    console.log(row.key,"both fronts, selection, zoom, checks and keyboard passed");
  }

  for (const row of tiled) {
    await page.goto(route(row.key));
    await inspect(page).click();
    const viewer = await ready(page,row);
    const omitted = row.fitted-row.tiles.reduce((sum,tile)=>sum+tile[1],0);
    assert((await page.locator(".pt-pcb .pt-hold").innerText()).startsWith(row.tiles.length+" unverified routed tiles"));
    assert((await page.locator(".pt-pcb .pt-hold").innerText()).includes(omitted+" parts omitted"));
    // Boards have their own order in the selector, so ask for each one by name.
    const scope = viewer.locator("select").filter({has:page.locator('option[value="board:in"]')}).first();
    for (const [name,parts,points] of row.tiles) {
      await scope.selectOption("board:"+name);
      assert.equal(await viewer.getAttribute("data-scope"),"board:"+name);
      assert.equal(await viewer.locator("[data-kind=pad]").count(),parts*2+points,row.key+" "+name);
    }
    if (row.variant==="Core") {
      await viewer.locator('nav [data-view="checks"]').click();
      assert.match(await viewer.locator(".zpg-stage").innerText(),/not run/i);
    }
  }
  console.log("90 tile projects, every tile, its pads and the omitted parts passed");

  await page.goto(route("P001-B"));
  await page.route("**/view.json",r=>r.fulfill({body:read(options[0].artifact.snapshot)}),{times:1});
  await inspect(page).click();
  await page.getByRole("button",{name:"Retry PCB"}).waitFor();
  assert.equal(await page.locator(".pt-pcb :is(a,iframe)").count(),0);
  await inspect(page).click();
  await ready(page,options[2]);
  await inspect(page).click();
  const started=Promise.withResolvers(), release=Promise.withResolvers();
  await page.route("**/view.json",async r=>{
    started.resolve();
    await release.promise;
    await r.fallback();
  },{times:1});
  await inspect(page).click();
  await Promise.race([started.promise, new Promise((_,reject) =>
    setTimeout(()=>reject(Error("Snapshot request missing")),12000).unref())]);
  await page.locator(".pt-tools select").first().selectOption("A");
  release.resolve();
  assert.equal(await page.locator(".pt-pcb iframe").count(),0);
  await inspect(page).click();
  await ready(page,options[1]);
  await page.getByRole("link",{name:"All instruments",exact:true}).first().click();
  await page.locator(".pt-study").first().waitFor();
  await page.goBack();
  await inspect(page).waitFor();
  assert.equal(new URL(page.url()).searchParams.get("variant"),"A");
  assert.equal(await page.locator(".pt-pcb iframe").count(),0);
  await page.route("**/prototype-pcb/v1/index.json",r=>r.fulfill({body:'{"version":99}'}),{times:1});
  await page.reload();
  await page.getByRole("button",{name:"Retry coverage"}).click();
  await page.getByRole("button",{name:"Inspect PCB"}).waitFor();
  await page.close();
  console.log("Rejected wrong snapshot and stale manifest, retried, replaced in flight and returned via Back");
}

for (const [engine,executablePath] of engines) {
  const browser = await engine.launch({executablePath});
  console.log(engine.name(), browser.version());
  try {
    await mixedAssets(browser);
    await suite(browser);
    await matrix(browser);
  } finally { await browser.close(); }
}

async function matrix(browser) {
  const widths=captures ? [360,390,767,768,800,801,820,821,1440] : [390,1440];
  for (const width of widths) for (const theme of (captures ? ["light","dark"] : [width===390?"dark":"light"])) {
    const touch=width<=390 || width===768 || width===800 || width===820;
    for (const [name,dir] of [["before",baseline],["after",dist]]) {
      if (!dir) continue;
      const {page}=await open(browser,dir,width,theme,touch);
      async function shot(target, state) {
        await page.evaluate(()=>document.fonts.ready);
        await target.evaluate(n=>n.scrollIntoView({block:"center",behavior:"instant"}));
        assert(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
        const box=await target.boundingBox();
        assert(box && box.x>=0 && box.width+box.x<=width+1 && box.height>0);
        if (captures) await page.screenshot({animations:"disabled",path:captures+"/"+[width,theme,name,state].join("-")+".png"});
      }
      await page.goto(base);
      const card=page.locator(".pt-study").first();
      if(name==="after") await card.getByText(/Partial PCB/).first().waitFor();
      await shot(card,"list");
      await page.goto(route("P001-B"));
      await page.locator(".pt-report summary").first().waitFor();
      if(name==="after") await inspect(page).waitFor();
      await shot(page.locator(".pt-tools"),"detail");
      if(name==="after"){
        assert(await inspect(page).evaluate(b=>b.getBoundingClientRect().height>=44));
        await inspect(page).click();
        const host=await ready(page,options[2]);
        const metrics=await host.evaluate(n=>{
          const rect=n.querySelector(".zpg-stage svg").getBoundingClientRect();
          const controls=[...n.querySelectorAll("nav button")].map(b=>b.getBoundingClientRect());
          const s=getComputedStyle(n);
          return [n.clientWidth,n.scrollWidth,rect.width,rect.height,
            Math.min(...controls.map(b=>b.height)),s.color,s.backgroundColor,
            getComputedStyle(n.querySelector("nav")).gap];
        });
        const [inner,scroll,w,h,hit,fg,bg,gap]=metrics;
        console.log(width,theme,touch?"touch":"fine",...metrics);
        assert(inner>=250 && inner>=scroll && w>80 && h>150 && hit>=(touch?44:24) && fg!==bg && parseFloat(gap)>0);
        await shot(page.locator(".pt-pcb iframe"),"inspect");
        if(width===1440){
          await page.locator(".pt-pcb iframe").evaluate(f=>f.style.width="320px");
          await shot(page.locator(".pt-pcb iframe"),"narrow");
          assert(await host.evaluate(n=>n.clientWidth===320 && n.scrollWidth<=320));
        }
      }
      await page.close();
    }
  }
}
