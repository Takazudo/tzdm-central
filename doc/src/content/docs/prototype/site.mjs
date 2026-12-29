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
}

export default {
  name: "prototype",
  postBuild(ctx) {
    assemble(ctx, ctx.outDir);
  },
  devMiddleware(ctx) {
    const target = join(ctx.scratchDir, "prototype");
    assemble(ctx, target);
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
