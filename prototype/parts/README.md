# Compare proposed parts

Which parts carry over when a player changes the function of an instrument? How much hand work and unresolved sourcing would a particular set involve? This register is a design comparison for **one instrument per selected study**. Physical development is on hold. Hardware tests are **NOT RUN**. No entry grants production, sourcing or substitution approval.

## Choose a set

Run from the repository root with Python 3.10 or newer. The checks use only the standard library and repository evidence.

```sh
python3 prototype/parts/test.py
python3 prototype/parts/test_export.py
python3 prototype/parts/check.py
python3 prototype/parts/check.py --select P001 P038-B:Play P130-A
python3 prototype/parts/check.py --export prototype/parts/out
python3 prototype/parts/verify_export.py prototype/parts/out
```

A bare study means Core. Omitting the layout chooses Compact for accounting convenience. This implies no judgement about reach, width or the eventual panel selection. Play and Compact share exactly one population. Repeated `--select` flags contribute to one set. A repeated study, even across flags or with a different layout or branch, fails. Compare competing options in separate calls. There is no default order across the collection.

The example selects P001-Core Compact (172), P038-B Play (246) and P130-A Compact (227). The **645 proposed packages** cover 61 distinct full MPNs. Only AD633ARZ is absent from both central lists. Of the 645, the design proposals assign 162 standard, four Global Sourcing, zero consigned, one hand and 478 unresolved. **484** have at least one open field, including some with a proposed service. Forty finish items, 45 mechanical items and five leads are separate. All counts refer to these three choices only.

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

**Coverage.** The 390 options contain 61,733 grouped lines representing 80,336 physical obligations. Among 120 distinct MPNs, 57 occur in both usage and inventory, 34 only in usage and 29 in neither. “New” is relative to those two lists. A repeated MPN does not establish identical terminals, conditions, service or purpose. A blank supplier code stays blank. The 150 literal routes include all package spellings and supplier differences.

## Integration and verification

Use a **new directory** for each export. It contains 390 standalone JSON and expanded CSV pairs and an `index.json` written last. An interrupted export without the index is incomplete. Add `--select` to include a selection in the index. The reproducible outputs under `out/` are ignored to avoid duplicating the 26 source groups in Git. The five small review tables are checked in. Refresh them with `--refresh` only after reviewing source changes. The dated access observations are independent inputs.

* `options[key].routes[route]` equals `candidates[route].where_used[key]`. Each side totals the physical ledger in its own direction. `by_mpn` lists the literal alternatives. Counts across unrelated options describe coverage only.
* A standalone JSON carries the complete circuit, including its separate quantities, instances, channels, bypass, mates, extras, controls, blocks and sources. `line_routes` joins each grouped line to the candidate. Resolve analysis and drawing paths in the named C owner directory. The CSV is a verified copy of that owner's expanded instance file.
* Candidate evidence points to full source-record digests in `sources`. Local source IDs are scoped to a version. Resolve `gaps[id].occurrences[key]` against that version's line IDs. Preserve the field, consequence and proposed resolution even when another role has no gap.
* The checker validates the locked instrument register and all 26 proposal groups, including independent recipe reconstruction, source checks and exact CSV regeneration. A missing or changed population fails with its C owner. Correct that source before refreshing these tables. No D-group files, generated site content, inventory writes or release imports are required.

The verifier rebuilds the index from the checked repository evidence. It uses only the requested study, version and layout choices from the export to recalculate the selection. It compares every index section, checks each JSON digest against its source circuit and expands the JSON into every CSV column for comparison with both copies of the table. The corruption tests change one field at a time, including a line specification with a recomputed export digest. The fast tests exercise duplicate choices, false quantities, missing obligations, identity collisions, control mismatches, broken IC and connector accounting, missing evidence and a one-way usage link.
