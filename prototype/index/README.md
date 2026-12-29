# Prototype in the central site

The [family index](../../doc/src/content/docs/prototype/index.mdx) has 130 routes. Open a version with `/docs/prototype/p061/?variant=B&layout=Play&view=plugged`. Compare alternatives at one scale or select one version per study to calculate occupied HP, proposed fitted quantities and unresolved assembly. [First picks](../../doc/src/content/docs/prototype/first-picks/index.mdx) keeps the three shortlists separate. Never total all alternatives as a build.

## Update the collection

1. Verify the changed evidence and run `python3 prototype/shared/check.py --all` with the [pinned panel tools](../panel-tools/README.md). Run `python3 prototype/parts/check.py` and `python3 prototype/curation/check.py` for parts and editorial changes.
2. Run `python3 -B -m prototype.index.build --write` from the root. Review the MDX changes under Prototype and research/prototype-parts and the digest diff in downloads.sha256. Resolve unexpected changes at their source. Keep the site hook in the Prototype section with the other authored code.
3. Run `pnpm check`, `pnpm build`, `pnpm check:site`, `python3 -B -m prototype.index.build --check doc/dist`, `node prototype/index/navigation.mjs` and `node scripts/prototype-ui.mjs`. Set CHROMIUM to the Playwright Chromium executable when needed. Use the complete site workflow before integration.

## What the checks cover

The zfb hook runs the standard-library join in a temporary directory. The neutral config names the hook without importing host tools. The join verifies the circuit digest, roles, selected HP, narrower failures, exact candidate quantities and three set totals against the parts and curation records. The viewer projection produces one search index, a JSON and expanded CSV for each option, and bare, plugged, cut and scale drawings per arrangement. It withholds metadata-only source links. The six studies with shared timing or conversion procedures link directly to their own instructions. The four candidate tables give identity leads, cross-option quantities, gaps and recurrence. The full set of filenames and SHA-256 digests must match before copying to the build output. No new raw inputs go under doc/public.

The site check verifies all built downloads including the 50 mm print references, grouped and individual populations, source link policy and visible recommendations. The navigation test opens all 150 example links and changes each to both other versions. A line number belongs to one version. A named part search can carry across versions and report no matches. The separate full replay regenerates panel geometry and circuit obligations. Neither check establishes stock, service, measurements, safe operation or physical fit. All proposals remain on hold.

## Prototype panel viewer

[/docs/prototype/panels/](/docs/prototype/panels/) starts with 20 matching layouts. Scrolling within 600 px of the end appends another 20 or the remainder. Load more also works from the keyboard. The reviewed study count in `panels.tsx` guards the complete Core/A/B × Compact/Play collection. The browser test compares its ordered results to the generated catalog. The build joins the reviewed placements to a small table of profiles by role and MPN and mounting centres by HP. Only the projected fields go to `/prototype-data/fronts.json`. Its receipt is separate from the 3,905 existing downloads. The bare SVG is the original visual evidence. The nominal hardware pictures share the module viewer’s scale and controls. Moving parts illustrate one position. Check motion and plug envelopes on the individual proposal.

Each slot keeps its dimensions, caption, button and links. Only drawings within 400 px of the viewport or containing focus need live artwork. A tall or zoomed-out viewport can therefore mount more than three batches when needed. An observer watches the end marker. The scroll and resize fallback checks it once per animation frame. The list saves the first visible card and its offset, focused card, loaded count and horizontal pans in the history entry. A direct `front` wins over legacy `page` and returns to a centred card.

Run `python3 -B -m prototype.index.fronts` with the pinned panel tools to replay all adapter inputs, including supplemental controls and each layout’s study. When changing the source profiles, regenerate with `--write` before refreshing the site receipts. Run `node prototype/index/viewer.mjs` after building. Optional FRONT_CAPTURES points to an existing directory outside Git and FRONT_BASELINE to an original built doc/dist.
