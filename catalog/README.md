# Usage 1.0.0

Use Node 24 and pnpm 11.5.2 in this checkout. Run `pnpm install --frozen-lockfile`, then `node catalog/test.mjs`. The importer runs offline. Copy catalog/ and use the pinned ajv dependency if validating elsewhere. Verify the merged tree and schema hash with Moya before A6.

AO exports one usage-v1.json per hardware/<variant>/usage/<board>/<revision>/<population>/ with the SHA-256 of the exact source BOM projection. The projection is a UTF-8 JSON array. Each row has only refdes, manufacturer, mpn, package and dnp. Use null for the three identity fields of an unresolved site. Retain the native BOM, transformation proof and independent reconciliation in AO. Pin the BOM URL and commit to a preceding source revision. Provide the later export hash and commit separately.

    node catalog/import.mjs EXPORT.json BOM.json EXPECTED_EXPORT_SHA256

Review every new part and unresolved ID. Run the same command with an existing destination directory as fourth argument to write a new digest-named immutable snapshot after part admission. The output includes the total and DNP counts. A mismatch reports e.g. `duplicate placement Takazudo/tzdm-ao/tzdm-ao-1u/main/r1/default/U1`. Never derive the expected digest from untrusted input.

Central assigns a stable lowercase slug in parts.json after evidence review. Compare normalized manufacturer, full orderable MPN or explicit alias and package option. Keep punctuation. Preserve the exact strings. A new supplier requires dated distributor evidence and a new snapshot. Check its ordering suffix, package, footprint, ratings and availability against the master. Keep substitution held unless approved. A changed master requires explicit review of historical references before acceptance. Unresolved IDs carry a blocking reason and source and cannot enter the master. Bench and assembly arrays contain dated evidence links, empty unless observed.

Register each new variant in modules.json and the project page. The registry URL is /docs/project/#<variant>. Use /docs/project/catalog/ until a reviewed part exists at /docs/project/catalog/#<id>. The schema lives at /usage-v1.json. Select only one reviewed digest per repository, variant, board and population. Replace that pointer in a reviewed PR after checking supersession and both usage directions. Roll back by reverting the selection, retaining immutable snapshots and receipts. C1 has no active selection. C2 owns first import and attestation. fixtures.mjs is synthetic and never selected.

Keep v1 semantics stable. Add optional fields in a reviewed minor schema and update consumers before export. Reject unknown versions or properties in this validator. Breaking changes require a new major path.

Use `project(snapshots, master)` in project.mjs to produce the body of project/catalog.mdx when C2 selects snapshots. Supply only reviewed {data, bom} objects, with bom as the original file bytes. An alternate has no fitted count. The renderer rejects overlapping active revisions and unresolved master records. Run `node scripts/synthetic.mjs` after installing Chromium with Playwright to exercise the isolated populated site, missing search result and bad-source diagnostic. The synthetic build uses the pinned local zfb binary in temporary storage.
