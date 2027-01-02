# Panel build input

Use `manifest({ variants, registry, descriptor })` from `@tzdm/panels/manifest` at build time. Supply the contract variant table, v3 registry and public v3 descriptor. The result is a deeply frozen version 1 index. Serialize it for clients. Only ship assets approved for the consuming build.

Look up a face by variant ID. Its asset is a source path and SHA-256. All centres and hit widths and heights are in front-view mm from the top left. A slider moves 30 mm inside a 38 mm window. Angles are clockwise from vertical. Travel follows the existing software convention. Unknown switch angles remain unset. No measured calibration profile is available.

Start with every part disabled. Select a capability by registry code, require an exact match on **all five** tuple fields, then require the requested target flag. Missing tuples and targets stay disabled. Overlay the capability's part record by ref. Only enabled parts have a host group and zero-based slot. A port's spec gives the digital direction and input normal. A physical jack record is separate. Fixed values remain visible. Rack and MetaModule flags denote existing FOLD adapter mappings only. Physical MULT banks are recorded even on unavailable faces.

## Review a refresh

After separate hardware review, follow the catalog refresh and panel export procedures. Verify the owner commit, boards, generator, jack records and SVG changes. Run the following from the repository root on both revisions to compare the full candidate and per-face hashes. Redirect output outside the checkout for review.

```sh
node --input-type=module <<'JS'
import { variants } from './software/contracts/variants.mjs'
import { registry } from './software/contracts/registry-v3.mjs'
import { descriptor } from './software/contracts/rack-v3.mjs'
import { project, fingerprints } from './software/panels/manifest.mjs'
const candidate = project({ variants, registry, descriptor })
console.log(JSON.stringify(candidate, null, 2))
console.error(JSON.stringify(fingerprints(candidate), null, 2))
JS
```

`project` is for inspection only. It performs joins without accepting the resulting hashes. Review each changed part, slot, direction and normal. Keep earlier tuples and replay fixtures. Update support and migration notes for behavior changes. Advance only approved rows of `reviewed.json`. Never regenerate pins just to pass a check.

Run `node catalog/where-used.mjs --check`, `python3 panels/export.py --check`, `python3 signals/run.py --check`, `pnpm test:contracts`, `pnpm test:dsp`, `pnpm test:engine`, `pnpm test:web`, `node software/adapters/rack/art.mjs` and `node software/adapters/metamodule/art.mjs`. Run the full site verification and synthetic tests on the committed checkout with CI's Zig and Chromium. Check rendered movement again when changing a renderer.
