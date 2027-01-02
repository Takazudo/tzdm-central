# Prototype data contract v1

A study has three independent instruments to compare, Core, A and B. Each has one proposed circuit and two proposed fronts, Compact and Play. **Physical development is on hold.** A structural pass gives no evidence of performance, fit, supply or release readiness. This directory is outside the documentation build.

## Offline use

Run from the repository root with Python 3.10 or newer. The shared code uses the standard library. Domain validators can require the pinned project tools.

```sh
python3 prototype/shared/check.py --self-test
python3 prototype/shared/check.py --circuit C01
python3 prototype/shared/check.py --design D01
python3 prototype/shared/check.py --all
python3 prototype/shared/check.py --export "$PRIVATE_DIR/coverage.json"
python3 prototype/shared/check.py --self-test --export "$PRIVATE_DIR/synthetic.json"
```

Set `PRIVATE_DIR` to an existing private directory outside any checkout. Exports create a new file with mode 0600 and refuse existing destinations. Keep exports out of Git and published assets.

* Self-test uses disposable synthetic objects for **every** version. It works before any groups or tools arrive. Even the “passing” coordinates, circuits, gaps, URLs and counts there are artificial. Fixture output is for adapter testing only.
* A circuit run requires one whole group. A design run also checks the matching circuit group. Each prints PARTIAL and cannot export. Missing groups, plugins or evidence are failures.
* Full mode and export without a mode require **all 52 pairs**. There is no discovery, fixture fallback or subset switch in full mode. Both work from the same validated records. A failure exits nonzero.

## PCB tiles

Groups B29 to B34 hold small routed tiles for part of each quantizer circuit, P141 to P170. The [tile tool](board-tools/README.md) draws them from the fitted CSV of the matching C group and checks them on their own. They are drawings, not evidence, so `shared/check.py` does not read them.

## Stable identity

[The instrument register](shared/instruments.jsonl) contains one record per instrument. Family keys are lower-case slugs. Each record gives the full Core IDs and two independent lists of additions and removals. Use `catalog()` from [contract.py](shared/contract.py) to get names by study and 780 expanded identities by key. The register is byte-locked. A deliberate change needs a reviewed update to the lock and downstream consumers. Write UTF-8 with LF endings.

The 260 studies span 45 families. The checker protects two historical prefixes as well as the whole file. These cumulative figures describe identities and test fixtures only. They establish neither proposal coverage nor real BOM quantities.

| Through | Bytes | Options | Stable controls | Fronts | Synthetic fitted instances |
| --- | ---: | ---: | ---: | ---: | ---: |
| P140 | 32,502 | 420 | 5,086 | 840 | 7,186 |
| P170 | 38,819 | 510 | 5,917 | 1,020 | 8,467 |
| P260 | 57,385 | 780 | 8,185 | 1,560 | 12,085 |

