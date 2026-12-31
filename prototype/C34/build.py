"""Regenerate group 34. Run from the repository root: python3 -B -m prototype.C34.build [--check]"""

import json
import sys
from collections import Counter
from pathlib import Path

from prototype.C01.parts import API
from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from .engines import ENGINES
from .hardware import Study
from .studies import CASES, PATH, PROCESS, STATES
from .surface import surface

ROOT = Path(__file__).resolve().parent
BOARD = dict(rack="engine", hands="front", send="front", path="engine", brain="engine", time="engine")
TIME = {
    "A": ("Turn the bar into a dot", "Six small rules, one per rung, all alike", "Two NAND and three AND packages, no clock"),
    "B": ("Hold the picture", "While LATCH is high the outputs of the latch do not follow", "One Schmitt inverter section and one octal latch"),
}


def construct(ident):
    b = Study(ident)
    surface(b)
    ENGINES[b.idx](b)
    if any(block == "time" for block, _ in b.jobs):
        b.block("time", "engine", "logic", *TIME[b.v])
        b.edge("rack", "time", "5V GND", "supply")
        b.edge("path", "time", "ON1…ON6" + (" TOPB BOTTOMB" if b.v == "A" else ""), "5 V state")
    b.pack()
    return b, API["expand"](b.plan, BOARD, ident["key"] + ".csv")


def current(b, pop):
    n = Counter()
    for line in pop["lines"]:
        n[line["mpn"]] += line["qty"]
    both = 6 * n["OPA4197IPWR"] + 8 * n["SSI2164S-TU"] + 0.05 * n["TMUX6112PWR"]
    faders, pots, signed = n["PTL30-10R0-103B2"], n["PTV09A-4025F-B104"], n["PTV09A-4225F-B103"]
    lamps = 2.31 * faders
    ref = 0.625 * faders + 0.063 * pots + 1.25 * signed + 2.5
    tens = {i for line in pop["lines"] if line["mpn"] == "RC0603FR-0710KL" for i in line["instances"]}
    pulls = sum(x["id"] in tens and x["terminals"].startswith(("5V to", "+5 V to")) for x in pop["needs"])
    logic = 9 + 0.54 * pulls if b.need_5v else 0
    cpu = 4.5 * 45 / (11.3 * 0.8) + 3 if b.digital else 0
    compare = n["LM393BIPWR"]
    plus = both + lamps + ref + 1.2 + logic + cpu + compare + 6
    minus = both + 1.25 * signed + 8
    b.number("Packages on both rails", f"6 × {n['OPA4197IPWR']} + 8 × {n['SSI2164S-TU']} + 0.05 × {n['TMUX6112PWR']}",
             both, "mA", "Quad op amps at 1.5 mA per section, gain cells at their maximum, switches")
    if faders:
        b.number("Fader lamps", f"{faders} × 2.31", lamps, "mA", "All levers at the top")
    b.number("Reference load", f"0.625 × {faders} + 0.063 × {pots} + 1.25 × {signed} + 2.5", ref, "mA",
             "Tracks 20% low, dividers, inverter. The REF5050 may give 10 mA")
    if logic:
        b.number("5 V load", f"9 + 0.54 × {pulls}", logic, "mA",
                 "Regulator, logic and every 10 kΩ pull-up low at once")
    if cpu:
        b.number("Processor feed from +12 V", "4.5 × 45/(11.3 × 0.8) + 3", cpu, "mA",
                 "45 mA at the converter output for processor and converters, 80% efficiency, 3 mA reserve")
    b.number("Positive rail", f"{both:.2f} + {lamps:.2f} + {ref:.2f} + 1.2 + {logic:.2f} + {cpu:.2f} + {compare} + 6",
             plus, "mA", "Everything above plus reference chip, comparators and 6 mA for cables")
    b.number("Negative rail", f"{both:.2f} + 1.25 × {signed} + 8", minus, "mA", "Packages, negative track end, cables")
    b.number("Margin on the worse rail", "96 − rail", 96 - max(plus, minus), "mA",
             "96 mA is 80% of the PTC hold current at 50 °C. Start-up current is not included")
    assert max(plus, minus) < 96 and ref < 10 and logic < 20, (b.ident["key"], plus, minus, ref, logic)


