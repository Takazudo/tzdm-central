"""Generate or byte-check the complete C27 proposal set from the locked register."""
import argparse
import json
from pathlib import Path

from prototype.C01.parts import API
from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest
from .hardware import Voice
from .limits import budget, check_math
from .studies import CASES, routes

ROOT = Path(__file__).resolve().parent


def record(identity):
    key = identity["key"]
    b = Voice(identity)
    check_math(b)
    out = API["expand"](b.plan, {a["id"]: a["board"] for a in b.blocks}, key+".csv")
    pop = out["population"]
    budget(b, pop)
    for block in b.blocks:
        block["instances"] = [n["id"] for n in pop["needs"] if n["block"] == block["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
    patch, decision, risk, procedure, criterion = CASES[key]
    special = {"P131-B": "DAMP dominates and discharges the tank.",
               "P135-B": "CHOKE dominates and cancels the contours."}.get(key, "")
    restart = {131: "Add new pulse to remaining energy and restart onset.",
               132: "Reset triangle and both contours on the same sample.",
               133: "Pulse both live tanks and restart the wire contour once.",
               134: "Reset both phases and contours together. Keep shifting noise.",
               135: "Restart attacks from current gains. Keep both phases running."}[b.idx]
    idle = "OUT silent after release."
    if key == "P135-A":
        idle += " PAIR remains live."
    elif key == "P133-B":
        idle += " Internal noise continues at TN."
    behavior = dict(
        timing="Two consecutive 125 µs observations per gate level. Require 1 ms high and low. Leave ACC stable from 2 ms before through 1 ms after the edge.",
        startup="Mute downstream. Start clocks with RESET low for 50 ms, wait 100 ms after release and require low TRIG before arming.",
        reset=restart,
        simultaneous=("One event per qualified rise. "+special+" Sample the last complete control scan.").replace("  ", " "),
        clipping="Limit audio words to ±0.80 FS. Record limiter activity. Reject repeated analog clipping or uncontrolled ringing.",
        inactive=idle+" Unpatched TRIG stays low, unpatched ACC gives a playable 55% strike.",
        failure=risk+" Loss of clocks or invalid calibration requires mute and reinitialization.",
        recovery="Clear event state, park outputs and reapply both rails after fault removal. Recheck calibration, settle and rearm only after low.",
        impedance="Use ≤100 Ω sources, ≥100 kΩ loads and ≤1 nF cables. See control rows for the switch and driver model.",
        depth_with_cable="Reserve 10 mm front shoulder + 12 mm posts + 22 mm rear hardware + 14 mm ribbon bend = 58 mm. Fit unverified.",
        processing="RP2354B, 120 MHz, 16-frame DMA at 46875 frames/s. 24-bit I²S, 32-bit slots. SWD service with reset held. "+decision)
    row = dict(key=key, family=identity["family"], scope="proposal", version=1, tests="NOT RUN",
               hold=True, delta=identity["delta"], patch=patch, behavior=behavior,
               controls=b.controls, supplemental=[], population=pop, sources=out["sources"],
               diagram=dict(drawing=key+".md", blocks=b.blocks, edges=b.edges),
               experiment=dict(risk=risk, procedure=procedure, criterion=criterion),
               analysis=key+".md", calculations=b.math)
    check_circuit(row, identity)
    API["reconcile"](row, b.plan)
    return row, b.plan


def drawing(edges):
    ids = {}
    lines = ["```mermaid", "flowchart LR"]
    for a, b, signal in edges:
        for node in (a, b):
            if node not in ids:
                ids[node] = "n"+str(len(ids))
                lines.append(f'  {ids[node]}["{node}"]')
        label = f'|"{signal}"|' if signal else ""
        lines.append(f'  {ids[a]} -->{label} {ids[b]}')
    return "\n".join(lines+["```"])


def section(path, key):
    return (ROOT/path).read_text(encoding="utf-8").split("## "+key+"\n", 1)[1].split("\n## ", 1)[0].strip()


def voice_notes(key):
    study, variant = key.split("-")
    body = section("engineering.md", study)
    common, *extensions = body.split("\n### ")
    selected = [s.split("\n", 1)[1].strip() for s in extensions if s.startswith(variant+"\n")]
    assert len(selected) == int(variant != "Core")
    return "\n\n".join([common.strip(), *selected])


def report(row, name):
    k, d, p, e = row["key"], row["diagram"], row["population"], row["experiment"]
    gaps = sorted({(l["mpn"], g["field"], g["consequence"], g["resolve"])
                   for l in p["lines"] for g in l["gaps"] if g["field"] != "assembly"})
    return "\n\n".join([
        f"# {k} · {name}", row["patch"], CASES[k][1],
        f"**Physical hold. Hardware and listening tests NOT RUN.** [Grouped BOM]({k}-bom.md) · [Expanded CSV]({k}.csv) · [Common engineering limits](engineering.md)",
        "## Machine trace and departures", section("history.md", k[:4]),
        "## Voice path", drawing([(a, b, "") for a, b in routes(k)]),
        voice_notes(k), "## Performance controls",
        table(["ID", "Legend", "Role", "Priority", "Function", "Range", "Normal", "Load", "Lamp", "Part"],
              [[c[x] for x in ("id", "label", "role", "priority", "function", "range", "normal", "load")]
               + [c["lamp"] or "—", c["instance"]] for c in row["controls"]]),
        "## States and exceptions",
        table(["Condition", "Action"], [(x.replace("_", " ").capitalize(), y) for x, y in row["behavior"].items()]),
        "## Hardware paths", drawing([(a["source"], a["destination"],
            a["signal"]+" · "+a["kind"]+(" · "+a["link"] if a["link"] else "")) for a in d["edges"]]),
        table(["Block", "Board", "Domain", "Function", "Topology", "Instances"],
              [[a[x] for x in ("id", "board", "domain", "purpose", "topology")]+[len(a["instances"])] for a in d["blocks"]]),
        table(["Link", "Mates", "Pins 1 to 3"], [(a["id"], a["first"]+" ↔ "+a["second"],
              ", ".join(a["signals"]+["NC"]*(3-len(a["signals"])))) for a in p["links"]]),
        "## Calculated limits",
        table(["Quantity", "Expression", "Result", "Conditions"], [(m["subject"], m["formula"],
              str(m["result"])+" "+m["units"], m["assumptions"]) for m in row["calculations"]]),
        "## Proposed experiment", e["risk"], e["procedure"], e["criterion"],
        "## Package allocation", f'{p["fitted"]} fitted proposals in {len(p["lines"])} groups. All assembly routes remain unresolved. The CSV gives terminals, exact ordering fields, ratings, sources and open tests per physical instance.',
        table(["IC", "Used", "Parked", "Bypass"], [[a["instance"]]+[" · ".join(s["slot"]+" "+s["function"]
              for s in a[t]) or "—" for t in ("used", "unused")]+[", ".join(a["bypass"])] for a in p["channels"]]),
        "## Evidence gaps beyond assembly", table(["MPN", "Field", "Consequence", "Resolution"], gaps),
        "## Separate obligations", table(["Class", "Item", "Count"], [(a["category"], a["description"], a["qty"]) for a in p["extras"]])
    ])+"\n"


def files():
    names, ids = catalog()
    rows, plans, interfaces, summary, hashes = [], {}, {}, [], {}
    for k, identity in ids.items():
        if identity["circuit_group"] != "C27":
            continue
        row, plans[k] = record(identity)
        rows.append(row)
        hashes[k] = digest(row)
        parts = {c: l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[k] = [dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"])
                         for c in row["controls"]]
        yield k+".md", report(row, names[k[:4]])
        yield k+"-bom.md", API["table"](row)
        yield k+".csv", API["expanded_csv"](row)
        summary.append([f"[{k}]({k}.md)", names[k[:4]]]+counts(row))
    assert set(plans) == set(CASES) and len(rows) == 15
    for name, data in [("interfaces", interfaces), ("records", rows), ("recipes", plans), ("digests", hashes)]:
        yield name+".json", json.dumps(data, ensure_ascii=False, indent=1)+"\n"
    yield "README.md", """# Five drum circuits · C27

Strike one instrument at a time. Each proposal has an independent population for either front. A and B each start from Core. **Physical hold. Hardware and listening tests NOT RUN.**

[Machine traces](history.md) · [Electrical assumptions and shared tests](engineering.md) · [Provider receipts](access.csv) · [Interfaces](interfaces.json) · [Circuit digests by key](digests.json) · [Plans](recipes.json) · [Records](records.json)

Follow each key to a patch, gesture, two directed drawings, analysis, rejection experiment and both BOM formats. Count expanded CSV rows once. Open counts distinct MPNs with gaps beyond assembly. Route counts fitted proposals with unresolved assembly. Rail values are calculated mA magnitudes before faults and inrush.

"""+table(["Version", "Study", "Front", "Fitted", "IC", "Used", "Parked", "Pairs", "Open", "Route", "+12", "−12"], summary)+"""

## Handoff to D27

Print every ID without its prefix, unchanged. No aliases, supplemental controls, toggles or detents. Turn clockwise or push up to increase the indicated function. TAIL increases regeneration, FALL lengthens bend, TONE favours the upper shell, SNAP raises wires and RATIO raises the upper square. PTL30 upright high 3, low 1. At 180° high 1, low 3. Wiper 2, B anode, E cathode, L free throughout. The red lamp indicates manual travel only. Use the paired ID and instance in interfaces.json and the parsed-record digest in digests.json for either layout.

## Reproduction

From the repository root, omit --check to regenerate. The first four commands use the standard library. The separate interface check uses the pinned panel workflow dependencies.

```sh
python3 -B -m prototype.C27.build --check
python3 -B -m prototype.C27.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C27
python3 -B -m prototype.C27.profiles
```
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    count = 0
    for name, data in files():
        path = ROOT/name
        if args.check:
            if not path.is_file() or path.read_bytes() != data.encode():
                raise ValueError(name+" drift")
        else:
            path.write_bytes(data.encode())
        count += 1
    print("C27 · 15 independent proposals ·", count, "files", "verified" if args.check else "generated")


if __name__ == "__main__":
    main()