P131–P138 belong to `drum-circuits` and P139–P140 to `kick-rumble`. P141–P150 are `scale-quantizers`, P151–P155 `chord-quantizers`, P156–P160 `quantized-melody`, P161–P165 `time-quantizers` and P166–P170 `quantized-control`. Groups 27 to 34 add 131, 192, 142, 145, 140, 147, 126 and 131 stable controls. The next three ranges each add 30 studies. [Resonators](https://github.com/Takazudo/tzdm-central/issues/318) occupy groups 35–40, [effects](https://github.com/Takazudo/tzdm-central/issues/317) groups 41–46 and [DSP instruments and utilities](https://github.com/Takazudo/tzdm-central/issues/316) groups 47–52. Each version still needs its own patch, signal path and proposed test.

A key such as `P001-A` scopes its control IDs. The first character supplies the immutable role, the rest the original legend.

| Prefix | Role | Required meaning |
| --- | --- | --- |
| s | unipolar fader | Lamp behavior and positive direction |
| k | continuous | No centre detent |
| b | centre click | True signed zero |
| t | two-state toggle | Two distinct state descriptions in physical order after Unicode NFKC, case folding and whitespace normalization |
| i | input | Incoming signal, range, load and unpatched normal |
| o | output | Outgoing signal, range, load and inactive state |

The circuit manifest maps each ID to its printed `label`, canonical `role`, optional local `role_alias`, function, priority, range, normal, load, states, lamp, centre zero, block and physical instance. Give a reason for a changed legend or alias. Keep the original ID and direction. For example, the TIE1 switch of P001-A keeps `tTIE1` even with a shorter printed legend. Never use an alias to hide a removed input. Additional controls or indicators need `extra-` IDs in `supplemental`, a reason and a role of indicator, button, selector or trim. They join to the same population and placement checks.

| Study | A relative to Core | B relative to Core |
| --- | --- | --- |
| P001 | Four tie switches | Start, one-shot switch and done pulse |
| P061 | Last stroke output and clear input | Stillness gate and dwell time |
| P106 | Freeze input | Rank output |
| P130 | One-pass input | Reverse switch |

P021-B divides WINDOW into WINA and WINB. P055-B replaces PACE with HI and LO. P059-B splits OPEN into RATE and SPAN. P069-B replaces PULL with UP and DOWN. P080-B splits CLAP into L and R and adds PAN. Each removal applies only to that version.

## Ownership and files

For study number *n* the two-digit group number is `1 + (n - 1) // 5`. The following paths are relative to `prototype/`. The groups run from C01/D01 for P001–P005 through C52/D52 for P256–P260. Each group owns its own directory and `records.json` array of exactly 15 independent records. Order on disk is free. The join uses study order then Core, A and B. A group contains its own nonempty supporting files. Use relative slash paths with letters, digits, underscores, dots and hyphens, without symlinks or traversal.

[The executable schema](shared/schema.py) defines all required JSON fields and enums. No additional properties, duplicate keys, blank strings, non-finite numbers or boolean quantities. A nullable field must be present with a value or JSON null. Use empty arrays for inapplicable lists. Real groups require `scope: "proposal"`. Self-test requires `scope: "fixture"` and preserves it through index and export. All records carry integer `version: 1`, `hold: true`, `tests: "NOT RUN"`, key and family. New wire fields need a coordinated contract change. Put domain-specific working data in sibling files.

### Circuit group

* Provide a `Circuit` per version. Copy the identity's exact `delta` including order. Core has two empty arrays. Start from a patch and specify operating states, transitions, calculations with units and assumptions, the greatest risk and a falsifiable test. Link the detailed report through `analysis`. Include rail budgets, conditioning, timing limits, error bounds, processing requirements when relevant, rejected alternatives and unresolved questions there.
* The `Diagram` connects named terminals of physical blocks with directed signals and domains. Supply the labelled drawing path. Each block lists its own physical obligations. A separate `population.needs` ledger assigns one ID per physical instance to its home block. A shared package belongs to one block, even when other blocks use its channels. Draw those paths too. Record the two or three board roles, cable and depth uncertainty, impedance boundaries and all power and signal crossings. Each crossing names a link with two distinct mate instances and exactly the signals carried.
* Expand each variant separately for one instrument. Every grouped line lists instance IDs, front control IDs and a quantity equal to the instance count. Group only identical parts of the same physical kind. Separate different front roles. An IC has one slot per used or parked channel, an explicit function or unused state per slot and individually allocated bypass passives. Count sockets and installed devices separately. Keep DNP, alternatives, finish, mechanical items and leads out of fitted totals. The expanded CSV path must have at least `instance,line` columns with one row per fitted instance. Include the detailed standalone BOM columns for readers.
* Follow [Workflow A](../circuit/WORKFLOW.md) and the [component candidate template](../circuit/templates/project-docs/research/component-candidate.mdx). Preserve exact manufacturer, MPN, package, suffix, supplier, code, rating and conditions. Cite source IDs resolved to URLs, revision, locator, ISO date and verdict. Keep manufacturer evidence and supplier identity separate. Give explicit gaps by field with consequence and resolution, including any null identity fields or unresolved assembly route. Record how an unavailable source was investigated. A gap never excuses an uncounted function. No proposed population changes the installed catalog.

### Design group

* Bind each `Design` to its accepted `Circuit` using `contract.digest(circuit)` over parsed JSON. This is SHA-256 of UTF-8 JSON with sorted object keys, unescaped Unicode, no spaces between tokens and original array order. Use Python's serializer for number spelling. Renew after reviewing any circuit change.
* Use millimetres from the top left, rightward x, downward y, clockwise rotation in degrees. Place every stable and supplemental control once in each layout. Both use the same proposed population. A substitution needs separate reconciliation and a reviewed extension before use.
* Provide gesture, reach, grouping, cable path, rejection test and comparison, with separate bare print, cutout, plugged and scale-print files for each layout. `visual_evidence` points to bare print. Supply the full width search as `width_history`, including the lower bound, intervening rejections, width sources and any odd-width checks. At least one narrower failed trial must show a limiting pair below its required clearance. A passing candidate has zero generator errors. Select the smaller HP or justify the tie.
* The mandatory numeric margin names are `print`, `feature`, `body`, `plug`, `screw` and `reach`. Report actual and required distances or residual clearances in mm with the limiting pair and basis. Minimum print clearance is 0.6 mm and minimum feature 0.15 mm. Geometry checks here catch identical, translated and axis-rescaled copies. Detailed panel generation, tolerances, travel, cable and finger tests and meaningful design differences need the panel validator and independent visual review.

## Validator and consumer API

The checker loads `circuit-tools/validate.py` and then, for a design, `panel-tools/validate.py` by fixed path. Each trusted tool exposes the following offline entry point. Use repository-root imports and resolve tool-local resources from `__file__`.

```python
from pathlib import Path
from prototype.shared.schema import Circuit, Design

def validate_group(directory: Path, circuits: list[Circuit], designs: list[Design]) -> None:
    # Call domain validators here. Report the version, failing item and reason.
    raise NotImplementedError("Replace with the domain checks")
```

The directory is the relevant C or D folder. Circuits are always supplied in canonical order. Designs are empty for the circuit validator and in matching order for the panel validator. Validate the underlying evidence, generated outputs and local exceptions. Raise `ValueError` for violations and return `None` on success. Do not exit, mutate files, fetch data or assume another group exists. Plugins receive copies and cannot alter the export by editing their arguments. The shared checks are structural. They cannot establish that the underlying topology, ratings, measurements or claims are correct.

[groups.py](shared/groups.py) exposes `load_group(root, catalog(), "D01")` and `load_all(root, catalog())`, with `root` the absolute path to this directory. Both return index entries and normalized coverage rows. Circuit-only validation returns two empty lists. `IndexEntry` gives the study route, version key, groups, family, selected HP, fitted count and number of open lines. Load the original C/D records by key for details. The private summary uses stable controls only, retains fitted counts and includes both candidates. Supplemental controls, aliases, complete gap details and non-fitted obligations remain in the richer records. Never use this projection as a purchase list or evidence of completed hardware.