def record(ident):
    b, out = construct(ident)
    key, pop = ident["key"], out["population"]
    purpose, behavior, topology, processor = PATH[b.idx]
    patch, change, risk, procedure, criterion = CASES[key]
    b.block("path", "engine", "analog" if b.digital else "mixed", purpose, behavior, topology)
    if processor:
        b.block("brain", "engine", "mixed", *processor)
    for block in b.blocks:
        block["instances"] = [n["id"] for n in pop["needs"] if n["block"] == block["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
        if c["role"] == "input":
            assert c["normal"] == out["normals"][c["id"]], c["id"]
    current(b, pop)
    behavior = dict(
        STATES[b.idx],
        failure=risk + (" A stopped processor leaves the last voltage at the output." if b.digital else ""),
        recovery="Cut the power for a second. Outputs are safe to patch while the rails come up."
                 if b.digital else "Remove the fault. Nothing is stored, so the gates are right again at once.",
        impedance="Sources up to 1 kΩ. Pitch sources up to 100 Ω, because 1 kΩ into 1 MΩ costs 1.2 cents per volt."
                  if b.idx in (167, 170) else "Sources up to 1 kΩ at every input.",
        depth_with_cable="Front board 10 mm behind the panel, 12 mm posts, about 43 mm with the bus plug and 58 mm with "
                         "the bend of the ribbon. Not measured.",
        processing=PROCESS[b.idx],
    )
    row = dict(
        version=1, scope="proposal", key=key, family=ident["family"], hold=True, tests="NOT RUN", delta=ident["delta"],
        patch=patch, controls=b.controls, supplemental=[],
        diagram=dict(drawing=key + ".md", blocks=b.blocks, edges=b.edges),
        behavior=behavior, calculations=b.math, experiment=dict(risk=risk, procedure=procedure, criterion=criterion),
        population=pop, sources=out["sources"], analysis=key + ".md")
    check_circuit(row, ident)
    API["reconcile"](row, b.plan)
    return row, b.plan


def report(row, title):
    key, pop, diagram, test = row["key"], row["population"], row["diagram"], row["experiment"]
    blocks = {b["id"]: b for b in diagram["blocks"]}
    flow = ["```mermaid", "flowchart LR"]
    flow += [f'  {k}["{k}<br/>{b["board"]} board, {b["domain"]}"]' for k, b in blocks.items()]
    flow += [f'  {e["source"]} -->|"{e["signal"]} · {e["kind"]}"| {e["destination"]}' for e in diagram["edges"]]
    flow.append("```")
    gaps = sorted({(x["mpn"], g["field"], g["consequence"], g["resolve"])
                   for x in pop["lines"] for g in x["gaps"] if g["field"] != "assembly"})
    parts = {c: x for x in pop["lines"] for c in x["controls"]}
    return "\n\n".join([
        f"# {key} · {title}", row["patch"], CASES[key][1],
        f"**On paper only. Physical work is on hold, hardware tests are NOT RUN.** "
        f"[How this study works](engineering.md#{key[:4].lower()}) · [Compared with real modules](research.md) · "
        f"[Grouped parts]({key}-bom.md) · [Every part]({key}.csv)",
        "## Controls",
        table(["ID", "What it does", "Range", "Without a cable, or at rest", "Load", "Priority", "Lamp or positions", "Part"],
              [[c["id"], c["function"], c["range"], c["normal"], c["load"], c["priority"],
                c["lamp"] or " / ".join(c["states"]) or "—", parts[c["id"]]["mpn"]] for c in row["controls"]]),
        "## Signal path", "\n".join(flow),
        table(["Block", "Job", "How", "Parts in order", "Fitted"],
              [[k, b["purpose"], b["behavior"], b["topology"], len(b["instances"])] for k, b in blocks.items()]),
        "## States",
        table(["Case", "What happens"], [[k.replace("_", " ").capitalize(), v] for k, v in row["behavior"].items() if v]),
        "## Numbers", "Calculated from data sheet limits. None of them was measured.",
        table(["Quantity", "Expression", "Result", "Conditions"],
              [[c["subject"], c["formula"], f'{c["result"]:g} {c["units"]}', c["assumptions"]] for c in row["calculations"]]),
        "## The test that can sink it", "Risk: " + test["risk"], "Do: " + test["procedure"], "Pass: " + test["criterion"],
        "## Chips",
        table(["Package", "Used sections", "Parked sections", "Bypass"],
              [[a["instance"]] + [" · ".join(s["slot"] + " " + s["function"] for s in a[k]) or "—" for k in ("used", "unused")]
               + [", ".join(a["bypass"])] for a in pop["channels"]]),
        "## Board links",
        table(["Link", "Plug", "Socket", "Contacts"],
              [[x["id"], x["first"], x["second"], " / ".join(x["signals"] + ["NC"] * (3 - len(x["signals"])))]
               for x in pop["links"]]),
        "## Open questions about parts",
        "Assembly is open for every line. These questions come on top.",
        table(["MPN", "What", "If it goes wrong", "How to close it"], gaps),
        "## Not counted as fitted",
        table(["Kind", "Item", "Qty"], [[x["category"], x["description"], x["qty"]] for x in pop["extras"]]),
    ]) + "\n"


README = """# Level and filter quantizers

Five instruments that cut something continuous into steps: a voltage, a pitch, a row of gates, a loudness and a filter. Every row below is one instrument on its own. A and B each start from Core. Compact and Play use the same parts.

**Physical work is on hold. Hardware tests are NOT RUN.** The rail figures are calculated, in mA.

{table}

[How each study works](engineering.md) · [Real modules](research.md) · [Controls](interfaces.json) · [Records](records.json) · [Part requests](recipes.json) · [Record digests](digests.json)

`rules.py` holds the decision rules as short Python. `test.py` runs them against edges, ties, noise and start-up. Nothing in this folder is firmware.

Run from the repository root. Leave out `--check` to write the files again.

```sh
python3 -B -m prototype.C34.build --check
python3 -B -m prototype.C34.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C34
```
"""


def main(check):
    def save(name, text):
        path = ROOT / name
        if not check:
            path.write_bytes(text.encode())
        elif path.read_bytes() != text.encode():
            raise ValueError(name + " drift")

    names, identities = catalog()
    rows, plans, faces, digests, summary = [], {}, {}, {}, []
    for key, ident in identities.items():
        if ident["circuit_group"] != "C34":
            continue
        row, plans[key] = record(ident)
        rows.append(row)
        digests[key] = digest(row)
        parts = {c: x for x in row["population"]["lines"] for c in x["controls"]}
        faces[key] = [dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(key + ".csv", API["expanded_csv"](row))
        save(key + "-bom.md", API["table"](row))
        save(key + ".md", report(row, names[key[:4]]))
        summary.append([f"[{key}]({key}.md)", names[key[:4]]] + counts(row))
    assert len(rows) == 15 and sum(len(r["controls"]) for r in rows) == 131
    for name, data in (("recipes", plans), ("records", rows), ("interfaces", faces), ("digests", digests)):
        save(name + ".json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    head = ["Version", "Name", "Controls", "Fitted", "Chips", "Sections used", "Parked", "Board links", "MPN with questions",
            "Assembly open", "+12", "−12"]
    save("README.md", README.format(table=table(head, summary)))
    print("C34: 15 versions, 131 controls", "verified" if check else "written")
    return rows


if __name__ == "__main__":
    main(sys.argv[1:] == ["--check"])
