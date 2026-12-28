# Prototype in the central site

The [family index](../../doc/src/content/docs/prototype/index.mdx) has 130 routes. Open a version with `/docs/prototype/p061/?variant=B&layout=Play&view=plugged`. Compare alternatives at one scale or select one version per study to calculate occupied HP, proposed fitted quantities and unresolved assembly. [First picks](../../doc/src/content/docs/prototype/first-picks/index.mdx) keeps the three shortlists separate. Never total all alternatives as a build.

## Update the collection

1. Verify the changed evidence and run `python3 prototype/shared/check.py --all` with the [pinned panel tools](../panel-tools/README.md). Run `python3 prototype/parts/check.py` and `python3 prototype/curation/check.py` for parts and editorial changes.
2. Run `python3 -B -m prototype.index.build --write` from the root. Review the MDX changes under Prototype and research/prototype-parts and the digest diff in downloads.sha256. Resolve unexpected changes at their source. Keep the site hook in the Prototype section with the other authored code.
3. Run `pnpm check`, `pnpm build`, `pnpm check:site`, `python3 -B -m prototype.index.build --check doc/dist`, `node prototype/index/navigation.mjs` and `node scripts/prototype-ui.mjs`. Set CHROMIUM to the Playwright Chromium executable when needed. Use the complete site workflow before integration.

## What the checks cover

The zfb hook runs the standard-library join in a temporary directory. The neutral config names the hook without importing host tools. The join verifies the circuit digest, roles, selected HP, narrower failures, exact candidate quantities and three set totals against the parts and curation records. The viewer projection produces one search index, a JSON and expanded CSV for each option, and bare, plugged, cut and scale drawings per arrangement. It withholds metadata-only source links. The six studies with shared timing or conversion procedures link directly to their own instructions. The four candidate tables give identity leads, cross-option quantities, gaps and recurrence. The full set of filenames and SHA-256 digests must match before copying to the build output. No new raw inputs go under doc/public.

The site check verifies all built downloads including the 50 mm print references, grouped and individual populations, source link policy and visible recommendations. The navigation test opens all 150 example links and changes each to both other versions. A line number belongs to one version. A named part search can carry across versions and report no matches. The separate full replay regenerates panel geometry and circuit obligations. Neither check establishes stock, service, measurements, safe operation or physical fit. All proposals remain on hold.
