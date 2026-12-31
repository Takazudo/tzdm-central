# ZUDO_DEPS_PINS

Provenance for artifacts vendored or generated from first-party (Takazudo/zudolab) upstreams.
Updated by `/dev-bump-zudo-deps` on every sync — keep `pinned:` accurate.

## create-zudo-doc

- repo: zudolab/zudo-doc
- what: doc-site host scaffold, copied with the `doc/` host-glue lines (chrome bindings import,
  islands seed import, `@takazudo/zudo-circuit-doc/styles.css` import) layered on top — see
  `circuit/WORKFLOW.md` and this project's own `zfb.config.ts`/`chrome-bindings.tsx` for what was
  added beyond the scaffold
- files: `doc/pages/docs/[[...slug]].tsx`, `doc/pages/index.tsx`, `doc/tsconfig.json`,
  `doc/src/styles/global.css` (the Wind CSS import chain; the `:root` override slot is empty
  by design), `doc/scripts/check-links.js`
- source: `packages/create-zudo-doc/templates/base/{pages/docs/[[...slug]].tsx,pages/index.tsx,tsconfig.json,src/styles/global.css,scripts/check-links.js}`
  (the pinned `create-zudo-doc@15.0.1` output, generated from published bytes and re-derived by the zudo-circuit-doc monorepo's upstream-scaffold parity check)
- track: releases
- pinned: 0dc02bad4c448444e52fc83734627150ff2b2edf (create-zudo-doc@15.0.1 npm gitHead)
- updated: 2026-12-01
- sync: run `create-zudo-doc@15.0.1` into a scratch dir and diff its project output against the
  files listed above; `/dev-bump-zudo-deps` performs the upstream-scaffold parity check (#24) the
  same way
- notes: `doc/scripts/check-links.js` is byte-identical to upstream — it resolves paths from
  `process.cwd()`, so this project's root `check:site` script invokes doc's own `check:links`
  script with pnpm's `--dir doc` flag (cwd becomes `doc/`) rather than pointing `node` at the
  script's path from the project root, to keep the vendored file unmodified.
  `doc/pages/docs/[[...slug]].tsx` carries one added line beyond the upstream docHistory-patched
  stub (which now uses `createChromeLoader` and context-bound content): `import "../lib/_circuit-doc-islands";` (ADR-016). `doc/src/styles/global.css` has one
  added `@import "@takazudo/zudo-circuit-doc/styles.css";` line after the upstream
  `@takazudo/zudo-doc/features.css` import (ADR-015). Re-apply both after any re-copy.

## zfb family (registry-pinned, not vendored)

- repo: Takazudo/zudo-front-builder
- what: `@takazudo/zfb`, `@takazudo/zfb-runtime`, `@takazudo/zfb-md-wasm` — exact-pinned
  `dependencies` in `doc/package.json` (ADR-003), not a file copy; `/dev-bump-zudo-deps`'s
  registry-dep resolver already tracks these. This entry exists only so a `ZUDO_DEPS_PINS.md`
  sweep surfaces the aligned engine family instead of silently skipping it.
- files: `doc/package.json`
- source: n/a (registry release, not a vendored file copy)
- track: releases
- pinned: 51d622e060948a7c48a1adca41a28b5153f0b1ec (v8.1.2)
- updated: 2026-12-01
- sync: bump `doc/package.json` (registry dep edit), not a file sync
- notes: keep the three engine packages aligned. zudo-doc/history-server/create-zudo-doc are
  each published at 15.0.1. Runtime peers are ^15.0.1 / ^8.1.2; integration requires strict packed-consumer
  registration, unchanged LED publication scans and browser checks. Node 24 LTS
  (>=24 <25) is required by zudo-doc 7; keep pnpm 11.5.2; the doc host pins TypeScript ^7.0.2 as create-zudo-doc 15 generates.

## @takazudo/zudo-pcb-viewer (private 0.0.0, local staging only)

- repo: Takazudo/zudo-pcb-gen
- pinned: 50c0b4ade712a6cbda04be6f52edb3fbbc8f4893
- source: tools/pack-viewer.mjs, Linux x86-64, Node 24.22.3, npm 11.19.1
- inventory: prototype/pcb/viewer/assets.json SHA-256 `9263dd0e6eb6f611cb715e826babf851a2cbdcc8acb4ffef477005791bc1dffb`
- metadata: prototype/pcb/viewer/package.json SHA-256 `5818bf5c7017eed7729250990e7b7dd8b38a323f3063406bb76af95ac192ce68`
- files: mount.js and viewer.css with LICENSE.zfb.txt (MIT, Copyright (c) 2026 Takeshi Takatsudo). Retain this notice alongside the browser files. The inventory and metadata stay outside the site.
- sync: in a clean disposable checkout at the pin run `npm ci --ignore-scripts`. From central run `node prototype/pcb/replay.mjs --zpg /absolute/path/to/checkout`. This packs twice, compares all seven files and validates the three committed views against independent compilations. See [review steps](prototype/pcb/README.md). No registry release or runtime source checkout.
