// Maintainer operation. Compile committed projects with the pinned zudo-pcb-gen checkout.
// node replay.mjs <checkout> <pin> <directory of version folders> <new output directory>
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, readdirSync, realpathSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const [source, pin, root, out] = process.argv.slice(2);
const cwd = realpathSync(source);
const git = (...args) => execFileSync("git", args, { cwd, encoding: "utf8" }).trim();
assert.equal(git("rev-parse", "HEAD"), pin, "checkout is not at the pinned commit");
assert.equal(git("status", "--porcelain", "-uno"), "", "checkout has changes");
const zpg = await import(pathToFileURL(join(cwd, "packages/project/index.ts")));

async function compile(folder) {
  const read = file => readFileSync(join(folder, file));
  const manifest = read("zpg.json");
  const { circuits, boards } = JSON.parse(manifest);
  const resources = new Map([...circuits, ...boards].map(({ file }) => [file, read(file)]));
  const snapshot = await zpg.compileProject(await zpg.readProject(manifest, resources));
  const text = JSON.stringify(zpg.toView(snapshot)) + "\n";
  const view = zpg.readView(text);
  for (const board of view.boards) for (const net of board.nets)
    assert.equal(net.groups.length, 1, `${folder} ${net.id}: ${net.groups.length} contact groups`);
  const open = view.diagnostics.filter(d => ["intent", "assignment", "continuity", "assembly"].includes(d.category));
  assert.deepEqual(open, [], folder);
  return text;
}

mkdirSync(out);
for (const { name } of readdirSync(root, { withFileTypes: true }).filter(d => d.isDirectory() && /^P\d{3}-/.test(d.name))) {
  try {
    const first = await compile(join(root, name));
    assert.equal(await compile(join(root, name)), first, name + ": replays differ");
    writeFileSync(join(out, name + ".json"), first, { flag: "wx" });
  } catch (error) {
    const place = error.diagnostic?.origin?.source;
    console.error(`${name}: ${error.diagnostic?.message ?? error.message}${place ? ` (${place})` : ""}`);
    process.exitCode = 1;
  }
}
