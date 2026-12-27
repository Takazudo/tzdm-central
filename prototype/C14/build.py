"""Regenerate C14 using the reviewed recipe, report and evidence interfaces."""

import json
import sys
from collections import Counter
from pathlib import Path

from prototype.C01.parts import API
from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog

from .hardware import Study
from .magnet import magnet
from .paths import bend, budget, fold, unison
from .surface import surface

ROOT = Path(__file__).parent
ENGINES = {66: fold, 67: unison, 68: bend, 69: magnet, 70: budget}


def construct(i):
    b = Study(i)
    surface(b)
    ENGINES[b.idx](b)
    if b.jobs["time", "nand"]:
        b.block(
            "time",
            "engine",
            "logic",
            "Resolve switching order",
            "5 V logic with grounded spare inputs",
            "Schmitt NAND gates and the assigned timing sections",
        )
        b.edge("rack", "time", "5V GND", "supply")
        b.edge(
            "path",
            "time",
            {66: "boundary states", 67: "capture and escape", 68: "direction or HOLD", 70: "ALOCK"}[
                b.idx
            ],
            "logic",
        )
        b.edge(
            "time",
            "path",
            {
                66: "offset enables or pulse",
                67: "capture decision",
                68: "switch enables",
                70: "priority complement",
            }[b.idx],
            "logic",
        )
    b.pack()
    boards = {"rack": "engine", "hands": "front", "send": "front", "path": "engine", "time": "engine"}
    return b, API["expand"](b.plan, boards, i["key"] + ".csv")


def current(b, pop):
    count = Counter()
    for line in pop["lines"]:
        count[line["mpn"]] += line["qty"]
    dual = sum(
        count[p] * a
        for p, a in [
            ("OPA4197IPWR", 6),
            ("OPA4191IPWR", 1),
            ("SSI2164S-TU", 8),
            ("TMUX6112PWR", 0.05),
            ("AD633ARZ", 6),
        ]
    )
    lamps = 2.31 * count["PTL30-10R0-103B2"]
    ref = (
        0.625 * count["PTL30-10R0-103B2"]
        + 1.25 * count["PTV09A-4225F-B103"]
        + 0.063 * count["PTV09A-4025F-B104"]
        + 1.5
    )
    logic = (
        (
            9
            + 0.54 * len(b.jobs["path", "cmp"])
            + 1.13 * bool(b.trigger)
            + 0.54 * count["2MS1T1B1M2QES-5"]
        )
        if b.logic
        else 0
    )
    processor = 4.5 * 45 / (11.3 * 0.8) + 3 if b.idx == 69 else 0
    plus = dual + lamps + ref + 1.2 + logic + processor + count["LM393BIPWR"] + 8
    minus = dual + 10
    b.number(
        "Dual supply packages",
        "Sum of package count × rail allowance",
        dual,
        "mA",
        "See engineering notes for unloaded allocations",
    )
    b.number(
        "All lamps",
        str(count["PTL30-10R0-103B2"]) + " × 2.31",
        lamps,
        "mA",
        "Full 5 V track allowance even for weighted lamps",
    )
    b.number(
        "Reference",
        "0.625 per fader + 1.25 per signed + 0.063 per plain + 1.5",
        ref,
        "mA",
        "Includes inverter, ladders, lifted comparisons and buffered targets. Screen below 10 mA",
    )
    b.number(
        "Logic",
        "9 + 0.54 per collector or lever + 1.13 per gate" if b.logic else "No 5 V regulator",
        logic,
        "mA",
        "Includes 7 mA overhead and 2 mA logic reserve if installed",
    )
    if processor:
        b.number(
            "Control processor feed",
            "4.5 × 45 / (11.3 × 0.8) + 3",
            processor,
            "mA",
            "45 mA total converter load ceiling with 3 mA rack reserve. Measure under maximum activity",
        )
    b.number(
        "Positive rail",
        f"{dual:g} + {lamps:g} + {ref:g} + 1.2 + {logic:g} + {processor:.3f} + {count['LM393BIPWR']} + 8",
        plus,
        "mA",
        "Packages, lamps, reference and IQ, logic, processor, comparators, general drive",
    )
    b.number("Negative rail", f"{dual:g} + 10", minus, "mA", "Sink and reference return reserve")
    b.number(
        "Hot margin",
        "96 − larger rail",
        96 - max(plus, minus),
        "mA",
        "Continuous estimate. Inrush, sustained faults and rail imbalance unqualified",
    )
    assert max(plus, minus) < 96 and ref < 10 and logic < 20, (b.ident["key"], plus, minus)


