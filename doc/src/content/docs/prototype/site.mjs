// The neutral config loads this hook by name. Only the build host needs Node.
import { execFileSync } from "node:child_process";
import { existsSync, realpathSync } from "node:fs";
import { cp, mkdir, mkdtemp, readFile, rename, rm } from "node:fs/promises";
import { join, resolve } from "node:path";

function assemble({ projectRoot, logger }, target) {
  // The isolated catalog fixture copies doc and links the workspace dependencies.
  // In that copy, use the same source checkout as the linked build tools.
  const root = resolve(projectRoot, "..");
  const cwd = existsSync(join(root, "package.json")) ? root
    : resolve(realpathSync(join(root, "node_modules")), "..");
  const output = execFileSync("python3", ["-B", "-m", "prototype.site.assemble", "--output", target], {
    cwd, encoding: "utf8",
  });
  logger.info(output.trim());
}

// The host shares a lifecycle deadline with the search and text generators.
// Build in a fresh private directory before rendering. Only transfer the two
// reviewed outputs after both checks and the site render have succeeded.
let prepared;
export default {
  name: "prototype",
  async preBuild(ctx) {
    await mkdir(ctx.scratchDir, { recursive: true });
    const target = await mkdtemp(join(ctx.scratchDir, "prototype-"));
    assemble(ctx, target);
    prepared = target;
  },
  async postBuild(ctx) {
    if (!prepared) throw Error("Missing verified prototype outputs");
    for (const name of ["prototype-data", "prototype-pcb"]) {
      const from = join(prepared, name);
      const to = join(ctx.outDir, name);
      if (existsSync(to)) throw Error("Unexpected prototype output " + name);
      try {
        await rename(from, to);
      } catch (error) {
        if (error.code !== "EXDEV") throw error;
        await cp(from, to, { recursive: true, force: false, errorOnExist: true });
      }
    }
    await rm(prepared, { recursive: true });
    prepared = undefined;
  },
  devMiddleware(ctx) {
    if (!prepared) throw Error("Missing verified prototype outputs");
    const target = prepared;
    ctx.register("/prototype-pcb", async ({ url }) => {
      const path = new URL(url, "http://localhost").pathname;
      const match = /^\/prototype-pcb\/v1\/(index\.json|[a-f0-9]{64}\/(?:mount\.js|viewer\.css|LICENSE\.zfb\.txt|view\.json)?)$/.exec(path);
      if (!match) return;
      const file = match[1] + (path.endsWith("/") ? "index.html" : "");
      const types = { html:"text/html", css:"text/css", js:"text/javascript", txt:"text/plain", json:"application/json" };
      try {
        const body = await readFile(join(target, "prototype-pcb/v1", file), "utf8");
        return { status:200, headers:{ "content-type":types[file.split(".").at(-1)] + "; charset=utf-8" }, body };
      } catch (error) {
        if (error.code !== "ENOENT") throw error;
      }
    });
    ctx.register("/prototype-data", async ({ url }) => {
      const path = new URL(url, "http://localhost").pathname;
      const match = /^\/prototype-data\/([\w-]+\.(json|svg|csv))$/.exec(path);
      if (!match) return;
      try {
        const body = await readFile(join(target, "prototype-data", match[1]), "utf8");
        const type = { json: "application/json", svg: "image/svg+xml", csv: "text/csv" };
        return { status: 200, headers: { "content-type": type[match[2]] }, body };
      } catch (error) {
        if (error.code !== "ENOENT") throw error;
      }
    });
  },
};
