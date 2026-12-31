// Explicit maintainer operation. The ordinary site build never runs upstream code.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync, readdirSync, writeFileSync, mkdtempSync, rmSync, realpathSync } from "node:fs";
import { join } from "node:path";
import { tmpdir } from "node:os";
import { fileURLToPath, pathToFileURL } from "node:url";

const pin = "50c0b4ade712a6cbda04be6f52edb3fbbc8f4893";
const here = fileURLToPath(new URL(".", import.meta.url));
const [flag, source, option] = process.argv.slice(2);
assert(flag === "--zpg" && source && (!option || option === "--write"),
  "replay.mjs --zpg <clean pinned checkout> [--write]");
const cwd = realpathSync(source);
const run = (cmd, ...args) => execFileSync(cmd, args, { cwd, encoding:"utf8" }).trim();
assert.equal(process.version, "v24.22.3");
assert.match(run("npm", "-v"), /^11\./);
assert.equal(run("git", "rev-parse", "--show-toplevel"), cwd);
assert.equal(run("git", "rev-parse", "HEAD"), pin);
assert.equal(run("git", "status", "--porcelain", "-uall"), "");
const sha = bytes => createHash("sha256").update(bytes).digest("hex");
const encode = value => Buffer.from(JSON.stringify(value) + "\n");
const project = await import(pathToFileURL(join(cwd, "packages/project/index.ts")));
const receipt = JSON.parse(execFileSync("python3", ["-B", "-m", "prototype.pcb.source"],
  {cwd: join(here, "../.."), encoding:"utf8"}));

function verifyPack() {
  const scratch = mkdtempSync(join(tmpdir(), "pcb-pack-"));
  try {
    const dir = join(scratch, "assets");
    run(process.execPath, "tools/pack-viewer.mjs", dir);
    const files = Object.fromEntries(readdirSync(dir).sort().map(file => [file, readFileSync(join(dir, file))]));
    assert.equal(sha(files["assets.json"]), "9263dd0e6eb6f611cb715e826babf851a2cbdcc8acb4ffef477005791bc1dffb");
    assert.equal(sha(files["package.json"]), "5818bf5c7017eed7729250990e7b7dd8b38a323f3063406bb76af95ac192ce68");
    const {assets} = JSON.parse(files["assets.json"]);
    assert.deepEqual(Object.keys(files), [...Object.keys(assets), "assets.json", "package.json"].sort());
    for (const [file, expected] of Object.entries(assets)) {
      assert.deepEqual({bytes:files[file].length, sha256:sha(files[file])}, expected);
    }
    for (const file of readdirSync(join(here, "viewer"))) {
      assert.deepEqual(readFileSync(join(here, "viewer", file)), files[file], file);
    }
    return files;
  } finally {
    rmSync(scratch, {recursive:true, force:true});
  }
}

function inputs({key, parts}) {
  const product = key.toLowerCase() + "-unrouted";
  const kinds = ["resistor", "capacitor"];
  const symbols = kinds.map(id => ({id, kind:id, pins:["a", "b"].map((pin, i) =>
    ({id:pin, number:String(i+1), type:"passive"}))}));
  const footprints = ["R", "C"].map(kind => ({id:kind.toLowerCase() + "-chip",
    libraryId:"ZudoSynthetic:" + kind + "_Narrow", pads:["1", "2"]}));
  const nets = new Map();
  const components = parts.map(({id, value, pins}, index) => {
    pins.forEach((net, i) => {
      if (!nets.has(net)) nets.set(net, {id:net, name:net.slice(1).toUpperCase().replace("-", "_").replace("DRIVER","DRV").replace("MINUS","INV"), terminals:[]});
      nets.get(net).terminals.push({component:id, pin:i ? "b" : "a"});
    });
    const kind = id.endsWith("-fast") ? 1 : 0;
    return {id, ref:(kind ? "C" : "R") + (index+1), value,
      symbol:symbols[kind].id, footprint:footprints[kind].id};
  });
  const circuit = {version:"1", project:product, symbols, footprints, components,
    nets:[...nets.values()], constraints:[]};
  const layout = {
    version:1, outline:{start:["100","60"], end:["140",String(60 + parts.length/3 * 10)]},
    stackup:{layers:["F.Cu","B.Cu"], thickness:"1.6"},
    placements:parts.map(({id}, i) => ({component:id, clockwise:0,
      at:[String(108 + (i%3)*12), String(65 + Math.floor(i/3)*10)]})),
    segments:[], vias:[],
  };
  const manifest = {version:1, product, circuits:[{id:product, file:"circuits/send.json"}],
    blocks:[{id:"send", circuit:product, board:"candidate"}],
    sheets:[{id:"outputs", title:key + " unverified output passives", parts:parts.map(p => "send:" + p.id)}],
    boards:[{id:"candidate", file:"boards/candidate/board.json"}]};
  return [encode(manifest), new Map([["circuits/send.json", encode(circuit)],
    ["boards/candidate/board.json", encode(layout)]])];
}

async function candidate(row) {
  const snapshot = await project.compileProject(await project.readProject(...inputs(row)));
  const bytes = encode(project.toView(snapshot));
  const checked = project.readView(bytes);
  assert.deepEqual(checked.revision, snapshot.revision);
  assert.equal(checked.parts.length, row.parts.length);
  assert.equal(checked.version, 1);
  return bytes;
}

assert.deepEqual(verifyPack(), verifyPack());
function check(file, bytes) {
  const path = join(here, file);
  if (option === "--write") writeFileSync(path, bytes);
  assert.deepEqual(readFileSync(path), bytes, file + " drift");
}
for (const row of Object.values(receipt.candidates)) {
  const bytes = await candidate(row);
  assert.deepEqual(bytes, await candidate(row));
  row.view = sha(bytes);
  row.revision = project.readView(bytes).revision;
  check("views/" + row.key + ".json", bytes);
  console.log(row.key, row.parts.length, "/", row.fitted, row.view, row.revision);
}
check("receipt.json", Buffer.from(JSON.stringify(receipt, null, 2) + "\n"));
