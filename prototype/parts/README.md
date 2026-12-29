# Compare proposed parts

Which parts carry over when a player changes the function of an instrument? How much hand work and unresolved sourcing would a particular set involve? This register is a design comparison for **one instrument per selected study**. Physical development is on hold. Hardware tests are **NOT RUN**. No entry grants production, sourcing or substitution approval.

## Choose a set

Run from the repository root with Python 3.10 or newer. The checks use only the standard library and repository evidence.

```sh
python3 prototype/parts/test.py
python3 prototype/parts/test_export.py
python3 prototype/parts/check.py
python3 prototype/parts/check.py --select P001 P038-B:Play P130-A
python3 prototype/parts/check.py --select P001 P131-A P137-B:Play P139-Core P140-B
TMPDIR_PATH=$(mktemp -d /tmp/prototype-parts.XXXXXXXX)
python3 prototype/parts/check.py --export "$TMPDIR_PATH/bom"
python3 prototype/parts/verify_export.py "$TMPDIR_PATH/bom"
```

A bare study means Core. Omitting the layout chooses Compact for accounting convenience. This implies no judgement about reach, width or the eventual panel selection. Play and Compact share exactly one population. Repeated `--select` flags contribute to one set. A repeated study, even across flags or with a different layout or branch, fails. Compare competing options in separate calls. There is no default order across the collection.

The first example selects P001-Core Compact (172), P038-B Play (246) and P130-A Compact (227). The **645 proposed packages** cover 61 distinct full MPNs. Only AD633ARZ is absent from both central lists. Of the 645, the design proposals assign 162 standard, four Global Sourcing, zero consigned, one hand and 478 unresolved. **484** have at least one open field, including some with a proposed service. Forty finish items, 45 mechanical items and five leads are separate. All counts refer to these three choices only.

The second example selects 172, 226, 201, 256 and 360 proposed packages respectively. All **1,215** across 60 full MPNs need assembly confirmation. P137-B uses Play. To compare P139-A with P139-Core, replace P139-Core in a separate run.

`--select` emits JSON on stdout. Read `by_mpn` for demand by exact ordering string and `routes` for the individual supplier and package claims. Each contributing line retains its key, board, assembly rationale, logical IDs, controls, evidence IDs and exceptions. Resolve its evidence in `sources[key]`. Keep the original quantity for the grouped line. An expanded CSV already has one row per instance, so **never multiply rows by group_qty**. Keep sockets and their installed devices separate.

## From a candidate to a particular use

| Start here | How to read it |
| --- | --- |
| [Reuse](reuse.csv) | One row per manufacturer and complete MPN. Distinct studies count the union of Core, A and B. Branch-only counts studies using the device in A or B while their own Core lacks it. |
| [Candidate register](candidates.csv) | One row per literal manufacturer, MPN, suffix, package, supplier and order code. See [research and exceptions](research.md) before treating any two rows as interchangeable. The value, rating, tolerance and role shown are one keyed example. |
| [Where used](where-used.csv) | Each nonblank cell gives the quantity of that exact route in one proposal. Columns represent alternatives. Never total the entire matrix as demand. |
| [Versions](versions.csv) | Follow the CSV path or find the version key in the indicated source JSON. The digest covers the canonical circuit record, using the shared contract. Counts exclude extras. |
| [Open fields](gaps.csv) | Find the consequence, next check and affected versions by route. Multiple gaps can affect one package. The exported index resolves every gap to individual line IDs. |
| [Provider observations](access.csv) | Dated HTTP responses for the cited external documents and listings. Original evidence dates, locators and verdicts stay with the version. |

## Coverage for the site join

Read [versions.csv](versions.csv) by version key. `routes` counts distinct six-field identities per option. `lines` counts groups and `open_lines` counts groups with one or more gaps. `proposed` counts individual instances, `with_gaps` counts those with any gap once and `unresolved` counts those awaiting assembly decisions. All counts below describe coverage across alternatives.

| Options | Routes in union | Lines | Open lines | Proposed | With gaps | Unresolved assembly |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C01–C26 · 390 | 150 | 61,733 | 60,094 | 80,336 | 78,697 | 78,607 |
| C27 · 15 | 53 | 2,478 | 2,478 | 3,126 | 3,126 | 3,126 |
| C28 · 15 | 57 | 2,990 | 2,990 | 3,612 | 3,612 | 3,612 |
| C01–C28 · 420 | 150 | 67,201 | 65,562 | 87,074 | 85,435 | 85,345 |

The 30 additional options reuse 58 routes between them. Across all options, 8,745 IC packages account for 23,351 used and 4,568 parked slots. Among 120 distinct MPNs, 57 occur in both usage and inventory, 34 only in usage and 29 in neither. “New” is relative to those two lists. A repeated MPN does not establish identical terminals, conditions, service or purpose. A blank supplier code stays blank. The 150 literal routes include all package spellings and supplier differences.

## Integration and verification

Use a **new directory under a private parent outside all checkouts** for each export. It contains 420 standalone JSON and expanded CSV pairs and an `index.json` written last. An interrupted export without the index is incomplete. Add `--select` to include a selection in the index. Keep these private files out of Git and the site. Public version pages use the [site compiler’s source filter](../site/compiler.py) to suppress private paths and metadata-only links. The five small review tables are checked in. Refresh them with `--refresh` only after reviewing source changes. The dated access observations are independent inputs.

* `options[key].routes[route]` equals `candidates[route].where_used[key]`. Each side totals the physical ledger in its own direction. `by_mpn` lists the literal alternatives. Counts across unrelated options describe coverage only.
* A standalone JSON carries the complete circuit, including its separate quantities, instances, channels, bypass, mates, extras, controls, blocks and sources. `line_routes` joins each grouped line to the candidate. Resolve analysis and drawing paths in the named C owner directory. The CSV is a verified copy of that owner's expanded instance file.
* `checked` and `access` describe the original citation sweep. `owner_receipts[group][url]` preserves the [later observations](research.md#drum-and-rumble-follow-ups) in each owner’s format. `latest_receipt` bounds the dates. An HTTP response never resolves a qualification gap.
* Candidate evidence points to full source-record digests in `sources`. Local source IDs are scoped to a version. Resolve `gaps[id].occurrences[key]` against that version's line IDs. Preserve the field, consequence and proposed resolution even when another role has no gap.
* The checker validates the locked instrument register and all 28 proposal groups, including independent recipe reconstruction, source checks and exact CSV regeneration. A missing or changed population fails with its C owner. Correct that source before refreshing these tables. No D-group files, generated site content, inventory writes or release imports are required.

The verifier rebuilds the index from the checked repository evidence. It uses only the requested study, version and layout choices from the export to recalculate the selection. It compares every index section, checks each JSON digest against its source circuit and expands the JSON into every CSV column for comparison with both copies of the table. The corruption tests change one field at a time, including a line specification with a recomputed export digest. The fast tests exercise duplicate choices, false quantities, missing obligations, identity collisions, control mismatches, broken IC and connector accounting, missing evidence and a one-way usage link.
