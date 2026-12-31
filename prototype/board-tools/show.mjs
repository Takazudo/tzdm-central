// Look at tiles in the generator's own viewer. Needs `npm ci --ignore-scripts` in the pinned checkout.
// node prototype/board-tools/show.mjs <checkout> <folder with version folders> <new output directory>
// Writes one page and one screenshot per version. Keep the output outside Git.
import { mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";

const [source, root, out] = process.argv.slice(2);
const { packViewer } = await import(pathToFileURL(resolve(source, "tools/pack-viewer.mjs")));
mkdirSync(out);
packViewer(resolve(out, "viewer"));
const keys = readdirSync(root, { withFileTypes: true }).filter(d => d.isDirectory() && /^P\d{3}-/.test(d.name)).map(d => d.name);
for (const key of keys) {
  const data = readFileSync(join(root, key, "view.json"), "utf8");
  const boards = JSON.parse(data).boards.map(b => b.id);
  writeFileSync(join(out, key + ".html"), `<!doctype html><meta charset="utf-8"><title>${key}</title>
<link rel="stylesheet" href="./viewer/viewer.css"><style>body{margin:8px;font:16px sans-serif}</style>
${boards.map(id => `<h2>${key} · ${id}</h2><div id="${id}"></div>`).join("\n")}
<script type="module">import { mount } from "./viewer/mount.js";
const data = ${data.trim().replaceAll("<", "\\u003c")};
for (const id of ${JSON.stringify(boards)}) mount(document.getElementById(id), { data, board: "board:" + id, view: "pcb", height: 700, theme: "light" });
document.body.dataset.ready = "yes";</script>`);
}
const types = { html: "text/html", js: "text/javascript", css: "text/css" };
const server = createServer((request, response) => {
  try {
    const name = decodeURIComponent(new URL(request.url, "http://x").pathname).slice(1);
    if (name.includes("..")) throw Error();
    const body = readFileSync(join(out, name));
    response.setHeader("content-type", types[name.split(".").at(-1)] ?? "application/octet-stream");
    response.end(body);
  } catch { response.writeHead(404).end(); }
}).listen(0, "127.0.0.1");
await new Promise(done => server.once("listening", done));
const browser = await chromium.launch(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {});
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  for (const key of keys) {
    await page.goto(`http://127.0.0.1:${server.address().port}/${key}.html`);
    await page.waitForSelector("body[data-ready] svg");
    await page.screenshot({ path: join(out, key + ".png"), fullPage: true });
    if (errors.length) throw Error(key + ": " + errors[0]);
    console.log(key);
  }
} finally {
  await browser.close();
  server.close();
}
