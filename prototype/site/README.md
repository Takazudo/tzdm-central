# Compare proposed instruments in Graphite

The viewer uses the same fixed-target island as PanelViewer. The prototype files alone register no live routes. All widths describe proposed 3U fronts. Hand, print and hardware tests remain open. Hem retains the original handoff timing and count requirement. A single NEXT wire cannot produce two rising edges at the same instant.

## Run the pilot

Use the [panel prerequisites](../panel-tools/README.md#first-run), Node 24, pnpm 11.5.2, the verified Zig 0.14.1 from the site workflow and Chromium. Set `CHROMIUM` for a different executable path. After `pnpm install --frozen-lockfile` in the checkout, run either entry point.

```sh
python3 prototype/site/preview.py --pilots
node scripts/prototype-ui.mjs --pilots
```

The second command runs the first when no build is supplied. The preview copies tracked working files plus new viewer sources into a fresh external directory. It installs from the frozen offline store, registers the viewer there, validates the two groups, builds the whole site and runs publication, strict link, export and Chromium checks. Git history is absent from this copy. An asset viewer diagnostic about missing Git metadata is expected.

Use `--out NEW_DIRECTORY` with Python to keep the disposable copy outside the checkout. Repeat only the browser test with `node scripts/prototype-ui.mjs --pilots --dist NEW_DIRECTORY/doc/dist`. Set `PROTOTYPE_CAPTURES` to a fresh external directory to retain screenshots for local review. The loopback server and the in-browser reference rail exist only during the tests.

For a focused retest of a retained pilot build, run the following commands from the checkout.

```sh
node scripts/prototype-ui.mjs --pilots --dist NEW_DIRECTORY/doc/dist --regressionsOnly
python3 -m prototype.site.mutations NEW_DIRECTORY/doc/dist
```

The browser measures the selected front, keyboard focus, history and a failed drawing request at 390, 800, 801 and 1440 px in both themes. It also resizes live comparisons across the 800 px breakpoint in both directions, narrows them to phone width and checks that browsing back to Core keeps the chosen report. The Python test changes individual fields in a temporary copy. The checker compares each CSV instance with its circuit need and line, verifies architecture and recommendations against the authored documents, and checks the drawings against the original files, millimetre dimensions and print ruler.

## Integration contract

Use a clean staging tree for generation. The following steps are for the complete collection. Do not publish a pilot build.

1. Apply `prototype.site.register.register(doc)` once to a fresh copy of the doc directory. It inserts the Project child immediately after Panel viewer, the fixed-target island and the stylesheet import. Review those three changes when incorporating them into the central site.
2. Call `keys = prototype.site.compiler.compile_site(doc)` from the project root. The default requires the 26 complete group pairs. The two workers call the shared group and domain checks in study order. The compiler fails on missing input or an existing output directory. It writes only `doc/src/content/docs/prototype/` and `doc/public/prototype-data/`.
3. Review the generated downloads. `prototype.site.register.register_assets(doc, keys)` constructs exact publication entries with reasons in the staging tree. Unexpected files fail the check. Preserve existing entries. Publish only reviewed documentation. No private coverage summaries are used.
4. Build with the root scripts, run `pnpm check:site`, then call `prototype.site.check.check_outputs(doc / "dist", keys)`. Run `node scripts/prototype-ui.mjs` against the complete default dist. Recheck build time and publication volume on all groups before integrating with continuous checks.

`doc` is a Python Path. The compiler reads the validated version records, original front guides and reviewed SVGs. The opening paragraphs before the first comparison heading supply playing advice. A Curation paragraph wins over the first paragraph. Use the complete editorial decisions and candidate catalog when they are available. The pilot never infers part equivalence, stock, board fit or experimental results.

## Addresses and quantities

- The index at `/docs/prototype/` reads only `/prototype-data/index.json`. Entries use dictionary offsets for part searches. The filter keys are `q`, `family`, `hp`, `component`, `assembly` and `hold`. HP matches either candidate. Sorting by HP or fitted quantity uses the lowest matching version per study.
- Try `/docs/prototype/p106/?variant=A&layout=Play&compare=variants&view=plugged&scale=4`. Defaults are Core, the preferred front, both layouts, bare artwork and 3.1 px/mm. All members of a comparison share the scale. The print link opens an independent millimetre SVG. Print at 100% and verify the 50 mm reference before assessing reach.
- The active detail loads one version JSON. Its grouped lines retain needs, instance IDs, channels, source verdicts and gaps. The separate CSV carries one row per fitted instance with links by source ID. Missing primary links retain their UNSOURCED status. Every study page also provides plain HTML guidance and direct links to all three versions and six fronts.
- A set such as `?set=P001-A-Play,P106-Core-Compact` records one version and layout per study in the address. A later choice replaces the previous one. Back and Forward keep the latest set in this tab, including a cleared set. A new shared link supplies its own selection. Browsers that block session storage fall back to the selection in each address. The example gives 30 HP and 412 proposed fitted parts. Set exports describe the chosen configurations. Fitted totals exclude extras, finishes and alternatives. MPN and supplier-code searches identify potential reuse only.

## Pilot measurements

At `f65a225` the 30 reviewed versions yielded 10 detail routes and one index. The 301 downloads occupied 44,807,074 bytes before compression. The browser requested only the 65,500-byte search dictionary and index from that directory on entry. The largest single version JSON was 320,948 bytes. The 240 SVGs account for 35,436,398 bytes and stay external. The complete pilot build produced 126 pages. These counts cover two families. Measure the full collection separately.

The export check at `3a46558` found 4,411 grouped lines and 6,437 fitted instances across mutually exclusive options. It rejected altered copies with a changed assembly count, swapped instance identifier, missing physical hold and incorrect height. The real checkout refused pilot output. These checks concern document consistency only.
