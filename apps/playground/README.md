# Private Playground build

Use the root frozen install, Node 24 and pnpm 11.5.2. Set `ZIG` to the absolute
path of the verified Zig 0.14.1 binary from the site workflow. For tests,
install Playwright Chromium or set `CHROME` to a local Chromium executable.

| From the repository root | Result |
| --- | --- |
| `pnpm build:docs` or `pnpm build` | Existing Worker root in `doc/dist`, including the live docs island and audio pair |
| `pnpm --filter @tzdm/playground build` or `pnpm build:playground` | Private static root in `apps/playground/dist` and SHA-256 inventory on stdout |
| `python3 -m http.server 3000 --bind 127.0.0.1 --directory apps/playground/dist` | Local build receipt at `/playground/` |
| `pnpm test:packages` (also in `pnpm test:web`) | Import boundaries, repeat build, asset and Chromium checks |

The receipt compiles the 20 HP and 40 HP lessons at build time. It ships
only HTML, six original SVGs under `playground/panels/` checked against
contract pins, and a fresh `playground-audio/{engine.wasm,worklet.js}`.
It makes no audio requests. The SVG inputs come from `doc/public/panels`.
No docs build or UI is needed. An unexpected file or symlink blocks
replacement of an existing output tree. Inspect it before moving it aside.

## Handoff

- The app uses contracts, engine and web-audio through explicit exports.
  Web-audio uses engine and contracts. Engine uses contracts. Existing
  relative imports inside software stay compatible with the R02 island.
- B owns the future panels exports. E owns editor exports and its contracts
  and panels dependencies. Both private manifests reserve their package
  names and expose nothing yet. Coordinate new dependencies and lockfile
  edits through one writer.
- W owns the private shell. T owns eventual route composition, matching the
  audio pair as a unit and checking the composed publication allowlist.
  Until then the only public entry remains `/docs/playground/`.
