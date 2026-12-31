// The neutral config loads this hook by name. Only the build host needs Node.
import { execFileSync } from "node:child_process";
import { existsSync, realpathSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { join, resolve } from "node:path";

function assemble({ projectRoot, logger }, target) {
  // The isolated catalog fixture copies doc and links the workspace dependencies.
  // In that copy, use the same source checkout as the linked build tools.
  const root = resolve(projectRoot, "..");
  const cwd = existsSync(join(root, "package.json")) ? root
    : resolve(realpathSync(join(root, "node_modules")), "..");
  const output = execFileSync("python3", ["-B", "-m", "prototype.index.build", "--output", target], {
    cwd, encoding: "utf8",
  });
  logger.info(output.trim());
  logger.info(execFileSync("python3", ["-B", "-m", "prototype.pcb.check", "--output", target], {
    cwd, encoding: "utf8",
  }).trim());
}

export default {
  name: "prototype",
  postBuild(ctx) {
    assemble(ctx, ctx.outDir);
  },
  devMiddleware(ctx) {
    const target = join(ctx.scratchDir, "prototype");
    assemble(ctx, target);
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
