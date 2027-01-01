# tzdm · Takazudo Modular

**The first place to look for every tzdm module.** This repository holds what the fifteen modules share. Each module's own repository holds its circuit, board and instructions.

| Question | Page | On the site |
| --- | --- | --- |
| Which modules exist, and where are they? | [Modules](doc/src/content/docs/project/index.mdx) | [Open](https://tzdm.zudolab.dev/docs/project/) |
| Which part to use, and who uses it? | [Shared parts](doc/src/content/docs/project/catalog.mdx) | [Open](https://tzdm.zudolab.dev/docs/project/catalog/) |
| Which parts are scarce or soldered by hand? | [Hand-soldered parts](doc/src/content/docs/project/hand-parts.mdx) | [Open](https://tzdm.zudolab.dev/docs/project/hand-parts/) |
| How do other modules solve this circuit problem? | [Shared circuits](doc/src/content/docs/architecture/shared-circuits.mdx) | [Open](https://tzdm.zudolab.dev/docs/architecture/shared-circuits/) |
| How large may a board be? | [Dimensions](doc/src/content/docs/architecture/dimensions.mdx) | [Open](https://tzdm.zudolab.dev/docs/architecture/dimensions/) |
| How does a panel look, and what is it made of? | [Panel style guide](doc/src/content/docs/architecture/panels.mdx), [generator](panels/README.md) | [Open](https://tzdm.zudolab.dev/docs/architecture/panels/) |
| Which rules apply to every module? | [Common rules](doc/src/content/docs/architecture/rules.mdx) | [Open](https://tzdm.zudolab.dev/docs/architecture/rules/) |
| Which mistakes were made already? | [Design practice](doc/src/content/docs/architecture/design-practice.mdx) | [Open](https://tzdm.zudolab.dev/docs/architecture/design-practice/) |
| How is a module made or changed? | [Develop a module](doc/src/content/docs/project/develop-a-module.mdx) | [Open](https://tzdm.zudolab.dev/docs/project/develop-a-module/) |
| Do the modules work together? | [Signals between modules](doc/src/content/docs/verification/signals.mdx) | [Open](https://tzdm.zudolab.dev/docs/verification/signals/) |
| What must be measured before an order? | [Holds](doc/src/content/docs/verification/holds.mdx), [bench tests](doc/src/content/docs/verification/bench.mdx) | [Open](https://tzdm.zudolab.dev/docs/verification/holds/) |

All fifteen designs are complete as digital designs. No hardware has been ordered, built or measured. See the [next actions](doc/src/content/docs/project/next-actions.mdx), the [guide to the parts list](catalog/README.md), the [history](doc/src/content/docs/research/index.mdx) and the [deployment runbook](DEPLOY.md).

A circuit-development project documented with [zudo-circuit-doc](https://github.com/Takazudo/zudo-circuit-doc) on top of [zudo-doc](https://github.com/zudolab/zudo-doc).

It keeps two kinds of knowledge side by side:

- **Authored documentation** under `doc/src/content/docs/`: the project brief, architecture, research, decisions, verification plans and the next-actions handoff.
- **Exact-component evidence** under `.claude/skills/`: one owner bundle per exact component, with sources, facts, verdicts, coverage and pin maps. The component pages under `/docs/components/` are generated from it and never edited by hand.

For the proposed standalone Playground, see the [software roadmap, interaction tests and implementation prompts](software/roadmap/README.md).

## Commands

| Command | What it does |
| --- | --- |
| `pnpm install` | Install dependencies |
| `pnpm dev` | Dev server, regenerating component pages as evidence changes |
| `pnpm build` | Publish selected models, generate component pages and build the site with the [Playground Wasm toolchain](software/engine/README.md#build-and-verify) |
| `pnpm check` | Validate evidence, check generated output is current, type-check the site |
| `pnpm test:contracts` | Verify [software panel bindings and saved patches](software/contracts/README.md) against the pinned designs |
| `pnpm test:dsp` | Check [OSC, AR and FOLD](software/dsp/README.md) in native C++17 and fresh WebAssembly builds |
| `pnpm test:engine` | Check the [patch graph, edit and event timing](software/engine/README.md) in native C++17 and fresh WebAssembly builds |
| `pnpm test:web` | Exercise the [rack audio boundary](software/web/README.md) offline and in a local Chromium AudioWorklet |
| `pnpm check:site` | Post-build checks: references, publication scope, links |
| `pnpm circuit:check` | Validate the component evidence (offline) |
| `pnpm circuit:generate` | Regenerate the component pages and the preflight report |
| `pnpm circuit:doctor` | Report required and optional tools |
| `pnpm previews:generate` | Render footprint previews (optional; needs Docker) |

Agent-facing commands (new component bundles, online source refresh) are listed in [circuit/WORKFLOW.md](circuit/WORKFLOW.md).

## Tool requirements

| Tool | Required | Used for |
| --- | --- | --- |
| Node.js 24 LTS | Yes | Everything |
| pnpm 11 (via corepack) | Yes | Install and scripts |
| Python ≥3.10 | Yes | Evidence validation (standard library only) |
| git | Yes | History and review diffs |
| C++17 compiler and LLVM Clang with wasm-ld or Zig 0.14.1 | For DSP, engine and web checks | Build the native and Wasm tests |
| Docker with the pinned KiCad image | No | Footprint previews |
| Chromium | For browser and web checks | Playwright Chromium or a local `CHROME` executable |
| Network | No | Downloading sources and assets only; the build is offline |
| easyeda2kicad | No | Importing CAD assets for LCSC-listed parts |

## Package versions

Both `@takazudo/zudo-circuit-doc` and `create-zudo-circuit-doc` are published on npm. This project depends on `@takazudo/zudo-circuit-doc` through the version range in `package.json`. To upgrade, raise that range and run `pnpm install`.

## Prototype

[Start with a playing gesture](doc/src/content/docs/prototype/first-picks/index.mdx) or open `/docs/prototype/` after the standard site build. The 170 proposals cover 510 independent versions and 1,020 fronts. Their complete proposed populations and [candidate research](doc/src/content/docs/research/prototype-parts/index.mdx) stay separate from module usage and release data. Physical development remains on hold.

The [site projection](prototype/index/README.md) joins the reviewed records during the build. Run `python3 -B -m prototype.index.build --check doc/dist` and `node scripts/prototype-ui.mjs` on the built site. The full panel replay needs the [pinned panel tools](prototype/panel-tools/README.md).