def record(i):
    from .studies import CASES, PATH

    b, out = construct(i)
    k = i["key"]
    purpose, behavior, topology, timing, start, simul, clip, off = PATH[b.idx]
    patch, change, risk, procedure, criterion = CASES[k]
    b.block("path", "engine", "mixed", purpose, behavior + " " + change, topology)
    p = out["population"]
    if b.idx == 69:
        procedure += (
            " Separately check a running BOOT-only press, RUN reset with BOOT held and a normal restart. "
            "Scope ARM, both tips, CONV, SYNC and both serial clocks across frame boundaries."
        )
        criterion += (
            " BOOT alone gives no mute guarantee. Require ARM ≤0.8 V through reset and BOOTSEL, "
            "both tips within 10 mV of zero after 2 ms on stable rails, and no rearm before verification. "
            "Reject wrong edge counts, nonpositive capture margin or a missed 100 µs frame."
        )
    if b.idx == 70:
        procedure += (
            " Check the missing-rail clamp polarity and current with both rails and with VEE missing."
        )
        criterion += (
            " Require reverse bias at −11.3 V and clamp conduction only on positive VEE excursions."
        )
        p_monitor = (
            "Instrument the status header with an isolated high-impedance probe. No installed meter."
        )
        start += " " + p_monitor
    for block in b.blocks:
        block["instances"] = [n["id"] for n in p["needs"] if n["block"] == block["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
    current(b, p)
    cpu = b.idx == 69
    states = {
        "timing": timing,
        "startup": start,
        "simultaneous": simul,
        "clipping": clip,
        "inactive": off,
        "reset": (
            "BOOT alone does not mute or clear the target. Mute downstream, assert RUN low to reset and "
            "verify ARM low. Hold BOOT through RUN release to request BOOTSEL. For playback release BOOT, "
            "reset again and discard targets. Require fresh checks before ARM and a low before any SNAP edge."
            if cpu
            else "Power cycle after discharge. No user reset. " + start
        ),
        "failure": risk + " On rail loss disregard outputs and mute downstream.",
        "recovery": "Remove the fault. Restart from discharged reservoirs. Verify references and a known patch after at least 0.5 s.",
        "impedance": "Keep raw tracks and cable feedback on front, threshold nodes, stores and virtual earths on engine. Only driven signals and defined logic cross.",
        "depth_with_cable": "10 mm shoulder and 12 mm stack. Plan 43.3 mm through plugged header and 53–58 mm with cable. Engagement and bend unverified.",
        "processing": (
            "RP2354B, internal flash and RAM. 48 MHz system, 36 MHz peripheral, 10 kHz frames. SPI0 RX GP0 and SCK GP2 at 18 MHz, CONV GP1. SPI1 TX GP11 and SCK GP10 at 4.5 MHz, SYNC GP3. ARM GP6. See P069 engineering schedule and service tests."
            if cpu
            else None
        ),
    }
    row = {
        "scope": "proposal",
        "version": 1,
        "key": k,
        "family": i["family"],
        "hold": True,
        "tests": "NOT RUN",
        "delta": i["delta"],
        "patch": patch,
        "controls": b.controls,
        "supplemental": [],
        "diagram": {"drawing": k + ".md", "blocks": b.blocks, "edges": b.edges},
        "behavior": states,
        "experiment": {"risk": risk, "procedure": procedure, "criterion": criterion},
        "population": p,
        "sources": out["sources"],
        "analysis": k + ".md",
        "calculations": b.math,
    }
    check_circuit(row, i)
    API["reconcile"](row, b.plan)
    return row, b.plan


# Keep report column order and the interface shape consistent with earlier circuit groups.
def report(row, title):

    k = row["key"]
    p = row["population"]
    d = row["diagram"]
    e = row["experiment"]
    flow = ["```mermaid", "flowchart LR"]
    for a in d["blocks"]:
        flow.append(f'  {a["id"]}["{a["board"]} · {a["id"]} · {a["domain"]}"]')
    for a in d["edges"]:
        flow.append(f'  {a["source"]} -->|"{a["signal"]} · {a["kind"]}"| {a["destination"]}')
    flow.append("```")
    errors = sorted(
        {
            (l["mpn"], g["field"], g["consequence"], g["resolve"])
            for l in p["lines"]
            for g in l["gaps"]
            if g["field"] != "assembly"
        }
    )
    return (
        "\n\n".join(
            [
                "# " + k + " · " + title,
                row["patch"],
                f"**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#{k[:4].lower()}) · [Grouped population]({k}-bom.md) · [Per-instance CSV]({k}.csv)",
                "## Playing states",
                d["blocks"][-1]["behavior"],
                table(
                    ["Condition", "Response"],
                    [(a.replace("_", " ").capitalize(), b) for a, b in row["behavior"].items() if b],
                ),
                "## Signal flow",
                d["blocks"][-1]["topology"],
                "\n".join(flow),
                table(
                    ["Block", "Purpose", "Topology", "Count"],
                    [(a["id"], a["purpose"], a["topology"], len(a["instances"])) for a in d["blocks"]],
                ),
                table(
                    ["Link", "Ends", "Contact order"],
                    [
                        (
                            a["id"],
                            a["first"] + " ↔ " + a["second"],
                            ", ".join(a["signals"] + ["NC"] * (3 - len(a["signals"]))),
                        )
                        for a in p["links"]
                    ],
                ),
                "## Surface and normals",
                "IDs preserve original labels. Short print aliases appear alongside them. Only centre clicks are signed. Switch legends are ordered open then grounded.",
                table(
                    [
                        "ID",
                        "Legend",
                        "Role",
                        "Priority",
                        "Function",
                        "Range",
                        "Normal",
                        "Load",
                        "Lamp or states",
                        "Part",
                    ],
                    [
                        [
                            c[x]
                            for x in (
                                "id",
                                "label",
                                "role",
                                "priority",
                                "function",
                                "range",
                                "normal",
                                "load",
                            )
                        ]
                        + [c["lamp"] or " → ".join(c["states"]) or "—", c["instance"]]
                        for c in row["controls"]
                    ],
                ),
                "## Transfer and limits",
                table(
                    ["Quantity", "Expression", "Result", "Conditions"],
                    [
                        (
                            m["subject"],
                            m["formula"],
                            str(m["result"]) + " " + m["units"],
                            m["assumptions"],
                        )
                        for m in row["calculations"]
                    ],
                ),
                "## Rejection experiment",
                e["risk"],
                e["procedure"],
                "Proposed pass condition. " + e["criterion"],
                "## Package audit",
                f"{p['fitted']} proposed fitted instances across {len(p['lines'])} groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.",
                table(
                    ["Instance", "Used sections", "Parked sections", "Bypass"],
                    [
                        [a["instance"]]
                        + [
                            " · ".join(s["slot"] + " " + s["function"] for s in a[t]) or "—"
                            for t in ("used", "unused")
                        ]
                        + [", ".join(a["bypass"])]
                        for a in p["channels"]
                    ],
                ),
                "## Open evidence",
                table(["MPN", "Field", "Consequence", "Next check"], errors),
                "## Outside the fitted total",
                table(
                    ["Category", "Item", "Qty"],
                    [(a["category"], a["description"], a["qty"]) for a in p["extras"]],
                ),
            ]
        )
        + "\n"
    )


def main(check):
    def save(file, text):
        path = ROOT / file
        if check:
            if path.read_bytes() != text.encode():
                raise ValueError(file + " drift")
        else:
            path.write_bytes(text.encode())

    rows, plans, manifest, summary = [], {}, {}, []
    names, identities = catalog()
    for key, i in identities.items():
        if i["circuit_group"] != "C14":
            continue
        row, plans[key] = record(i)
        rows.append(row)
        name = names[key[:4]]
        parts = {c: l for l in row["population"]["lines"] for c in l["controls"]}
        manifest[key] = [
            dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"])
            for c in row["controls"]
        ]
        save(key + ".csv", API["expanded_csv"](row))
        save(key + "-bom.md", API["table"](row))
        save(key + ".md", report(row, name))
        summary.append([f"[{key}]({key}.md)", name] + counts(row))
    for file, data in [("interfaces", manifest), ("records", rows), ("recipes", plans)]:
        save(file + ".json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    save(
        "README.md",
        """# Pitch, contours and shared modulation

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

"""
        + table(
            [
                "Study",
                "Name",
                "Front",
                "Fitted",
                "IC",
                "Used",
                "Parked",
                "Pairs",
                "Open",
                "Route",
                "+12",
                "−12",
            ],
            summary,
        )
        + """

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `surface.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C14.build --check
python3 -B -m prototype.C14.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C14
```
""",
    )
    print(len(rows), "versions,", sum(len(r["controls"]) for r in rows), "controls")


if __name__ == "__main__":
    main(sys.argv[1:] == ["--check"])
