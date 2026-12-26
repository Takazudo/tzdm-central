# Shared parts and where they are used

Two separate things live in this folder:

1. **The current designs:** which module uses which part, and a check that the modules' copies of shared records match central. This part is below.
2. **Release data, version 1.0.0:** reviewed exports of released boards, [further down](#usage-100). Nothing has been imported yet.

| File | Purpose |
| --- | --- |
| `hub.json` | The fifteen modules, their repositories and the commit that the list was built from |
| `where-used.mjs` | Builds `usage.json` and the tables in `project/catalog.mdx` from the modules' inventories |
| `usage.json` | The generated list. Do not edit it |
| `footprints/`, `symbols/` | Master footprints and symbols of shared parts that need one. The modules' `library.py` copies them from here at a fixed commit |
| `central-parts.mjs` | Master copy of the check that runs in every module as `circuit/checks/central-parts.mjs` |

## Refresh the list after a module changes

1. Clone or fetch the module repositories side by side in one folder.
2. Set the new commits in `hub.json`.
3. Run `node catalog/where-used.mjs --update <folder>`. It reads each module at the commit in `hub.json`, not its working copy.
4. Run `node catalog/where-used.mjs --check` and review the difference.
5. Refresh the panel viewer: `python3 panels/export.py <folder>` ([panels/README.md](../panels/README.md#the-panel-viewer)).
6. Run the patches and commit their results: [signals/README.md](../signals/README.md#after-a-module-changes).
7. Run `pnpm test:contracts`. When OSC, AR, FOLD or a multiple changed, review the change and update its pins: [when inputs change](../software/contracts/README.md#when-inputs-change).

## Change a shared part

1. Change the record under `.claude/skills/component-*/`, then run `pnpm circuit:check` and `pnpm circuit:generate`. Merge.
2. In each module that uses the part, bring its copy to the same facts.
3. In the module, run `node circuit/checks/central-parts.mjs --update <central checkout>`. The checkout must be at the merged commit. The lock file `circuit/central-parts.json` gets the new commit and hashes.
4. A module that must differ lists the fact under `deviations` in the lock file, with a reason.

If `central-parts.mjs` itself changes, copy the file to every module unchanged.

## Usage 1.0.0

Use Node 24 and pnpm 11.5.2 in this checkout. Run `pnpm install --frozen-lockfile`, then `node catalog/test.mjs`. The importer runs offline. Copy catalog/ and use the pinned ajv dependency if validating elsewhere. Verify the merged tree and schema hash with Moya before A6.

AO exports one usage-v1.json per hardware/<variant>/usage/<board>/<revision>/<population>/ with the SHA-256 of the exact source BOM projection. The projection is a UTF-8 JSON array. Each row has only refdes, manufacturer, mpn, package and dnp. Use null for the three identity fields of an unresolved site. Retain the native BOM, transformation proof and independent reconciliation in AO. Pin the BOM URL and commit to a preceding source revision. Provide the later export hash and commit separately.

    node catalog/import.mjs EXPORT.json BOM.json EXPECTED_EXPORT_SHA256

Review every new part and unresolved ID. Run the same command with an existing destination directory as fourth argument to write a new digest-named immutable snapshot after part admission. The output includes the total and DNP counts. A mismatch reports e.g. `duplicate placement Takazudo/tzdm-ao/tzdm-ao-1u/main/r1/default/U1`. Never derive the expected digest from untrusted input.

Central assigns a stable lowercase slug in parts.json after evidence review. Compare normalized manufacturer, full orderable MPN or explicit alias and package option. Keep punctuation. Preserve the exact strings. A new supplier requires dated distributor evidence and a new snapshot. Check its ordering suffix, package, footprint, ratings and availability against the master. Keep substitution held unless approved. A changed master requires explicit review of historical references before acceptance. Unresolved IDs carry a blocking reason and source and cannot enter the master. Bench and assembly arrays contain dated evidence links, empty unless observed.

Register each new variant in modules.json and the project page. The registry URL is /docs/project/#<repository>. Use /docs/project/catalog/ until a reviewed part exists at /docs/project/catalog/#<id>. The schema lives at /usage-v1.json. Select only one reviewed digest per repository, variant, board and population. Replace that pointer in a reviewed PR after checking supersession and both usage directions. Roll back by reverting the selection, retaining immutable snapshots and receipts. C1 has no active selection. C2 owns first import and attestation. fixtures.mjs is synthetic and never selected.

Keep v1 semantics stable. Add optional fields in a reviewed minor schema and update consumers before export. Reject unknown versions or properties in this validator. Breaking changes require a new major path.

Use `project(snapshots, master)` in project.mjs to produce the body of project/catalog.mdx when C2 selects snapshots. Supply only reviewed {data, bom} objects, with bom as the original file bytes. An alternate has no fitted count. The renderer rejects overlapping active revisions and unresolved master records. Run `node scripts/synthetic.mjs` after installing Chromium with Playwright to exercise the isolated populated site, missing search result and bad-source diagnostic. The synthetic build uses the pinned local zfb binary in temporary storage.
